import torch
import torch.nn as nn
import torch.optim as optim
from datasets import load_dataset
from torchvision import transforms
from torch.utils.data import DataLoader


input_size = 784
hidden_size = 128
output_size = 10
learning_rate = 0.01
epochs = 30

to_tensor = transforms.ToTensor()

class MYFFN(nn.Module):
    def __init__(self, input_size, hidden_size, output_size):
        super(MYFFN, self).__init__()
        self.flatten = nn.Flatten()  # Turns (batch, 1, 28, 28) into (batch, 784)
        self.layer1 = nn.Linear(input_size, hidden_size)
        self.relu = nn.ReLU()
        self.layer2 = nn.Linear(hidden_size, output_size)
        
    def forward(self, x):
        x = self.flatten(x)
        out = self.layer1(x)
        out = self.relu(out)
        out = self.layer2(out)
        return out

def convert(batch):
    return {
        "image": torch.stack([to_tensor(img) for img in batch["image"]]),
        "label": torch.tensor(batch["label"]),
    }

def load_data(batch_size=64):
    train_ds = load_dataset("ylecun/mnist", split="train").with_transform(convert)
    test_ds = load_dataset("ylecun/mnist", split="test").with_transform(convert)
    return (DataLoader(train_ds, batch_size=batch_size, shuffle=True),
            DataLoader(test_ds, batch_size=batch_size))

def train_epoch(model, loader, loss_fn, optimizer):
    model.train()
    total = 0
    for batch in loader:
        optimizer.zero_grad()                  # clear old gradients
        out = model(batch["image"])            # forward pass
        loss = loss_fn(out, batch["label"])    # how wrong was it?
        loss.backward()                        # compute gradients
        optimizer.step()                       # update weights
        total += loss.item()
    return total / len(loader)

def evaluate(model, loader):
    model.eval()
    correct = 0
    with torch.no_grad():
        for batch in loader:
            pred = model(batch["image"]).argmax(dim=1)   # highest score wins
            correct += (pred == batch["label"]).sum().item()
    return correct / len(loader.dataset)

def main():
    train_loader, test_loader = load_data()
    model = MYFFN(input_size, hidden_size, output_size)
    loss_fn = nn.CrossEntropyLoss()
    optimizer = optim.SGD(model.parameters(), lr=learning_rate, momentum=0.9)

    for epoch in range(epochs):
        loss = train_epoch(model, train_loader, loss_fn, optimizer)
        acc = evaluate(model, test_loader)
        print(f"epoch {epoch + 1}: loss={loss:.4f}  test acc={acc:.2%}")

    torch.save(model.state_dict(), "mnist_ffn.pt")
    state = model.state_dict()

    weights = {name: t for name, t in state.items() if name.endswith("weight")}
    biases  = {name: t for name, t in state.items() if name.endswith("bias")}

    torch.save(weights, "weights.pt")
    torch.save(biases, "biases.pt")

    return

if __name__ == "__main__":
    main()