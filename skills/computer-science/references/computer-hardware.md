# Computer hardware

Read this for how a computer is built, as its buyer and its programmer need it: reading a data sheet
or a benchmark, choosing a workstation, a server or a shop-floor PC, why a fast drive went slow,
memory channels and error checking, graphics cards and AI chips, RAID and rebuilds, crashes that
come from hardware, and finding the bottleneck by hand.

`one-core-speed` holds caches and vector code, `using-every-core` Amdahl's law for cores,
`performance-and-concurrency` profilers, and `backup-and-recovery` and `staying-up` copies and
spares. It builds on arithmetic with units, on `operating-systems` for what a flush does, and on
`electronics` for power and heat.

## Rules

1. **Safety first.** Never open a power supply: it holds a dangerous charge after it's unplugged. A
   PC inside a machine's cabinet is for a qualified person, with the machine locked out, its drives
   left for their labels' wait, and everything in reach tested dead (fact `tf-wait`).
2. **Find the bottleneck before buying.** Work out what each part could do at best, by hand. The
   smallest answer is the limit, and a faster anything else changes nothing.
3. **Bytes moved usually beat calculations done.** Count both.
4. **Read the footnotes first.** "Up to" means the best case: a short burst, many requests at once,
   an empty drive, a cold chip.
5. **Match the test to your load:** one request at a time or many, small blocks or large, seconds or
   hours, flushed or not.
6. **Buy the support date as well as the part.** Systems, firmware and spares all end.
7. **Suspect hardware early** when unrelated programs crash, or files change with nobody writing
   them. For blue screens, suspect drivers first.

### What each part really limits

| Part | Rule of thumb | Where it stops |
|---|---|---|
| Processor | Low clock under full load is normal: power and heat set it, not the "boost" figure | One busy thread. More cores won't help it |
| Memory speed | Channels × 8 bytes × transfers per second. Fill every channel | Desktops, small servers: 2. Others: 4 to 12 |
| Four sticks on a desktop | Often much slower than two: one current chip drops from 5600 to 3600 (fact `chw-four`) | Buy two large ones |
| PCIe | About 1 GB/s a lane at generation 3, doubling each time, less 5 to 25% | A slot's shape isn't its lanes. Read the board's manual |
| Graphics card (GPU) | Large, regular, parallel work that stays on the card | Its memory. Past that, everything crosses PCIe |
| AI chip (NPU) | Small models at low power. Windows' own features ask for 40 TOPS, trillion operations a second | Large language models: memory speed sets those |
| Solid-state drive (SSD) | Look at one request at a time, and at sustained writes | Sheets may print the first, as QD1 |
| Hard drive | Big files in order, about 200 MB/s. Seeks: about 75 a second one at a time, to 170 with a queue | Small random work |

### Drives: what goes wrong with no error shown

- **The fast part of an SSD runs out.** Many use a small, fast cache. A data sheet's write figure
  holds only for "a specific data transfer size" (fact `chw-cache`). Past it, the speed can fall by
  five times, and the cache shrinks as the drive fills.
- **Flushes tell a database drive from a desktop one.** With power-loss protection, the drive can
  safely answer at once. Without it, a desktop drive did about 300 flushes a second in 2018
  (fact `chw-flush`). A drive with neither the parts nor the delay may be answering falsely.
- **Endurance (TBW) counts what you write, not what the drive writes inside.** The maker has already
  allowed for that. The warranty ends at the years or the TBW, whichever comes first (fact
  `chw-tbw`).
- **Shingled hard drives (SMR)** write in overlapping tracks and stall for seconds in a rebuild.
  They aren't recommended for ZFS (fact `chw-smr`). Search the full model number before buying.
- **An unplugged SSD forgets,** faster if worn or stored warm. Don't archive on one.
- **RAID keeps you running. It isn't a backup.** With large drives, use two-drive redundancy or
  mirrors, scrub every month, and don't buy all the drives from one batch.

### Memory and calculations that are wrong

- **ECC memory fixes one flipped bit and reports it.** About a third of machines in a 2009 study saw
  a correctable error in a year (fact `chw-errors`). Use it where a wrong number costs money, and
  **check it's on:** `/sys/devices/system/edac` on Linux, `Win32_PhysicalMemoryArray`'s
  `MemoryErrorCorrection` 5 or 6 on Windows.
- **DDR5's "on-die ECC" isn't that.** It doesn't protect the trip to the processor, seldom reports,
  and doesn't stop Rowhammer, where reading one row flips bits in the next (fact `chw-ondie`).
- **Processors can compute wrongly in silence.** Google found a few such cores per several thousand
  machines (fact `chw-cores`). Checksum large data at both ends.
- **Intel's 13th and 14th generation desktop chips** could be worn by too much voltage (fact
  `chw-vmin`). Update the BIOS, use Intel's default settings, and claim the longer warranty for a
  worn one.

### Hand estimates

- **Roofline:** speed is the smaller of the chip's peak and memory speed × calculations per byte.
- **Little's law:** requests in flight = rate × time each. 256 waiting, at a million a second, is
  256 microseconds each.
