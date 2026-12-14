import cocotb
from cocotb.clock import Clock
from cocotb.triggers import Timer, ClockCycles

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
