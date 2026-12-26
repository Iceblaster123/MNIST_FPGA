module w_rom #(parameter DW = 8, AW = 8, MEMFILE = "") (
    input Read_Enable,
    input [AW-1:0] Read_Address
    output reg signed [DW-1:0] Read_Data
);
    reg [DW-1:0] mem [0:(1<<AW) - 1]
    initial if (MEMFILE != "") $readmemh(MEMFILE, mem);

    always @(posedge clk) begin
        if (Read_Enable) begin
            Read_Data <= mem[Read_Address];
        end
    end
    
endmodule