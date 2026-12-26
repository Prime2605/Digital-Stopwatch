# Week 2 — Lap-Time Recording

## Objective
Extend the Week 1 stopwatch with lap capture, eight-entry storage, lap selection/retrieval and overflow handling.

## Operation
The 10 MHz clock and 100,000-cycle (10 ms) timebase are retained. A 16-bit elapsed-centisecond counter advances while running. A rising edge on `ui_in[2]` snapshots the current elapsed time into the next free slot in an eight-entry array without pausing the stopwatch.

`lap_count` records the number of valid slots. After eight captures, further capture requests are rejected and `lap_overflow` is set. Existing records are not overwritten.

## Controls
- `ui_in[0]`: rising edge toggles run/pause.
- `ui_in[1]`: synchronous active-high clear of stopwatch and lap memory.
- `ui_in[2]`: rising edge captures a lap.
- `ui_in[5:3]`: selects lap index 0–7.
- `ui_in[6]`: 0 displays live time; 1 displays selected lap.
- `ui_in[7]`: status view.
- `uo_out[7:0]`: timestamp low byte; status bit 0 is overflow.
- `uio_out[7:0]`: timestamp high byte; status bits 3:0 are lap count.

## Verification plan
Cocotb tests exercise reset and stopwatch timing, pause/resume, multiple lap capture and retrieval, eight-slot capacity, ninth-capture overflow rejection, and clear behavior.

## Design note
Stored values are absolute elapsed-time snapshots, not differences between consecutive laps. Inputs are edge-detected synchronously; physical switch debouncing is not included in this milestone.
