# Week 2 — Synthesis, Place & Route (`tt_um_prime2605_digital_stopwatch`)

- **Repository:** `Prime2605/Digital-Stopwatch`
- **Top Module:** `tt_um_prime2605_digital_stopwatch` (`src/project.v`)
- **PDK / Flow:** Sky130A via Tiny Tapeout LibreLane (`tt-gds-action`)

---

## 1. Workflow, Manufacturability & Precheck Status

| Check / Stage | Result | Details |
| :--- | :--- | :--- |
| Linter (`01-verilator-lint`) | 🟢 Pass | Verilator `5.054` (`2026-11-01 rev v5.054`), `design__lint_warning__count = 0`, walltime `0.039 s` |
| Yosys Synthesis Checks | ✅ Pass | `pre_synth_chk.rpt` & `chk.rpt`: `0 problems`; `latch.rpt`: no inferred latches |
| Antenna (`40` & `42`) | ✅ Pass | `0` net violations, `0` pin violations (`3` antenna diodes inserted, `7.5072 µm²`) |
| Detailed Routing DRC | ✅ Pass | Converged `0` (iter 0) → `20` (iter 1) → `14` (iter 2) → `0` (iter 3–4); final `0` errors |
| Magic DRC | ✅ Pass | `COUNT: 0` (`magic__drc_error__count = 0`) |
| LVS (Netgen) | ✅ Pass | `0` mismatches across all 7 counters (device/net/property/error/unmatched device/net/pin) |
| Tiny Tapeout Precheck | ✅ 19/19 Pass | Magic DRC & LEF, KLayout FEOL/BEOL/offgrid/pin/zero-area/Checks, pin/boundary/power/layer/cell-name/nwell (`urpm`/`hvtp`/`lvtn`)/Special CL/analog/Verilog syntax |
| Gate-Level Sim (`gl_test`) | ✅ 4/4 Pass | Post-PnR gate-level netlist passed all 4 tests |
| 3D GDS Viewer (`viewer`) | ✅ Pass | Layout inspected and annotated below |

---

## 2. Physical Geometry, Utilisation & Routing Metrics

| Metric | Value | Source |
| :--- | :--- | :--- |
| Target Clock Period / Frequency | **20 ns** (**50 MHz**) | `resolved.json` (`CLOCK_PERIOD`) |
| Worst-Corner `Fmax` (`max_ss_100C_1v60`) | **155.04 MHz** | `metrics.csv` (`timing__clock__fmax`) |
| Die Bounding Box / Area | `0.0 0.0 161.0 111.52` (**161.0 × 111.52 µm**, **17,954.7 µm²**) | `metrics.csv` (`design__die__bbox`, `design__die__area`) |
| Core Bounding Box / Area | `2.76 2.72 158.24 108.8` (**155.48 × 106.08 µm**, **16,493.3 µm²**) | `metrics.csv` (`design__core__bbox`, `design__core__area`) |
| Core Utilisation (`metrics.csv`) | **66.85%** (`0.668487`, stdcell `0.668487`) | `metrics.csv` |
| Utilisation Before Detailed Placement | **68.58%** (`68.5784`) | `metrics.csv` (`utilization__before__dpl`) |
| Routing Summary Utilisation (`gds` table) | **58.612%** | `gds` job summary *(differs from `metrics.csv`, likely due to area/cell basis)* |
| Total Routed Wire Length | **23,652 µm** | `gds` job summary |
| Active Cells (excl. fill & tap) | **882** | `gds` job summary |
| Clock Buffers (`clock_buffer` class) | **63** (`1,278.73 µm²`) | `metrics.csv` |
| Antenna Diodes (`antenna_cell` class) | **3** (`7.5072 µm²`) | `metrics.csv` |
| Fill / Decap Cells (`decap`, `fill`) | **972** | `gds` job summary |
| Tap Cells (`tapvpwrvgnd`) | **225** | `gds` job summary |
| Total Placed Instances (incl. fill/decap + tap) | **2,079** | `882 + 972 + 225` |
| Final Route DRC / Magic DRC / LVS Errors | **0 / 0 / 0** | `metrics.csv`, `magic_drc.txt` |

---

## 3. Cell Usage by Category (Sky130)

