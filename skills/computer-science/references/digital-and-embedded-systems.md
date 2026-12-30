# Digital and embedded systems

Read this for logic timing and clock crossings, choosing a microcontroller, FPGA or small computer,
interrupts, DMA with a cache, real-time deadlines, watchdogs, flash and firmware updates, serial
buses that fail, chip errata, EU rules for connected devices, and wiring a small board to a machine.

`c-coding` and `c-security` hold the C language, `electronics` the analog side of the board,
`plc-and-machine-networks` industrial controllers, `machine-data` reading a machine over its
network, `shop-floor-network` where such a board may connect, and `privacy-and-compliance` the Cyber
Resilience Act's duties. It builds on binary and Boolean algebra, C, and the resistor-capacitor
charging in `differential-equations`.

**Never put a general-purpose board in a safety function:** an emergency stop, guard, light curtain,
two-hand control, burner or press. Rules 20 to 22 say what's allowed.

## Rules

### Choosing

1. **Pick the simplest part that meets the deadline.**

   | Part | Good for | Stops when |
   |---|---|---|
   | Microcontroller | Microseconds, low power, one job | Rich screens, big files |
   | Small Linux computer | Networks, cameras, storage | Deadlines near a millisecond, power cuts |
   | FPGA | Nanoseconds, many streams | No one to maintain it |
   | PLC or listed remote I/O | Machines, 24 V, service by others | High data rates |

2. **Read the errata sheet before the schematic is final, for the stepping on your chip.** On the
   RP2350's A2 stepping an input can hold itself near 2.2 V against the internal pull-down. A
   resistor of 8.2 kΩ or less wins (fact `emb-errata`). A3 fixes it.

### Logic and timing

3. **A slower clock fixes setup and never hold.** Hold compares two paths from the same edge, so a
   part that fails it fails at any speed. Add delay or cut skew.
4. **Size a synchronizer at the slow corner, not at typical.** Mean time between failures is
   e^(t/τ)/(Tw × f_clock × f_data). With 1.83 ns to settle, a 50 ps window, 500 MHz and 50 MHz, a τ
   of 30 ps gives trillions of years and 90 ps **9 minutes**.
5. **One synchronizer per bit is wrong for a number.** Use Gray code for a counter, a handshake or
   asynchronous FIFO for data.

### Numbers

6. **Widen before multiplying.** `uint16_t a = 50000; a * a` overflows signed `int` on a 32-bit
   chip, which is undefined, and gives 63,744 where `int` is 16 bits. Write `(uint32_t)a * a`.
7. **A shift filter stalls.** `y += (x - y) >> 6` climbs from 0 toward 1,000 and stops at **937**,
   falls to it exactly, if signed. Keep extra fraction bits in `y`. In Q15, −1 × −1 wraps to
   −1.

### Interrupts, DMA and tasks

8. **`volatile` makes the compiler do the access. That's all.** It isn't atomic, isn't a barrier for
   other memory and does nothing to a cache. `n++` in two contexts loses counts, and a 64-bit tick
   read on a 32-bit core can tear. Mask the interrupt, or use 32-bit atomics.
9. **A DMA buffer owns whole cache lines.** On a Cortex-M7 a line is 32 bytes, so align to 32 and
   round 100 bytes up to 128 (fact `emb-align`). Invalidate before starting a receive, so nothing
   dirty lands on top of it, and again after, since the core may have fetched ahead. Clean before a
   send. Without the alignment, the invalidate throws away a neighbor's data. Or use uncached,
   DMA-reachable RAM.
10. **On FreeRTOS, an interrupt that calls the kernel needs a priority at or below the limit** (fact
    `emb-rtos`). On Cortex-M3 and up, a number below the limit isn't allowed, and reset leaves 0. It
    passes on the bench and corrupts a queue later. Turn on `configASSERT`.
