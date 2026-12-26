module reg_bus #(parameter DW = 8) (
    input clk,
    input rst,
    input enable,
    input [DW-1:0] Input,
    output reg [DW-1:0] Output
);

    always @(posedge clk) begin
        if (rst) begin
            Output <= {DW{1'b0}};
        end else begin
            Output <= Input;
        end
    end
    
endmodule