| Category | Standard Cells | Count | % of Active (882) |
| :--- | :--- | ---: | ---: |
| Buffer | `buf`, `clkbuf` | 267 | 30.3% |
| Flip Flops | `dfxtp`, `edfxtp` | 169 | 19.2% |
| NOR | `nor4`, `xnor2`, `nor2`, `nor3` | 119 | 13.5% |
| AND | `and2`, `and4`, `and3` | 109 | 12.4% |
| Combo Logic | `o21ai`, `a21oi`, `nor4bb`, `and4b`, `a31oi`, `o211ai`, `nor2b`, `o22ai`, `or3b`, `nor4b`, `o21a`, `a21o` | 47 | 5.3% |
| NAND | `nand2`, `nand2b`, `nand3`, `nand4` | 47 | 5.3% |
| Multiplexer | `mux4`, `mux2i` | 47 | 5.3% |
| Misc | `maj3`, `dlygate4sd3`, `conb` | 39 | 4.4% |
| Inverter | `inv` | 14 | 1.6% |
| OR | `or3`, `xor2`, `or2` | 13 | 1.5% |
| Clock | `clkdlybuf4s50` | 8 | 0.9% |
| Diode | `diode` | 3 | 0.3% |
| **Total (excl. fill & tap)** | — | **882** | **100.0%** |
| Fill *(physical)* | `decap`, `fill` | 972 | — |
| Tap *(physical)* | `tapvpwrvgnd` | 225 | — |
| **Grand Total Placed** | — | **2,079** | — |

**Observation:** Roughly **30.3%** of active cells are `buf`/`clkbuf` buffers (with `63` instances classified specifically as `clock_buffer`, `1,278.73 µm²`), plus `8` `clkdlybuf4s50` clock delay buffers and `dlygate4sd3` delay cells. That reflects automated slew/fanout repair, clock-tree balancing, and hold fixing. The `169` `dfxtp`/`edfxtp` flip-flops implement the stopwatch divider, counters, and control state, while `3` `diode` cells protect gate oxides from antenna charge accumulation.

---

## 4. Post-PnR Static Timing Analysis (9 PVT/RC Corners)

From `*-openroad-stapostpnr/summary.rpt` and `metrics.csv` (target clock: `20 ns` / `50 MHz`; all corners report `WNS = 0.0`, `TNS = 0.0000`, `0` Hold Vios, `0` Setup Vios, `0` Max Cap Vios):

| Corner | Hold WS (ns) | Setup WS (ns) | Max Slew Vios | `Fmax` (MHz) | Worst Hold Skew (ns) | Worst Setup Skew (ns) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **Worst / Overall** | **0.1222** | **7.3084** | **131** | **155.04** | **-0.4732** *(max abs.)* | **+0.3254** *(max abs.)* |
| `nom_tt_025C_1v80` | 0.3313 | 9.5363 | 0 | 275.44 | -0.3765 | +0.2911 |
| `nom_ss_100C_1v60` | 0.8726 | 7.3829 | **95** | 158.19 | -0.4675 | +0.3165 |
| `nom_ff_n40C_1v95` | 0.1257 | 10.3919 | 0 | 422.96 | -0.3381 | +0.2804 |
| `min_tt_025C_1v80` | 0.3259 | 9.5771 | 0 | 280.37 | -0.3735 | +0.2875 |
| `min_ss_100C_1v60` | 0.8634 | 7.4527 | **67** | 161.17 | -0.4631 | +0.3133 |
| `min_ff_n40C_1v95` | **0.1222** | 10.4188 | 0 | 431.44 | -0.3359 | +0.2767 |
| `max_tt_025C_1v80` | 0.3362 | 9.4931 | 0 | 269.83 | -0.3806 | +0.3001 |
| `max_ss_100C_1v60` | 0.8817 | **7.3084** | **131** | **155.04** | **-0.4732** | **+0.3254** |
| `max_ff_n40C_1v95` | 0.1289 | 10.3629 | 0 | 413.40 | -0.3413 | +0.2887 |

*(Notes: `metrics.csv` aggregate keys `clock__skew__worst_hold` and `clock__skew__worst_setup` list `-0.3359 ns` and `+0.2767 ns`, matching `min_ff_n40C_1v95`; the largest magnitude skews occur at `max_ss_100C_1v60`. Also, `timing__clock__fmax` reports `155.04 MHz` while overall `Setup WS` is `+7.3084 ns` at `20 ns` — the gap typically reflects different path scopes, such as internal register-to-register timing vs. I/O-constrained endpoints (`Reg-to-Reg Setup WS` prints `N/A` in `summary.rpt`).)*

**Timing takeaway:** Hold and setup pass at every corner (`+0.1222 ns` minimum hold slack at `min_ff_n40C_1v95`; `+7.3084 ns` minimum setup slack and `155.04 MHz` worst-corner `Fmax` at `max_ss_100C_1v60`). However, the slow-slow corners (`ss_100C_1v60`, 100 °C / 1.60 V) show **67–131 max slew violations** (peaking at `131` under max RC) because weaker transistor drive and higher wire RC slow signal edges past the library transition limit, though timing slack remains comfortable.

