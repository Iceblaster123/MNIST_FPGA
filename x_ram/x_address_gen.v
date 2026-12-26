module x_address_gen #(parameter AW = 8) (
    input clk,
    input rst,
    input pulse,
    output reg [AW-1:0] addr
);

    reg armed;

    always @(posedge clk) begin
        if (rst) begin
            addr <= {AW{1b'0}};
            armed <= 1'b0;
        end else if (pulse) begin
            if(!armed) begin
                armed <= 1'b1;
            else 
                addr <= addr + 1'b1;
            end
        end
    end
    
endmodule