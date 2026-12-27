# Week 2 — Lap-Time Recording

## Objective

Extend the Week 1 digital stopwatch with lap capture, eight-entry storage, lap selection and retrieval, and overflow handling. The design continues measuring elapsed time while a lap is captured.

## Operation

The design uses a 10 MHz clock and a 100,000-cycle timebase, corresponding to a 10 ms (one-centisecond) update interval. A 16-bit elapsed-centisecond counter advances while the stopwatch is running.

A rising edge on `ui_in[2]` snapshots the current elapsed time into the next available location in an eight-entry lap memory. Capturing a lap does not pause the stopwatch.

The four-bit `lap_count` records the number of valid entries. Once all eight entries are occupied, additional capture requests are rejected and `lap_overflow` is asserted. Existing lap records are not overwritten.

## Controls and outputs

| Signal | Function |
|---|---|
| `ui_in[0]` | Rising edge toggles run/pause. |
| `ui_in[1]` | Synchronous active-high clear of the stopwatch and lap memory. |
| `ui_in[2]` | Rising edge captures a lap. |
| `ui_in[5:3]` | Selects lap index 0–7. |
| `ui_in[6]` | 0 displays live time; 1 displays the selected lap. |
| `ui_in[7]` | Selects status view. |
| `uo_out[7:0]` | Timestamp low byte; in status view, bit 0 indicates overflow. |
| `uio_out[7:0]` | Timestamp high byte; in status view, bits 3:0 report lap count. |
| `uio_oe` | Set to `8'hFF` for output enable. |

## Verification plan

Cocotb tests exercise reset and stopwatch timing, pause/resume, multiple lap captures and retrieval, eight-slot capacity, ninth-capture overflow rejection, and clear behavior. The GitHub Actions workflow for commit `a3c5a99` completed successfully, including the GDS, precheck, gate-level test, and viewer jobs.

## RTL-to-GDS physical design flow

The RTL-to-GDS flow converts the synthesizable Verilog description into a physical layout database. The main stages used in this project are described below.

### 1. Logic synthesis

The synthesis tool reads the Verilog RTL and the target standard-cell library, then maps the logic into library cells. The output is a gate-level netlist that represents the stopwatch using standard-cell instances and their connections. Synthesis checks are also performed on the resulting design.

### 2. Floorplanning

Floorplanning establishes the physical dimensions of the design. It defines the core and die regions, places the I/O pins, and plans the power distribution network. The floorplan provides the physical area in which standard cells will be placed and routed.

### 3. Placement

Placement assigns physical locations to the standard-cell instances inside the core. The placement engine considers timing, available space, and congestion while arranging the cells. The result is a placed design ready for clock distribution and signal routing.

### 4. Clock Tree Synthesis (CTS)

Clock Tree Synthesis builds a clock distribution network from the clock source to the sequential cells. Clock buffers are inserted as required to distribute the clock and control differences in clock arrival time, known as clock skew.

### 5. Routing

Routing creates the metal interconnects between the placed standard cells. Global routing plans the paths through the routing resources, while detailed routing creates the actual geometric wires and vias on the available metal layers. The final routing is checked for design-rule violations.

### 6. Design Rule Check (DRC)

DRC checks the physical layout against the manufacturing rules defined by the process and technology files. These checks include geometric constraints such as spacing, width, enclosure, and other layer-specific requirements. The final routing DRC report for this build records zero errors.

### 7. Layout Versus Schematic (LVS)

LVS extracts the circuit represented by the physical layout and compares its connectivity with the reference netlist. It checks whether the layout implements the intended circuit connections. The LVS log for this build reports: `Circuits match uniquely`.

## Physical design results

The following values are taken from the generated synthesis and physical-design reports for the successful Week 2 build.

| Metric | Reported value |
|---|---:|
| Synthesized logic cells | 720 |
| Final standard-cell instances | 1,107 |
| Total final instances | 2,079 |
| Final standard-cell utilisation | 66.8487% (approximately 66.85%) |
| Core area | 16,493.3 µm² |
| Die area | 17,954.7 µm² |
| Synthesis check errors | 0 |
| Power grid violations | 0 |
| Final routing DRC errors | 0 |

**Note:** The 720 synthesized logic cells and 1,107 final standard-cell instances are measurements from different stages of the flow. They are not directly interchangeable. The final instance count includes the cells present after physical-design implementation.

## Tool warnings

The implementation logs contain the warning messages listed below. These are recorded for transparency; a warning is not automatically a design failure. The final reported routing DRC error count is zero.

| Tool warning | Reported meaning |
|---|---|
| `STA-1171` | The Liberty library has a default fanout load of 0.0. |
| `ODB-0220` | The LEF file contains the obsolete `NOWIREEXTENSIONATPIN` statement. |
| `ORD-2056` | Some Liberty cells do not have corresponding LEF masters and are marked as unavailable for use. |
| `STA-1140` | A library is already loaded, indicating that it was loaded more than once. |
| `DRT-0349` | The detailed router does not support a LEF58 enclosure rule without CUTCLASS, so that rule is skipped by the router. |

## Physical layout screenshots

The final submission requires screenshots from the generated GDS layout in the 3D viewer. Add project-specific screenshots in this section and annotate the actual layout to identify:

1. **Standard cells:** zoom into the placed cell rows so individual standard-cell instances are visible.
2. **Power rails:** show the power distribution structures and identify the power and ground connections where they are visible in the viewer.
3. **Logic implementation:** show a useful zoomed view of the layout and explain that the logic is physically implemented by the placed standard cells and their routed interconnects.

**Screenshot status:** These annotated 3D viewer screenshots have not yet been added. The existing `gds_render.png` is a 2D layout rendering and should not be presented as a 3D viewer screenshot.

## Design note

Stored values are absolute elapsed-time snapshots, not differences between consecutive laps. Inputs are edge-detected synchronously; physical switch debouncing is not included in this milestone.
