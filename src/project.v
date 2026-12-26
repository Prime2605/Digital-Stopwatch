`default_nettype none
module tt_um_prime2605_digital_stopwatch (
    input wire [7:0] ui_in,
    output wire [7:0] uo_out,
    input wire [7:0] uio_in,
    output wire [7:0] uio_out,
    output wire [7:0] uio_oe,
    input wire ena, clk, rst_n
);
    localparam [16:0] CLOCKS_PER_CENTISECOND = 17'd99999;
    reg [16:0] divider_count;
    reg [15:0] elapsed_centiseconds;
    reg running, start_stop_d, lap_capture_d;
    reg [15:0] lap_memory [0:7];
    reg [3:0] lap_count;
    reg lap_overflow;

    wire start_stop_rise = ui_in[0] & ~start_stop_d;
    wire lap_capture_rise = ui_in[2] & ~lap_capture_d;
    wire centisecond_tick = (divider_count == CLOCKS_PER_CENTISECOND);
    wire [2:0] selected_lap = ui_in[5:3];
    wire selected_lap_valid = ({1'b0, selected_lap} < lap_count);
    wire [15:0] selected_lap_time = lap_memory[selected_lap];
    wire [15:0] display_time = ui_in[6] ?
        (selected_lap_valid ? selected_lap_time : 16'd0) : elapsed_centiseconds;
    integer i;

    always @(posedge clk) begin
        if (!rst_n) begin
            divider_count <= 0;
            elapsed_centiseconds <= 0;
            running <= 0;
            start_stop_d <= 0;
            lap_capture_d <= 0;
            lap_count <= 0;
            lap_overflow <= 0;
            for (i=0; i<8; i=i+1) lap_memory[i] <= 0;
        end else begin
            start_stop_d <= ui_in[0];
            lap_capture_d <= ui_in[2];
            if (ui_in[1]) begin
                divider_count <= 0;
                elapsed_centiseconds <= 0;
                running <= 0;
                lap_count <= 0;
                lap_overflow <= 0;
                for (i=0; i<8; i=i+1) lap_memory[i] <= 0;
            end else begin
                if (centisecond_tick) divider_count <= 0;
                else divider_count <= divider_count + 1'b1;
                if (start_stop_rise) running <= ~running;
                if (centisecond_tick && running)
                    elapsed_centiseconds <= elapsed_centiseconds + 1'b1;
                if (lap_capture_rise) begin
                    if (lap_count < 8) begin
                        lap_memory[lap_count[2:0]] <= elapsed_centiseconds;
                        lap_count <= lap_count + 1'b1;
                    end else lap_overflow <= 1'b1;
                end
            end
        end
    end

    assign uo_out = ui_in[7] ? {7'd0,lap_overflow} : display_time[7:0];
    assign uio_out = ui_in[7] ? {4'd0,lap_count} : display_time[15:8];
    assign uio_oe = 8'hFF;
    wire _unused = &{ena,uio_in,1'b0};
endmodule
`default_nettype wire