---

## 5. Warnings & Notices Log (All Flow Stages)

Recorded warning-count keys across steps `33+` included `DRT-0349: 10`, `STA-1140: 52`, and `PDN-1051: 1`, with per-step `flow__warnings__count` entries of `3`, `8`, `18`, and `116` (mostly repeated PDK `.lib` metadata messages).

| Stage / Tool | Code / Exact Warning | Count / Scope | Explanation |
| :--- | :--- | :--- | :--- |
| Yosys / ABC (`06-yosys-synthesis`) | `ABC: Warning: The network is combinational (run "fraig" or "fraig_sweep").` | ×14 | Routine ABC message when mapping extracted combinational sub-networks without sequential cells. |
| Yosys / ABC (`06-yosys-synthesis`) | `ABC: Warning: Detected 9 multi-output cells (for example, "sky130_fd_sc_hd__fa_1").` | ×1 | Sky130 PDK notice: 9 library cells (e.g., full adder `fa_1`) have multiple outputs and are handled separately by ABC's single-output mapper. Safe to ignore. |
| OpenSTA / OpenROAD (`12`–`32`) | `Warning 1171` / `[WARNING STA-1171]`: `... default_fanout_load is 0.0.` | Repeated across `tt`/`ss`/`ff` | Comes from Sky130 `sky130_fd_io` pad/stub `.lib` files (`vccd_lvc`, `vssd_lvc`, `vddio_hvc`, `vssio_hvc`, `gpiov2_pad`, `slices_stubs`, `analog_stubs`), not my RTL. Benign PDK metadata warning. |
| OpenSTA (multi-corner steps `33+`) | `[WARNING STA-1140] ... library <name> already exists.` | `52` | Occurs when multi-corner STA loads Sky130 `sky130_fd_io` and `sky130_fd_sc_hd` Liberty files whose internal library name is already resident in memory. Benign flow artifact. |
| OpenDB (`13`, `14`, `27`) | `[WARNING ODB-0220] WARNING (LEFPARS-2008): NOWIREEXTENSIONATPIN statement is obsolete in version 5.6 or later.` | Repeated | Legacy LEF syntax inside Sky130 tech/cell LEF files. Benign parser warning. |
| OpenROAD (`13`–`31`) | `[WARNING ORD-2056] The following 2 liberty cell(s) do not have LEF masters and will be marked as dont-use:` | Repeated | Two Liberty-only cells lack physical LEF views, so OpenROAD safely marks them `dont-use` and skips them. |
| OpenROAD (`16`, `27`, `29`) | `[WARNING ORD-0039] .openroad ignored with -python` | ×3 | Startup notice that `.openroad` Tcl scripts are skipped when running OpenROAD in Python `odb` mode. Benign. |
| PDN Generator (`21-openroad-generatepdn`) | `[WARNING PDN-1051] No instances found for grid (macro).` | `1` | Expected because this stopwatch contains only standard cells and no hard macros (e.g., SRAM blocks). |
| Apply DEF Template (`27-odb-applydeftemplate`) | `[WARNING] Bterm VPWR is declared as a 'POWER' pin. It will be ignored.` / `VGND ... 'GROUND' pin` | ×2 | Expected: the template pin copier skips `VPWR`/`VGND` because PDN (`21-openroad-generatepdn`) already creates the power/ground grid. |
| Detailed Router (`DRT`) | `[WARNING DRT-0349] LEF58_ENCLOSURE with no CUTCLASS is not supported. Skipping for layer mcon / via / via2 / via3 / via4` | `10` | Known Sky130A tech-LEF vs. TritonRoute parser compatibility notice on via cut layers. Final layout still achieved `0` routing DRC errors, `0` Magic DRC errors, and `19/19` precheck pass. |
| Post-PnR STA (`*-openroad-stapostpnr`) | `Max Slew Vios`: `67` (`min_ss`), `95` (`nom_ss`), `131` (`max_ss`) | Slow corner only | Real electrical-quality notice (not a flow failure): weaker drive + worst RC at 100 °C / 1.60 V lengthens transitions past the library limit, though setup/hold checks pass across all 9 corners. |
| Magic DRC (`magic_drc.txt`) | `[INFO]: Should be divided by 3 or 4` (with `COUNT: 0`) | Info | Standard Magic footer note; `COUNT: 0` confirms zero DRC errors. |

