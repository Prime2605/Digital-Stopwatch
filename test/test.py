import cocotb
from cocotb.clock import Clock
from cocotb.triggers import Timer, ClockCycles

# Clock configuration: 10 MHz
CLOCK_PERIOD_NS = 100

# 10 ms = 100,000 clock cycles at 10 MHz
CLOCKS_PER_10MS = 100_000

async def reset_dut(dut):
    dut.ena.value = 1
    dut.ui_in.value = 0
    dut.uio_in.value = 0
    dut.rst_n.value = 0

    await ClockCycles(dut.clk, 5)
    dut.rst_n.value = 1
    await ClockCycles(dut.clk, 2)


async def pulse_start_stop(dut):
    dut.ui_in.value = 1
    await ClockCycles(dut.clk, 1)
    dut.ui_in.value = 0
    await ClockCycles(dut.clk, 1)


def read_elapsed(dut):
    low = int(dut.uo_out.value)
    high = int(dut.uio_out.value)
    return (high << 8) | low
    
@cocotb.test()
async def test_10ms_timebase(dut):
    """Verify one centisecond tick at a 10 MHz input clock."""
    cocotb.start_soon(
        Clock(dut.clk, CLOCK_PERIOD_NS, unit="ns").start()
    )

    await reset_dut(dut)
    await pulse_start_stop(dut)

    # Allow one complete 10 ms interval after starting.
    # The divider is free-running, so its phase is already advancing.
    await ClockCycles(dut.clk, CLOCKS_PER_10MS)
    await Timer(1, unit="ns")

    assert read_elapsed(dut) == 1, (
        f"Expected 1 centisecond after 10 ms, "
        f"got {read_elapsed(dut)}"
    )