11. **Check deadlines by response time, with blocking, not by utilization.** Add the longest lower
    lock (fact `emb-block`), or one per inherited mutex. A flash erase that stalls the core counts.
    The longest time you measured is only a floor for the worst case.
12. **Guard shared data with a mutex that has priority inheritance, not a plain semaphore.** Without
    it, a middling task can hold up an urgent one. Take on an RTOS when one loop and interrupts
    can't meet the deadlines, and pick one your chip's maker maintains.

### Staying up

13. **Kick the watchdog once, after every task has reported in.** A timer interrupt that does it
    proves only that the timer runs. Its clock is loose: one 32 kHz source is 29.5 to 34 over
    voltage and temperature (fact `emb-lsi`), so "100 ms" is 94 to 108. Log each reset's cause.
14. **Flash wears and has rules.** Parts with error correction usually take one write per unit per
    erase, so the old trick of clearing one more bit fails. Set the brownout level above what flash
    writes need.
15. **Update to a second slot:** verify the signature, boot on trial, let the new image pass its own
    test and confirm, else fall back. **Raise the anti-rollback version only after it confirms.**
    Burned earlier, it locks out the old image too, and a bad build is then a brick.

### Buses

16. **Know what each one can't do,** and look at the wire with a scope before blaming code. A logic
    analyzer hides slow edges.

    | Bus | Stops when | Fault to look for first |
    |---|---|---|
    | UART | Clocks differ by over about 2% a side | 115,200 from 8 MHz by a whole ×16 divider: 8.5% off |
    | I2C | Over 400 pF, or off the board | Weak pull-ups; data held low: send nine clocks |
    | SPI | Long wires | Wrong clock mode; ringing clock; two selects low |
    | RS-485 | Over 32 unit loads, or grounds about 7 V apart | Terminators; direction released late; A and B swapped |
    | CAN | Long stubs; length by bit rate | Not 60 Ω with power off (40: three terminators) |
    | CAN FD | One classical-only node on the bus | Errors only in the fast part: delay compensation off |
    | USB | 5 m (USB 3: 1 to 3), or machine ground | Ground loop, drop |
    | IO-Link | 20 m, one device per port | Port set to plain switching mode |

17. **On I2C, work out both pull-up limits.** Most is rise time/(0.85 × capacitance). Least is
    (supply − 0.4 V)/3 mA. At 400 pF and 400 kHz they cross above 3 V: the parts need 6 mA outputs
    (fact `emb-i2c`), or split the bus.
18. **External idle bias uses up an RS-485 bus:** up to 20 of its 32 unit loads (fact `emb-bias`),
    leaving 12 standard nodes, or 96 at an eighth. Receivers with built-in failsafe avoid it.
19. **A CAN FD data bit may be shorter than the transceiver's loop delay,** if transmitter delay
    compensation is on (fact `emb-tdc`). In the slow part, count that delay twice, once for each
    end.

Level shifting: a "5 V tolerant" pin is often only so while the chip has power, and its analog pins
often aren't. On I2C use an open-drain type.

### On a machine

20. **Leave the machine's own safety and motion alone.** This maker rules out safety use
    (fact `emb-risk`). A guard or stop goes to a safety-rated controller, designed and validated by
    someone qualified for it. Logging through an isolated input is fine.
21. **Read, don't drive.** Isolate each signal, and take power from the board's own listed supply.
    Industrial 24 V sags and spikes. Never land a wire on a safety circuit, even to "only watch" it.
22. **Work inside the cabinet is for a qualified person with the power locked out,** each drive left
    for its label's wait and its DC bus tested dead (fact `tf-wait`), and at work with the
    employer's and maker's consent. At home, switch mains with a listed product, not a bare relay
    board.

### On a network, in the EU

23. **The day each unit reaches the market decides, wired or not.** Machines have their own rules
    from January 20, 2027 (fact `teg-date`). Internet radio gear, radio toys, wearables: cyber rules
    since 1 August 2025. Those are repealed on 11 December 2027 (fact `emb-red`), the day the Cyber
    Resilience Act applies in full (fact `pc-cra-dates`), so EN 18031 alone won't do after that.
    Substantially modified old units fall under it.
