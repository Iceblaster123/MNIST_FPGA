module combinational_adder #(parameter W = 32)(
    input signed        [W-1:0] a,
    input signed        [W-1:0] b,
    output signed       [W-1:0] y,
);

    assign y = a + b;

endmodule;


module combinational_multiplier #(parameter W = 32)(
    input signed [W-1:0] a,
    input signed [W-1:0] b,
    input signed [(2*W)-1:0] y,
)

    assign y = a * b;

endmodule