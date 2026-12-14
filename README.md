# Digital Stopwatch

A Tiny Tapeout Verilog project implementing a 10 ms resolution digital stopwatch. The Week 1 milestone provides start/pause, clear, and a 16-bit elapsed-centisecond output using a 10 MHz input clock.

## Week 1: Basic stopwatch

- **What I built:** 16-bit elapsed-centisecond counter, 10 ms timebase, start/pause and clear controls.
- **How to run it:** GitHub Actions runs the Cocotb test suite and the Tiny Tapeout GDS flow. For local simulation, use `cd test && make -B` in the template environment.
- **Results:** Expected behavior and test coverage are documented in [docs/week1.md](docs/week1.md). Add the Actions run link after verification.
- **Pinout and operation:** See [docs/info.md](docs/info.md).

## Planned features

- Lap-time recording and retrieval.
- Configurable countdown timer.
- Reaction-time game with false-start detection.
- Personal-best reaction-time tracking.

## Tools

Verilog, Cocotb, Icarus Verilog, Tiny Tapeout, SKY130 and GitHub Actions.
