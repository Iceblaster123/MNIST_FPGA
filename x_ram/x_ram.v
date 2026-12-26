module x_ram #(parameter DW = 8, AW = 8, MEMFILE = "") (
    input clk,
    input [AW-1:0] Read_Address, Write_Address,
    input Read_Enable, Write_Enable,
    input [DW-1:0] Write_Data,
    output reg signed [DW-1:0] Read_Data
);
    reg[DW-1:0] mem[0:(1<<AW) - 1]; // this means that we have 2^AW memory addresses, each of width DW
    initial if (MEMFILE != "") $readmemh(MEMFILE, mem);

    always @(posedge clk) begin
        if (Read_Enable) begin
            Read_Data <= mem[Read_Address];
        end else if (Write_Enable) begin
            mem[Write_Address] <= Write_Data;
        end
    end
    
endmodule