*(Zero lint errors/warnings in Verilator, zero problems in Yosys `pre_synth_chk.rpt`/`chk.rpt`/`latch.rpt`, and zero antenna violations.)*

---

## 6. RTL-to-GDSII Flow Steps (In My Own Words)

1. **Synthesis (`06-yosys-synthesis`):** Converts my Verilog code in `src/project.v` into a gate-level netlist made solely from Sky130 standard cells (`dfxtp`/`edfxtp` flip-flops, `and`/`or`/`nor`/`nand`/AOI/OAI gates, and muxes) while optimizing boolean logic and checking for inferred latches or obvious RTL bugs (`0 problems`).
2. **Floorplan (`13-openroad-floorplan` – `21-openroad-generatepdn`):** Sets the 1×1 Tiny Tapeout die boundary (`161.0 × 111.52 µm`) and core (`155.48 × 106.08 µm`), places I/O pins along the top edge, cuts standard-cell rows, adds `225` `tapvpwrvgnd` substrate/well ties plus endcaps, and builds the power distribution network (horizontal `met1` rails fed by 4 pairs of vertical upper-metal `VPWR`/`VGND` straps).
3. **Placement (`28-openroad-globalplacement`, `32-openroad-repairdesignpostgpl`, `34-openroad-detailedplacement`):** Assigns `(x, y)` coordinates to all standard cells. Global placement spreads the `882` active cells to shorten wires and reduce congestion, design repair buffers high-fanout/long nets, and detailed placement snaps every cell onto legal row sites with no overlaps (utilisation `68.58%` pre-DPL → `66.85%` post-DPL), while `972` `fill`/`decap` cells fill spare sites.
4. **Clock-Tree Synthesis (`35-openroad-cts`):** Builds a balanced network of `63` clock buffers (`clkbuf` and `clkdlybuf4s50` delay buffers) from `clk` to all `169` flip-flops so the clock edge arrives at nearly the same instant everywhere, holding worst-corner skew magnitude to `0.4732 ns` (hold) / `0.3254 ns` (setup) at `max_ss_100C_1v60`.
5. **Routing (`39-openroad-globalrouting` → Detailed Routing):** Physically wires every net across stacked metal layers and vias for **23,652 µm** total wire length. Global routing plans congestion-free channels, and detailed routing draws foundry-legal traces — resolving transient DRC errors from `20` (iter 1) → `14` (iter 2) → **`0` (iter 3–4)** — with `3` `diode` cells protecting gates against antenna charge (`0` violations).
6. **DRC (Design Rule Check — Magic & KLayout):** Checks every polygon in the final GDSII against Sky130 foundry rules (widths, spacings, via enclosures, off-grid shapes, zero-area geometries, and well checks). Magic returned **`COUNT: 0`** and all **19/19** Tiny Tapeout precheck checks passed.
7. **LVS (Layout vs. Schematic — Netgen):** Extracts a netlist back out of the drawn physical layout and compares it graph-by-graph against the synthesized netlist. Netgen reported **`0` mismatches** across devices, nets, properties, and pins, confirming the silicon layout matches my Verilog circuit.

---

## 7. Layout Screenshots & Annotations

### 3D GDS Viewer — Full Tile Overview
![3D GDS Viewer overview of tt_um_prime2605_digital_stopwatch](layout-3d-overview.png)
- **Power rails & vertical straps:** The 4 pairs (8 thick dark-purple vertical `met4` stripes) running top-to-bottom distribute `VPWR` and `VGND` into the horizontal `met1` rails spanning every cell row.
- **Standard cells:** The pale-tan horizontal rows beneath the metal routing contain all `2,079` placed instances (`882` active logic/buffer cells + `972` fill/decap + `225` tap cells).
- **My logic:** The densest blue routing clusters run down the left-center column (between the first two power-strap pairs) and across the center-bottom region; outer margins and corners hold lighter fill/decap padding.

### 3D GDS Viewer — Active Logic Close-Up *(capture after pressing `1` to hide Fill/Decap/Tap)*
![3D GDS Viewer close-up with Fill, Decap, and Tap hidden](layout-3d-logic-closeup.png)
- Annotate arrows pointing to: **(1) standard cells**, **(2) power rails & vertical straps**, and **(3) stopwatch logic cluster**.

### 2D Full GDS Render
![2D GDS render of tt_um_prime2605_digital_stopwatch](gds_render.png)
- Full `161.0 × 111.52 µm` tile inside the dark-teal boundary, showing top-edge I/O pin tabs and horizontal standard-cell rows packed across the core.