- **Bandwidth × delay:** a 1 Gbit/s link with an 80 ms round trip needs 10 MB on its way to stay
  full.
- **Amdahl:** the part you don't speed up sets the limit, copying included.

```python
import math


def bus_gb_s(channels: int, mt_s: int) -> float:
    return channels * 8 * mt_s / 1000


def roofline(peak: float, bus: float, flop: float, byte: float) -> float:
    return min(peak, bus * flop / byte)


def copy_seconds(gb: float, cache: float, fast: float, slow: float) -> float:
    return min(gb, cache) / fast + max(gb - cache, 0) / slow


def rebuild_risk(drives: int, tb: float, per_bit: float) -> float:
    """Chance of an unreadable spot while reading every other drive, at the rated limit."""
    return 1 - math.exp(-(drives - 1) * tb * 8e12 * per_bit)


assert math.isclose(bus_gb_s(2, 5600), 89.6) and math.isclose(bus_gb_s(2, 3600), 57.6)
# y = a*x + y on doubles: 2 calculations, 24 bytes; 8 cores * 4 GHz * 16 a cycle = 512
assert round(roofline(512, bus_gb_s(2, 5600), 2, 24), 1) == 7.5
assert round(copy_seconds(400, 100, 6.5, 1.2)) == 265
assert round(rebuild_risk(8, 16, 1e-15), 2) == 0.59
assert rebuild_risk(8, 16, 1e-14) > 0.999
```

### Worked examples

Each was solved by formula and by adding up the pieces. The numbers are made up.

- **More cores for a big array sum?** Eight cores can do 512 billion calculations a second. Two
  channels of DDR5-5600 carry 89.6 GB/s, enough for **7.5 billion** of `y = a*x + y`: 1.5% of peak.
  A second pair of channels helps. More cores don't.
- **Copy 400 GB to a "6.5 GB/s" SSD.** 100 GB fits the cache, and the rest goes at 1.2 GB/s: 15 s
  plus 250 s, so **265 s**, not 62.
- **Eight 16 TB drives in RAID 5, one dead.** The rebuild reads 112 TB. At the rated limit of one
  bad read per 10^15 bits (fact `chw-uber`), that's a **59%** chance of hitting one, and near
  certain at 10^14. Real drives usually do better, but that's all you're promised. At 200 MB/s it
  takes 22 hours at least.
- **A graphics card that's "20 times faster".** The job takes 3 s. Copying in takes 0.32 s, the work
  0.15, copying back 0.04: 0.51 s, so **5.9 times**. Keep the data on the card between steps.

### Choosing one

| | Office or home PC | CAD or engineering workstation | Server | Shop-floor PC |
|---|---|---|---|---|
| Spend on | SSD, 16 to 32 GB | One fast core, a certified graphics card, 64 GB, ECC | ECC, drives with power-loss protection, two power supplies, remote management | Sealed or filtered case, no fan, spare unit |
| Skip | The top processor | Many cores, unless you simulate | Graphics, boost clocks | Touchpads, consumer SSDs |
| Ask first | Will it run Windows 11? | What does the program's maker certify? | How long for a part? | Which ports, and what does the machine's maker allow? |

- **Metal dust conducts.** Keep it out, and don't blow it in with compressed air.

### Dates that matter, at December 2026

- **Windows 11 needs** TPM 2.0, UEFI with Secure Boot, 4 GB RAM, 64 GB disk, a listed processor.
  Version 26H2 Home and Pro ends October 10, 2028 (fact `epr-win11`).
- **Windows 10 Home and Pro** ended in October 2025. Enrolled home PCs get fixes to October 2027,
  and businesses can pay for a year more. **Enterprise LTSC 2021 ends on January 12, 2027,** with
  paid updates listed to January 2030 (fact `sfn-ltsc21`). **IoT Enterprise LTSC 2021,** a different
  license, runs to January 2032.
- **Windows 11 IoT Enterprise LTSC** can go without TPM, but only on a device a maker builds for one
  job. It's no way around the list for an office PC.
- **Over 64 threads,** Windows 11 now spreads a program across all of them. Programs that set their
  own affinity still get part.
- **Secure Boot's 2011 certificates expired in 2026.** Add the new ones and keep the old (fact
  `mwl-shim`). **DDR6** is still a draft (fact `chw-ddr6`). Memory and SSD prices were still rising
  (fact `chw-prices`).

**Second checks:** Bits or bytes? Peak, or after an hour? What shares those lanes? Does the board
support it as well as the chip?

## Mistakes

- **Replacing three parts at once.** Swap one, and test between.
- **A clean memory test taken as proof.** Swap sticks as well.
- **Overclocked memory profiles (XMP, EXPO) on a machine that must be right.** Turn them off first.
- **Trusting SMART's "passed".** Watch reallocated and pending sectors over time.

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| One-drive redundancy | RAID 5 on large drives, with no tested backup | `BLOCKER` | The backup first, then RAID 6 or mirrors |
| Database drives | No power-loss protection | `GAP` | Drives that state it |
| Error reports | ECC fitted, nobody reading the counts | `GAP` | Alert on any |
| Support dates | A system past its end, or within a year | `GAP` | The dates above |
| Purchase reason | A part bought with no bottleneck worked out | `DRIFT` | A hand estimate |

