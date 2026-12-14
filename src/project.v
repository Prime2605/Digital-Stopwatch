/*
 * Digital Stopwatch - Week 1
 * Copyright (c) 2026 Prime2605
 * SPDX-License-Identifier: Apache-2.0
 *
 * Input clock: 10 MHz (100 ns period)
 * Timebase: one elapsed-time count per 10 ms (100,000 clock cycles)
 *
 * Controls:
 *   ui_in[0] : Start/stop toggle on a rising edge
 *   ui_in[1] : Synchronous clear (active high)
 *
 * Output:
 *   uo_out[7:0]  : elapsed centiseconds [7:0]
 *   uio_out[7:0] : elapsed centiseconds [15:8]
 *   uio_oe[7:0]  : all bidirectional pins driven as outputs
 *
 * rst_n is the Tiny Tapeout synchronous active-low reset.
 */

`default_nettype none

module tt_um_prime2605_digital_stopwatch (
    input  wire [7:0] ui_in,
    output wire [7:0] uo_out,
    input  wire [7:0] uio_in,
    output wire [7:0] uio_out,
    output wire [7:0] uio_oe,
    input  wire       ena,
    input  wire       clk,
    input  wire       rst_n
);

    localparam [16:0] CLOCKS_PER_CENTISECOND = 17'd99999;

    reg [16:0] divider_count;
    reg [15:0] elapsed_centiseconds;
    reg        running;
    reg        start_stop_d;

    wire start_stop_rise  = ui_in[0] & ~start_stop_d;
    wire clear_request    = ui_in[1];
    wire centisecond_tick = (divider_count == CLOCKS_PER_CENTISECOND);

    always @(posedge clk) begin
        // Synchronous, active-low reset.
        if (!rst_n) begin
            divider_count        <= 17'd0;
            elapsed_centiseconds <= 16'd0;
            running              <= 1'b0;
            start_stop_d         <= 1'b0;
        end else begin
            start_stop_d <= ui_in[0];

            // Clear has priority over counting and start/stop control.
            if (clear_request) begin
                divider_count        <= 17'd0;
                elapsed_centiseconds <= 16'd0;
                running              <= 1'b0;
            end else begin
                // Generate a one-clock enable every 100,000 input clocks.
                if (centisecond_tick)
                    divider_count <= 17'd0;
                else
                    divider_count <= divider_count + 1'b1;

                // A rising edge on ui_in[0] toggles run/pause.
                if (start_stop_rise)
                    running <= ~running;

                // Count only while running. The 16-bit count wraps naturally.
                if (centisecond_tick && running)
                    elapsed_centiseconds <= elapsed_centiseconds + 1'b1;
            end
        end
    end

    // Expose the 16-bit centisecond count over the two 8-bit output buses.
    assign uo_out  = elapsed_centiseconds[7:0];
    assign uio_out = elapsed_centiseconds[15:8];
    assign uio_oe  = 8'hFF;

    // Inputs reserved for later milestones / standard Tiny Tapeout interface.
    wire _unused = &{ena, ui_in[7:2], uio_in, 1'b0};

endmodule

`default_nettype wire
