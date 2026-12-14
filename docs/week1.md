# Week 1 — Basic Digital Stopwatch

## What I built

I implemented the first milestone of the Digital Stopwatch project in Verilog for the Tiny Tapeout SKY130 flow.

The Week 1 hardware is a 16-bit elapsed-centisecond counter with:

- 10 ms timing resolution from a 10 MHz input clock.
- Start/pause control using a rising edge on `ui_in[0]`.
- Synchronous clear using `ui_in[1]`.
- Synchronous active-low reset using the standard Tiny Tapeout `rst_n` input.
- A 16-bit output value split across `uo_out[7:0]` and `uio_out[7:0]`.

The 17-bit divider counts from 0 through 99,999. At 10 MHz, 100,000 clock cycles equal 10 ms. Each timing enable increments the elapsed-centisecond register while the stopwatch is running.

The elapsed-time output is a binary count of centiseconds, not a BCD display value. Convert the 16-bit number to seconds by dividing it by 100.

## Pinout

| Pin | Direction | Function |
|---|---|---|
| `ui[0]` | Input | Start/stop toggle on rising edge |
| `ui[1]` | Input | Clear elapsed time and stop |
| `ui[7:2]` | Input | Reserved for future features |
| `uo[7:0]` | Output | Elapsed centiseconds, low byte |
| `uio[7:0]` | Output | Elapsed centiseconds, high byte |
| `clk` | Input | 10 MHz input clock |
| `rst_n` | Input | Synchronous active-low reset |

All eight bidirectional pins are configured as outputs in this milestone.

## What each Cocotb test checks

1. **`test_reset_and_idle`** — verifies that reset clears the elapsed count, output enables are configured, and the counter remains stopped while idle.
2. **`test_10ms_timebase`** — checks that the count remains zero immediately before the first 10 ms boundary and increments at the boundary after 100,000 clock cycles.
3. **`test_pause_and_resume`** — checks that elapsed time increments while running and remains unchanged while paused.
4. **`test_clear_and_restart`** — checks that clear resets elapsed time, stops the stopwatch, and allows a fresh start.

## How to run

The repository's GitHub Actions test workflow runs the Cocotb tests. Open the **Actions** tab and inspect the latest test run. A passing test job is required before treating this milestone as verified.

For a local run with the template environment:

```sh
cd test
make -B
```

## Results

Expected simulation results:

- Reset/idle output: 0.
- One 10 ms interval while running: 1 centisecond.
- While paused: elapsed count holds its previous value.
- After clear: elapsed count returns to 0 and the stopwatch is stopped.

Add the GitHub Actions result and waveform here after the workflow completes.

## Current limitations

This milestone implements only the basic stopwatch. Lap memory, countdown operation, reaction-time testing, false-start detection and personal-best storage are planned for later milestones. The start/stop input is edge-detected in RTL but does not include physical switch debouncing.
