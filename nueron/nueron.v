/*
Takes vector input x, vector weight w, and scalar bias b and does the MAC function over it. X*W + B for a single node. 
This can be a smaller input 1x1x1 or larger where wieght and input are multi bit nodes.

ReLU (Rectified Linear Unit) - inputs is 1 and output. Max(0, max_of_relu). If positive, then it remains the same, 
if it is negative, then we lock it to 0.

To pass in this MNIST Image, we flatten it to a string of bits, since MNIST is 28x28 ---> 783 bits and then we can pass each into its own node
in the layer.

We store Weight's and Biases in Read-Only Memory(ROM) bc once the model is fully trained, we no longer need to change these values.
Input X is is stored in Random Acess Memory (RAM) bc it is constantly changing (Loaded at Runtime).
*/

module nueron #(parameter X_MEM = "X_MEM.hex",
                parameter W_MEM = "W_MEM.hex",
                parameter B_MEM = "B_MEM.hex") (
                input clk,
                input rst,
                input P1, P2, P3, P4, P5,
                output signed [31:0] Y
                );
    
endmodule