## Why

### Estimate before you buy or tune

- **The advice:** ten minutes with the formulas above.
- **The reason:** the limit is often memory, a cache or a round trip, which no processor fixes.
- **What others do, and why:** they compare benchmark scores, because those are easy to find.
- **What it costs:** measuring your own load once.
- **When to choose differently:** for a cheap, ordinary PC, buy a decent one and move on.

### Pay for the parts that report errors

- **The advice:** ECC, power-loss protection and scrubbing for anything that holds records.
- **The reason:** without them, bad data looks like good data, and gets backed up.
- **What others do, and why:** desktop parts in a server, for the price.
- **What it costs:** more money and fewer boards to choose from.
- **When to choose differently:** when every file can be rebuilt from somewhere else.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `chw-four` | Four sticks run slower | [AMD 9950X](https://www.amd.com/en/products/processors/desktops/ryzen/9000-series/amd-ryzen-9-9950x.html) | "2x2R DDR5-5600 4x1R DDR5-3600" | 2026-12-29 | 2027-12-29 |
| `chw-cache` | A burst figure | [Samsung 990 PRO](https://download.semiconductor.samsung.com/resources/data-sheet/Samsung_NVMe_SSD_990_PRO_Datasheet_Rev.1.0.pdf) | "Intelligent TurboWrite operates only within a specific data transfer size." | 2026-12-29 | 2027-12-29 |
| `chw-tbw` | Warranty by years or writes | [Samsung 990 PRO](https://download.semiconductor.samsung.com/resources/data-sheet/Samsung_NVMe_SSD_990_PRO_Datasheet_Rev.1.0.pdf) | "Warranty provides coverage for the stated time period or the TBW, whichever comes first." | 2026-12-29 | 2027-12-29 |
| `chw-flush` | A fast drive, slow to flush | [Percona](https://www.percona.com/blog/why-consumer-ssd-reviews-are-useless-for-database-performance-use-case/) | "a single thread fsync() latency of 3.5ms or roughly 300 fsync/sec" | 2026-12-29 | 2028-12-29 |
| `chw-smr` | Shingled drives and ZFS | [OpenZFS](https://openzfs.github.io/openzfs-docs/Performance%20and%20Tuning/Hardware.html) | "DM-SMR drives are therefore not recommended for ZFS pools." | 2026-12-29 | 2028-12-29 |
| `chw-uber` | Rated read errors | [Seagate Exos X24](https://www.seagate.com/content/dam/seagate/en/content-fragments/products/datasheets/exos-x24/exos-x24-DS2080-2307US-en_US.pdf) | "Nonrecoverable Read Errors per Bits Read <1 in 10E15" | 2026-12-29 | 2027-12-29 |
| `chw-errors` | Memory errors are common | [Google, 2009](https://research.google.com/pubs/archive/35162.pdf) | "About a third of machines and over 8% of DIMMs in our fleet saw at least one correctable error per year." | 2026-12-29 | 2028-12-29 |
| `chw-ondie` | On-die ECC isn't enough | [ETH Zurich](https://comsec.ethz.ch/research/dram/phoenix/) | "We also proved that on-die ECC does not stop Rowhammer" | 2026-12-29 | 2028-12-29 |
| `chw-cores` | Cores that miscompute | [Google, 2021](https://sigops.org/s/conferences/hotos/2021/papers/hotos21-s01-hochschild.pdf) | "a few mercurial cores per several thousand machines" | 2026-12-29 | 2028-12-29 |
| `chw-vmin` | Voltage aged some chips | [Intel](https://community.intel.com/t5/Processors/Intel-Core-13th-and-14th-Gen-Desktop-Instability-Root-Cause/m-p/1633442) | "particularly vulnerable to reliability aging under elevated voltage and temperature" | 2026-12-29 | 2027-12-29 |
| `chw-ddr6` | DDR6 isn't settled | [PCWorld](https://www.pcworld.com/article/3291013/new-details-on-ddr6-this-is-what-the-next-generation-of-ram-will-look-like.html) | "The standard is still under development, and the specifications are subject to change." | 2026-12-29 | 2027-12-29 |
| `chw-prices` | Memory costs more | [TrendForce](https://www.trendforce.com/presscenter/news/20260930-13258.html) | "Conventional DRAM contract prices are projected to grow 10–15% QoQ in 4Q26" | 2026-12-29 | 2027-12-29 |

## Sources

| Source | Used for | License |
|---|---|---|
| AMD, Samsung, Seagate, Intel | Data sheets and notices | Makers': short quotes |
| [Microsoft Learn](https://learn.microsoft.com/) | Windows needs and dates | CC BY 4.0: quoted |
| Google, ETH Zurich, Percona, OpenZFS | Failures measured | Authors': short quotes |
| PCWorld, TrendForce | DDR6, prices | Publishers': short quotes |

The PCI and JEDEC standards weren't read: their sites refused. 
A claim with no fact beside it is general knowledge, unchecked. Nothing was measured here. No
hardware engineer has reviewed it.
