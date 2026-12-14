## How it works

The Week 1 design is a 16-bit digital stopwatch with 10 ms resolution. It expects a 10 MHz clock (100 ns period). A 17-bit divider counts 100,000 input clock edges and produces a one-cycle timing enable every 10 ms.

The elapsed-time register increments by one centisecond whenever the timing enable occurs while the stopwatch is running. The 16-bit register represents elapsed centiseconds and wraps after 65,535 counts (655.35 seconds).

The stopwatch has two control inputs:

- `ui_in[0]`: a rising edge toggles between running and paused.
- `ui_in[1]`: synchronous active-high clear; clears elapsed time and stops the stopwatch.

The standard Tiny Tapeout `rst_n` input is a synchronous active-low reset. It resets the divider, elapsed-time register, run state and start/stop edge detector.

The low byte of the elapsed-centisecond count is available on `uo_out[7:0]`. The high byte is available on `uio_out[7:0]`; all eight bidirectional pins are configured as outputs by `uio_oe = 8'hFF`.

## How to test

The Cocotb testbench drives a 10 MHz clock (100 ns period) and verifies reset, idle behavior, the 10 ms timebase, pause behavior, clear behavior and restart behavior. Run the repository's Tiny Tapeout test workflow through GitHub Actions, or run the local test target from the `test` directory using the template's Makefile.

## Pinout

| Signal | Direction | Function |
|---|---|---|
| `ui[0]` | Input | Start/stop toggle on rising edge |
| `ui[1]` | Input | Synchronous active-high clear |
| `ui[7:2]` | Input | Reserved; currently unused |
| `uo[7:0]` | Output | Elapsed centiseconds, bits 7:0 |
| `uio[7:0]` | Output | Elapsed centiseconds, bits 15:8 |
| `rst_n` | Input | Synchronous active-low reset |
| `clk` | Input | 10 MHz clock |

## External hardware

No external hardware is required for RTL simulation. A physical demonstration can connect the 16 output bits to an external display or controller. The chip does not contain an internal oscillator; the clock must be supplied externally at the configured 10 MHz rate.