24. **Reporting is live now, and covers products already sold** (fact `emb-old`), discontinued ones
    included. The Act's own standards are late (fact `emb-std`): check which are cited before
    promising one.
25. **Anywhere:** no shared default password, signed updates, debug port locked, and a stated end of
    support.

MISRA C is at its 2025 edition, for C18 and earlier (fact `emb-misra`). Its rules aim at predictable
code, CERT C's at exploitable bugs.

### Worked examples

Each was solved two ways. The numbers are made up.

- **Three tasks at 65% load,** under the 78% bound for three: 1 ms every 5, 3 every 12, 6 every 30.
  A logger can lock the core for 5 ms to erase flash. Worst responses are **6, 10 and 22 ms**. Only
  the most urgent task misses.
- **I2C at 400 kHz with 300 pF:** at most 1,180 Ω. At 3.3 V the least is 967, so 1 kΩ fits. At 5 V
  the least is 1,533: **nothing fits**.
- **CAN at 1 Mbit/s,** 700 ns for propagation, 210 ns loop delay, 5 ns/m: **28 m**. Counting the
  delay once says 49.

```python
from math import ceil


def response(tasks, i, blocking):
    """tasks is [(worst time, period), ...], most urgent first."""
    own, period = tasks[i]
    r, new = 0, own + blocking
    while r < new <= period:
        r, new = new, own + blocking + sum(ceil(new / t) * c for c, t in tasks[:i])
    return new  # over the deadline is a miss


tasks = [(1, 5), (3, 12), (6, 30)]
assert [response(tasks, i, 5) for i in range(3)] == [6, 10, 22]
```

### Second checks

- Toggle a pin around each task and watch it for an hour, not a second.
- Pull the power 1,000 times during an update before shipping it.
- Test hot, cold and at the lowest supply.

## Mistakes

- **"It works with the debugger attached."** Timing and the watchdog change.

- **Modbus registers off by one.** Manuals count from 1 or 40001, the wire from 0. Word order for
  32-bit values varies too.

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Safety | A general-purpose board in a stop or guard circuit | `BLOCKER` | Rule 20 |
| Deadlines | Utilization only, no blocking term | `BLOCKER` | Rule 11 |
| Watchdog | Kicked from a timer interrupt | `BLOCKER` | Rule 13 |
| Updates | Unsigned, one slot, or version raised early | `BLOCKER` | Rule 15 |
| Cache | DMA buffer not aligned and padded to lines | `BLOCKER` | Rule 9 |
| Shared data | Only `volatile` | `GAP` | Rule 8 |
| EU | EN 18031 alone for units after 2027-12-11 | `DRIFT` | Rule 23 |

## Why

### Response time instead of utilization

- **The advice:** add each task's blocking and compute its worst response.
- **The reason:** a lock hurts the most urgent task most, and average load doesn't show it.
- **What others do, and why:** they keep load under 69%, which is safe when nothing blocks.
- **What it costs:** keeping a table of worst times.
- **When to choose differently:** one loop, no deadlines.

### Confirm before raising the version

