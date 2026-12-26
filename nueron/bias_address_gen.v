module bias_address_gen #(parameter AW = 8) (
    input clk,
    input pulse,
    output [AW-1:0] addr
);
    assign addr = {AW{1'b0}};
    
endmodule