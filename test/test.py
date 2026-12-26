import cocotb
from cocotb.clock import Clock
from cocotb.triggers import ClockCycles, Timer

CLOCK_PERIOD_NS = 100
CYCLES_PER_CS = 100_000

def read_time(dut):
    return (int(dut.uio_out.value) << 8) | int(dut.uo_out.value)

async def setup(dut):
    dut.ena.value = 1
    dut.ui_in.value = 0
    dut.uio_in.value = 0
    dut.rst_n.value = 0
    cocotb.start_soon(Clock(dut.clk, CLOCK_PERIOD_NS, unit="ns").start())
    await ClockCycles(dut.clk, 5)
    dut.rst_n.value = 1
    await ClockCycles(dut.clk, 2)

async def pulse(dut, bit):
    dut.ui_in.value = int(dut.ui_in.value) | (1 << bit)
    await ClockCycles(dut.clk, 2)
    dut.ui_in.value = int(dut.ui_in.value) & ~(1 << bit)
    await ClockCycles(dut.clk, 2)

async def wait_cs(dut, n=1):
    await ClockCycles(dut.clk, n*CYCLES_PER_CS + 2)
    await Timer(1, unit="ns")

async def choose_lap(dut, n):
    v = int(dut.ui_in.value)
    dut.ui_in.value = (v & ~(7 << 3)) | ((n & 7) << 3)
    await ClockCycles(dut.clk, 2)

@cocotb.test()
async def test_reset_and_stopwatch(dut):
    await setup(dut)
    assert read_time(dut) == 0
    await pulse(dut, 0)
    await wait_cs(dut)
    assert read_time(dut) == 1
    await pulse(dut, 0)
    await wait_cs(dut, 2)
    assert read_time(dut) == 1

@cocotb.test()
async def test_capture_and_retrieve_laps(dut):
    await setup(dut)
    await pulse(dut, 0)
    await wait_cs(dut)
    await pulse(dut, 2)  # Save 1 cs in lap 0
    await wait_cs(dut)
    await pulse(dut, 2)  # Save 2 cs in lap 1
    dut.ui_in.value = int(dut.ui_in.value) | (1 << 6)
    await choose_lap(dut, 0)
    assert read_time(dut) == 1
    await choose_lap(dut, 1)
    assert read_time(dut) == 2

@cocotb.test()
async def test_capacity_and_overflow(dut):
    await setup(dut)
    await pulse(dut, 0)
    for _ in range(8):
        await wait_cs(dut)
        await pulse(dut, 2)
    await wait_cs(dut)
    await pulse(dut, 2)  # Ninth request must be rejected
    dut.ui_in.value = int(dut.ui_in.value) | (1 << 7)
    await ClockCycles(dut.clk, 2)
    assert (int(dut.uio_out.value) & 0x0F) == 8
    assert (int(dut.uo_out.value) & 1) == 1
    dut.ui_in.value = int(dut.ui_in.value) & ~(1 << 7)
    dut.ui_in.value = int(dut.ui_in.value) | (1 << 6)
    await choose_lap(dut, 0)
    assert read_time(dut) == 1
    await choose_lap(dut, 7)
    assert read_time(dut) == 8

@cocotb.test()
async def test_clear_lap_memory(dut):
    await setup(dut)
    await pulse(dut, 0)
    await wait_cs(dut)
    await pulse(dut, 2)
    dut.ui_in.value = int(dut.ui_in.value) | (1 << 1)
    await ClockCycles(dut.clk, 2)
    dut.ui_in.value = int(dut.ui_in.value) & ~(1 << 1)
    await ClockCycles(dut.clk, 2)
    assert read_time(dut) == 0
    dut.ui_in.value = int(dut.ui_in.value) | (1 << 7)
    await ClockCycles(dut.clk, 2)
    assert (int(dut.uio_out.value) & 0x0F) == 0
    assert (int(dut.uo_out.value) & 1) == 0
