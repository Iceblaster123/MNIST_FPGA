import numpy as np
import torch
from datasets import load_dataset


def quantize_weights(w):
    """float -> int8 range. The largest |weight| maps to 127."""
    scale = w.abs().max().item() / 127
    return torch.round(w / scale).long(), scale


def quantize_bias(b, sum_scale):
    """float -> int32, in the same units as the weight*input sum."""
    return torch.round(b.double() / sum_scale).long()


def layer1(pixels, w1, b1, shift):
    """Exactly what the hidden-layer hardware does."""
    total = pixels @ w1.T + b1
    total = total.clamp(min=0)
    return (total >> shift).clamp(max=255)


def layer2(hidden, w2, b2):
    return hidden @ w2.T + b2


def to_pixels(images):
    """PIL images -> integers 0-255, one row of 784 per image."""
    return torch.tensor(np.stack([np.array(i) for i in images])).flatten(1).long()


def save_hex(t, filename, bits):
    """One two's-complement value per line."""
    mask, digits = (1 << bits) - 1, bits // 4
    with open(filename, "w") as f:
        for v in t.flatten().tolist():
            f.write(f"{v & mask:0{digits}x}\n")


def main():
    W, B = torch.load("weights.pt"), torch.load("biases.pt")
    fw1, fb1 = W["layer1.weight"].cpu(), B["layer1.bias"].cpu()
    fw2, fb2 = W["layer2.weight"].cpu(), B["layer2.bias"].cpu()

    # Layer 1: weights, then biases
    w1, w1_scale = quantize_weights(fw1)
    sum1_scale = w1_scale * (1 / 255)               # weight scale * pixel scale
    b1 = quantize_bias(fb1, sum1_scale)

    # Calibration: choose the shift from training images
    train = load_dataset("ylecun/mnist", split="train")[:2000]
    biggest = (to_pixels(train["image"]) @ w1.T + b1).max().item()
    shift = max(0, biggest.bit_length() - 8)

    # Layer 2: its input is the shifted hidden output, not a pixel
    w2, w2_scale = quantize_weights(fw2)
    hidden_scale = sum1_scale * 2**shift
    b2 = quantize_bias(fb2, w2_scale * hidden_scale)

    # Compare float and integer accuracy on the test set
    test = load_dataset("ylecun/mnist", split="test")[:]
    x, labels = to_pixels(test["image"]), torch.tensor(test["label"])

    float_pred = (torch.relu(x / 255 @ fw1.T + fb1) @ fw2.T + fb2).argmax(1)
    hidden = layer1(x, w1, b1, shift)
    int_pred = layer2(hidden, w2, b2).argmax(1)

    print(f"largest layer 1 sum = {biggest}, shift = {shift}")
    print(f"float accuracy   = {(float_pred == labels).float().mean().item():.2%}")
    print(f"integer accuracy = {(int_pred == labels).float().mean().item():.2%}")

    # Memory contents for the Verilog
    save_hex(w1, "layer1_weight.hex", 8)
    save_hex(b1, "layer1_bias.hex", 32)
    save_hex(w2, "layer2_weight.hex", 8)
    save_hex(b2, "layer2_bias.hex", 32)

    # Known answers for test image 0, to compare against the Verilog
    save_hex(x[0], "check_pixels.hex", 8)
    save_hex(hidden[0], "check_hidden.hex", 8)
    print(f"test image 0: predicted {int_pred[0].item()}, label {labels[0].item()}")


if __name__ == "__main__":
    main()