## Digital Stopwatch with Lap Memory

The design uses a 10 MHz clock and a 17-bit divider to create a 10 ms timebase. A 16-bit elapsed-centisecond counter runs while enabled. Eight 16-bit lap snapshots can be stored.

Controls: `ui_in[0]` start/stop, `ui_in[1]` clear, `ui_in[2]` capture, `ui_in[5:3]` lap index, `ui_in[6]` live/lap display select, and `ui_in[7]` status view.

In timestamp mode, `uo_out` carries the low byte and `uio_out` the high byte. In status mode, `uo_out[0]` is the overflow flag and `uio_out[3:0]` is the valid lap count. `uio_oe` is driven high so the bidirectional pins act as outputs.