- **The advice:** the new image proves itself before the old one is locked out.
- **The reason:** a signature says who built it, not that it boots here.
- **What others do, and why:** they raise it at install, to shut old flawed images out sooner.
- **What it costs:** minutes more of exposure.
- **When to choose differently:** the old image is under attack and you can reach devices by hand.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `emb-errata` | One input fault, one stepping | [RP2350 data sheet](https://datasheets.raspberrypi.com/rp2350/rp2350-datasheet.pdf) | "low impedance source of 8.2 kΩ or less will overcome the erroneous leakage" | 2026-12-29 | 2027-12-29 |
| `emb-align` | Cache calls work on lines | [Arm CMSIS](https://arm-software.github.io/CMSIS_6/latest/Core/group__Dcache__functions__m7.html) | "address (aligned to 32-byte boundary)" | 2026-12-29 | 2028-12-29 |
| `emb-rtos` | Which interrupts may call the kernel | [FreeRTOS port.c](https://github.com/FreeRTOS/FreeRTOS-Kernel/blob/main/portable/GCC/ARM_CM4F/port.c) | "from interrupts that have been assigned a priority at or below" | 2026-12-29 | 2027-12-29 |
| `emb-block` | What to add for blocking | [University of Utah, CS 5785](https://my.eng.utah.edu/~cs5785/slides/24.pdf) | "Each task gets blocking term with length of the longest critical section in a lower-priority task" | 2026-12-29 | 2028-12-29 |
| `emb-lsi` | A watchdog clock's spread, kHz | [STM32L476 data sheet](https://www.st.com/resource/en/datasheet/stm32l476rg.pdf) | "VDD = 1.62 to 3.6 V, TA = -40 to 125 °C 29.5 - 34" | 2026-12-29 | 2028-12-29 |
| `emb-i2c` | A full bus at 400 kHz | [NXP UM10204](https://www.nxp.com/docs/en/user-guide/UM10204.pdf) | "In order to drive full bus load at 400 kHz, 6 mA IOL is required at 0.6 V VOL." | 2026-12-29 | 2028-12-29 |
| `emb-bias` | What bias resistors cost | [TI SLLA272D](https://www.ti.com/lit/an/slla272d/slla272d.pdf) | "failsafe biasing contributes up to 20 unit loads of bus loading" | 2026-12-29 | 2028-12-29 |
| `emb-tdc` | Bits shorter than the delay | [Microchip, CAN FD module](https://onlinedocs.microchip.com/oxy/GUID-7112B2B7-9230-4367-BBFB-942C5B51D8BF-en-US-15/GUID-7D07131B-6085-413D-A85F-35899E920955.html) | "To enable a data phase bit time that is shorter than the transceiver loop delay" | 2026-12-29 | 2028-12-29 |
| `emb-risk` | The maker rules out safety use | [RP2350 data sheet](https://datasheets.raspberrypi.com/rp2350/rp2350-datasheet.pdf) | "safety-critical applications (including life support systems and other medical devices)" | 2026-12-29 | 2027-12-29 |
| `emb-red` | The radio rules' last day | [Regulation 2026/339](https://eur-lex.europa.eu/eli/reg_del/2026/339/oj/eng) | "Delegated Regulation (EU) 2022/30 is repealed with effect from 11 December 2027" | 2026-12-29 | 2027-12-01 |
| `emb-old` | Reporting covers old products | [European Commission, 2026-09-11](https://commission.europa.eu/news-and-media/news/safer-and-more-secure-digital-products-2026-09-11_en) | "including those already on the market" | 2026-12-29 | 2027-12-29 |
| `emb-std` | The Act's standards are late | [European Commission](https://digital-strategy.ec.europa.eu/en/policies/cra-standardisation) | "extend the deadline for the delivery of all vertical standards" | 2026-12-29 | 2027-03-01 |
| `emb-misra` | The current edition | [MISRA](https://misra.org.uk/misra-c/) | "maintaining support to the C11 and C18 (and earlier) versions of the C language" | 2026-12-29 | 2027-12-29 |

## Sources

| Source | Used for | License |
|---|---|---|
| Makers' data sheets, in the table | Limits, errata, buses | Short quotes |
| European Commission pages | EU dates | CC BY 4.0 |
| University slides | Deadlines | Short quotes |
| FreeRTOS and CMSIS | Priorities, cache | MIT; Apache-2.0 |

From memory: the USB, IO-Link, UART and RS-485 ground limits, Modbus numbering, and that EU dates
count by unit, not model. The MISRA rules and the CAN and safety standards are sold and weren't
read. Modbus's site refused automated reading. Nothing here ran on a board. No embedded, safety or
legal expert has reviewed this.
