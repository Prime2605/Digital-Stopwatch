# Digital Stopwatch

A Tiny Tapeout Verilog project implementing a 10 ms resolution digital stopwatch. The Week 1 milestone provides start/pause, clear, and a 16-bit elapsed-centisecond output using a 10 MHz input clock.

## Week 1: Basic stopwatch

- **What I built:** 16-bit elapsed-centisecond counter, 10 ms timebase, start/pause and clear controls.
- **How to run it:** GitHub Actions runs the Cocotb test suite and the Tiny Tapeout GDS flow. For local simulation, use `cd test && make -B` in the template environment.
- **Results:** Expected behavior and test coverage are documented in [docs/week1.md](docs/week1.md). Add the Actions run link after verification.
- **Pinout and operation:** See [docs/info.md](docs/info.md).

## ASIC Flow Steps (Week 2 — RTL to GDSII)

- **Synthesis:** Turns `src/project.v` (`tt_um_prime2605_digital_stopwatch`) into a gate-level netlist of Sky130 standard cells while optimizing logic and verifying zero latches (`0` check problems).
- **Floorplan:** Sets the 1×1 Tiny Tapeout die (`161.0 × 111.52 µm`, core `155.48 × 106.08 µm`), places top-edge I/O pins, inserts `225` `tapvpwrvgnd` substrate/well ties, and builds the `VPWR`/`VGND` power rails and 4 vertical strap pairs.
- **Placement:** Places `882` active standard cells onto legal row sites (`66.85%` LibreLane utilisation; `58.612%` in the `gds` routing summary), pads gaps with `972` fill/decap cells, and buffers high-fanout/long nets.
- **Clock-Tree Synthesis (CTS):** Balances `clk` across all `169` flip-flops using `63` clock buffers (`clkbuf`/`clkdlybuf4s50`), achieving `155.04 MHz` worst-corner `Fmax` vs. a `50 MHz` (`20 ns`) target clock.
- **Routing:** Connects all nets across **23,652 µm** of metal/vias (detailed route DRC converged `20 → 14 → 0`) with `3` antenna diodes (`0` antenna violations).
- **DRC (Design Rule Check):** Verifies the GDSII against Sky130 manufacturing rules — Magic DRC `COUNT: 0` and Tiny Tapeout precheck `19/19` passed.
- **LVS (Layout vs. Schematic):** Compares the extracted layout netlist against the synthesized netlist — `0` device, net, property, or pin mismatches.

See [`docs/week2.md`](docs/week2.md) for full cell usage, 9-corner STA timing (`Fmax`, skew, slack), warning explanations, and annotated 3D layout screenshots.

## Planned features

- Lap-time recording and retrieval.
- Configurable countdown timer.
- Reaction-time game with false-start detection.
- Personal-best reaction-time tracking.

## Tools

Verilog, Cocotb, Icarus Verilog, Tiny Tapeout, SKY130 and GitHub Actions.
