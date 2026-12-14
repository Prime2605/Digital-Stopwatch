# SPDX-FileCopyrightText: 2026 Prime2605
# SPDX-License-Identifier: Apache-2.0

import cocotb
from cocotb.clock import Clock
from cocotb.triggers import ClockCycles, Timer

CLOCK_PERIOD_NS = 100       # 10 MHz
CLOCKS_PER_10MS = 100_000


async def reset_dut(dut):
    """Apply the synchronous active-low reset and check the idle outputs."""
    dut.ena.value = 1
    dut.ui_in.value = 0
    dut.uio_in.value = 0
    dut.rst_n.value = 0

    await ClockCycles(dut.clk, 4)
    dut.rst_n.value = 1
    await ClockCycles(dut.clk, 2)
    await Timer(1, unit="ns")

    assert read_elapsed(dut) == 0
    assert int(dut.uio_oe.value) == 0xFF


def read_elapsed(dut):
    """Combine the two output buses into the 16-bit centisecond count."""
    low = int(dut.uo_out.value)
    high = int(dut.uio_out.value)
    return (high << 8) | low


async def pulse_start_stop(dut):
    """Create one rising edge on ui_in[0] to toggle run/pause."""
    dut.ui_in.value = 0
    await ClockCycles(dut.clk, 1)
    dut.ui_in.value = 1
    await ClockCycles(dut.clk, 1)
    dut.ui_in.value = 0
    await ClockCycles(dut.clk, 1)
    await Timer(1, unit="ns")


@cocotb.test()
async def test_reset_and_idle(dut):
    """Reset clears elapsed time and the stopwatch stays stopped."""
    cocotb.start_soon(Clock(dut.clk, CLOCK_PERIOD_NS, unit="ns").start())
    await reset_dut(dut)

    await ClockCycles(dut.clk, 2 * CLOCKS_PER_10MS)
    await Timer(1, unit="ns")
    assert read_elapsed(dut) == 0


@cocotb.test()
async def test_10ms_timebase(dut):
    """One count appears on the 100,000th clock after reset/start sequence."""
    cocotb.start_soon(Clock(dut.clk, CLOCK_PERIOD_NS, unit="ns").start())
    await reset_dut(dut)
    await pulse_start_stop(dut)

    # Five divider clocks have elapsed since reset. After 99,994 more,
    # the divider is one cycle short of the 10 ms terminal count.
    await ClockCycles(dut.clk, CLOCKS_PER_10MS - 6)
    await Timer(1, unit="ns")
    assert read_elapsed(dut) == 0

    await ClockCycles(dut.clk, 1)
    await Timer(1, unit="ns")
    assert read_elapsed(dut) == 1


@cocotb.test()
async def test_pause_and_resume(dut):
    """Elapsed time freezes while paused."""
    cocotb.start_soon(Clock(dut.clk, CLOCK_PERIOD_NS, unit="ns").start())
    await reset_dut(dut)

    await pulse_start_stop(dut)  # Start
    await ClockCycles(dut.clk, CLOCKS_PER_10MS)
    await Timer(1, unit="ns")
    assert read_elapsed(dut) == 1

    await pulse_start_stop(dut)  # Pause
    await ClockCycles(dut.clk, 2 * CLOCKS_PER_10MS)
    await Timer(1, unit="ns")
    assert read_elapsed(dut) == 1


@cocotb.test()
async def test_clear_and_restart(dut):
    """Clear resets elapsed time, stops the stopwatch, and permits restart."""
    cocotb.start_soon(Clock(dut.clk, CLOCK_PERIOD_NS, unit="ns").start())
    await reset_dut(dut)

    await pulse_start_stop(dut)
    await ClockCycles(dut.clk, CLOCKS_PER_10MS)
    await Timer(1, unit="ns")
    assert read_elapsed(dut) == 1

    # ui_in[1] is a synchronous, active-high clear request.
    dut.ui_in.value = 0b00000010
    await ClockCycles(dut.clk, 1)
    dut.ui_in.value = 0
    await ClockCycles(dut.clk, 1)
    await Timer(1, unit="ns")
    assert read_elapsed(dut) == 0

    # Clear also stops the stopwatch; a new start is required.
    await ClockCycles(dut.clk, 2 * CLOCKS_PER_10MS)
    await Timer(1, unit="ns")
    assert read_elapsed(dut) == 0

    await pulse_start_stop(dut)
    await ClockCycles(dut.clk, CLOCKS_PER_10MS)
    await Timer(1, unit="ns")
    assert read_elapsed(dut) == 1
