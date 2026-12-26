module moduleName #(parameter DW = 16, AW = 8, MEMFILE = "") (
    input [AW-1:0] Read_Address,
    input Read_Enable,
    output reg signed [Dw-1:0]
);
    reg [DW-1:0] mem [0:(1<<AW) - 1]
    initial if (MEMFILE != "") $readmemh(MEMFILE, mem);


    always @(posedge clk) begin
        if (Read_Enable) begin
            Read_Data <= mem[Read_Address];
        end
    end

    
endmodule