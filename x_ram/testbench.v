// To confirm TestBench - iverilog -o testbench testbench.v x_ram.v

module testbench;

    localparam AW = 8;
    localparam DW = 8;

    // inputs
    reg clk = 0; 
    reg r_enable, w_enable;
    reg [AW-1:0] Read_Address, Write_Address;
    reg [DW-1:0] Write_Data;
    integer i;

    // outputs
    wire [DW-1:0] Data_Out;

    // data under test
    x_ram #(.DW(DW), .AW(AW), .MEMFILE("test_mem.hex")) dut (
                .clk(clk),
                .Read_Address(Read_Address), .Write_Address(Write_Address),
                .Read_Enable(r_enable), .Write_Enable(w_enable),
                .Write_Data(Write_Data),
                .Read_Data(Data_Out)
    );
    
    // outputs
    initial begin
        $dumpfile("testbench.vcd");
        $dumpvars(0, testbench);
    end

    // display and monitor
    initial begin
        $display("--------------- X_RAM TESTING ---------------");
        $monitor("Time=%0t | clk=%b r_en=%b w_en=%b | Rd_Addr=0x%h Data_Out=0x%h | Wr_Addr=0x%h Wr_Data=0x%h",
                 $time, clk, r_enable, w_enable, Read_Address, Data_Out, Write_Address, Write_Data);
    end

    initial begin
        r_enable = 0;
        w_enable = 0;
        Read_Address = 0;
        Write_Address = 0;
        Write_Data = 0;
        #20;

        r_enable = 1;
        
        for (i = 0; i < (1 << AW) - 1; i = i + 1) begin
            Read_Address = Read_Address + 1;
            #1;
        end

        wait (Read_Address == 255);

        Read_Address = 10;
        Write_Address = 10;
        Write_Data = 8'b00100010;
        r_enable = 0;
        w_enable = 1;

        #1;

        r_enable = 1;
        w_enable = 0;

        #1;
        $finish; 
    end

    always #1 clk = ~clk;
endmodule