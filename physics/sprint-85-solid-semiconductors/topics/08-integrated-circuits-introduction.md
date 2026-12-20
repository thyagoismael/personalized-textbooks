# Topic 8 — Integrated Circuits: An Introduction

The **integrated circuit** (IC) puts many devices — now billions — on one piece of semiconductor, connected by patterned metal, manufactured all at once photographically and chemically. Invented by Kilby and Noyce in 1958–59, it made complexity cheap because it is printed, not assembled: a room of discrete transistors became a fingernail-sized chip.

## How a chip is fabricated

Fabrication starts with a 300 mm single-crystal silicon wafer. The circuit is built in layers by repeating a cycle hundreds of times: deposit a film, coat with **photoresist**, expose a pattern by **photolithography**, develop, etch or implant where the pattern allows, strip. Implantation introduces doping (Topic 2); overlapping gate, source, and drain patterns form transistors; ten or more metal layers connect everything. Leading plants print smallest features with extreme-ultraviolet light, wavelength 13.5 nm, reflective optics in vacuum. A full flow exceeds a thousand steps over weeks to months, then wafers are tested, diced, and packaged.

Two numbers govern economics. **Yield** is the fraction of dies that work. If defects occur randomly with density D_0 per unit area, a die of area A has yield roughly

$$ Y = exp(−A D_0) $$
 With D_0 = 0.1 defects/cm², a 1 cm² die yields exp(−0.1) ≈ 90 percent, while a 4 cm² die yields exp(−0.4) ≈ 67 percent — and costs four times the silicon, so cost per good die rises much faster than area. This is why very large chips are expensive and why the industry increasingly splits systems into smaller **chiplets** joined in one package. The second number is throughput: a fabrication plant costing tens of billions of dollars must run near capacity, processing tens of thousands of wafers per month, for its output to be affordable.

Design is equally industrial: hardware description languages, synthesis to gates, software placement and routing, simulation and formal verification. Standard-cell libraries, memory compilers, and licensed processor cores supply pre-designed blocks; device physics enters through models for timing and power.

## What is on a chip: logic, memory, analogue

Digital logic is CMOS gates (Topic 7) organized into datapaths, control, and increasingly specialized accelerators. Memory comes in several physics-distinct forms. **SRAM** stores a bit in six transistors as a latch: fast, large, used for caches. **DRAM** stores charge on a tiny capacitor, of order 10–20 fF, accessed by one transistor; the charge leaks, so it must be refreshed thousands of times per second, but density is high and cost per bit low. **Flash memory** stores charge on an electrically isolated floating gate or in a charge-trapping layer, shifting a transistor's threshold persistently; it retains data without power and, stacked in three dimensions with over 200 layers, provides the bulk storage of phones and solid-state drives. Each memory type is a different exploitation of charge storage, trading speed, density, endurance, and volatility.

Analogue circuits — amplifiers, converters, radio front ends — share chips with logic but prize matching, noise, and linearity over switching speed. Sensors are integrated too: image sensors are photodiode arrays; MEMS accelerometers and gyroscopes are etched silicon structures.

## Limits: power, interconnect, and the end of easy scaling

Three limits dominate modern design. First, **power density**: billions of transistors cannot all switch at full speed without exceeding what cooling can remove, of order 100 W/cm² for air-cooled packages. Much of a large chip must therefore be idle or clocked slowly at any moment — "dark silicon" — which pushes design toward specialization: accelerators that do one task at far lower energy per operation than a general processor. Energy per operation is the true currency; a 64-bit floating-point multiply costs of order a few picojoules in modern logic, while moving the operands from off-chip memory costs hundreds of picojoules. Hence the premium on keeping data close, in on-chip caches and near-memory computing.

Second, **interconnect**: narrow wires have high resistance and neighbour capacitance dominating delay and energy; crossing a large chip takes nanoseconds, many clock cycles. Architecture is shaped by communication cost. Silicon-photonics optical links are entering data centres where copper losses grow prohibitive.

Third, **scaling limits**: gate dielectrics a few atomic layers thick, channels a few nanometres long, variability between nominally identical transistors, and the subthreshold 60 mV/decade wall (Topic 7). Responses include FinFET and gate-all-around geometries for better electrostatic control, new channel materials, three-dimensional stacking of dies with through-silicon vias, and heterogeneous integration of chiplets made in different processes. Moore's law — transistor count per chip doubling roughly every two years, observed since 1965 — has slowed as a cadence and risen in cost, but integration in the broader sense, more function per package at lower energy per operation, continues.

## Beyond silicon

Silicon dominates through its oxide, abundance, and manufacturing knowledge, not universal superiority; its indirect gap makes it a poor emitter. **Gallium arsenide** offers mobility about 8500 versus 1350 cm²/(V·s) and a direct gap, serving high-frequency amplifiers, lasers, and LEDs. **Silicon carbide** and **gallium nitride**, critical fields roughly ten times silicon's, lead power conversion; GaN also underpins blue/white LEDs. **Indium phosphide** serves long-wavelength optoelectronics; organics and perovskites offer cheap large-area devices with lower stability.

> **Misconception:** A chip is just very small discrete electronics, and its limits are only about making transistors smaller. In fact the economics invert: printing complexity is nearly free, while wires, power delivery, cooling, testing, and design verification dominate cost and performance. Many modern chips are limited by memory bandwidth and energy per bit moved, not by transistor speed. A related error is that Moore's law is a law of physics; it is an economic and engineering trend, sustained by enormous investment, and it bends when physics or cost stops cooperating.

## Worked examples

**Example 1 — Yield and die cost.** A process has defect density D_0 = 0.2/cm². Die A has area 0.5 cm²: Y = exp(−0.1) ≈ 0.90. Die B has area 2 cm²: Y = exp(−0.4) ≈ 0.67. A 300 mm wafer has area π(15 cm)² ≈ 707 cm²; ignoring edge losses, it holds about 1400 A-dies or 350 B-dies, of which good ones number about 1260 and 235 respectively. If a processed wafer costs the same either way, cost per good die scales as 1/(good dies): B costs about 1260/235 ≈ 5.4 times A per good die, although its area is only 4 times larger. Defects tax large dies twice: fewer per wafer, and a smaller fraction working.

**Example 2 — Energy: compute versus move.** Suppose a floating-point operation costs 2 pJ and fetching its two operands from off-chip DRAM costs 200 pJ. A processor doing 10^{11} operations per second spends 0.2 W computing but, if every operation needed fresh off-chip data, 20 W fetching. Real designs therefore reuse data in caches and registers many times; a reuse factor of 100 brings fetch energy to 0.2 W, comparable to compute. This arithmetic, more than transistor speed, shapes modern architecture, especially for data-heavy workloads such as machine learning.

**Example 3 — DRAM refresh and charge.** A DRAM cell capacitor is 15 fF charged to 1 V, storing Q = CV = 15 fC, about 15 × 10^{-15}/1.602 × 10^{-19} ≈ 94,000 electrons. Leakage of, say, 10 fA (10^{-14} A) drains half the charge in t = Q/(2I) = 7.5 × 10^{-15}/10^{-14} = 0.75 s; in practice cells are refreshed every few tens of milliseconds to cover the leakiest cells and temperature extremes. That a bit is fewer than 10^{5} electrons, and sensing it reliably amid noise is routine, measures how far device engineering has come. SRAM's six-transistor cell avoids refresh but occupies many times the area, hence the cache/main-memory hierarchy.

## Exercises

1. Defect density is 0.05/cm². Compute yield for dies of 0.25, 1, and 4 cm². Which die size would you choose for a cost-sensitive product, and what else besides yield matters?
2. A chip dissipates 95 W from a die of 4 cm². Find power density. If cooling limits density to 100 W/cm², how much headroom remains? What design responses exist when the limit binds?
3. An SRAM cell occupies about 0.02 μm² in a modern process. Estimate area for 64 MB of cache (64 × 10^{6} bytes, 8 bits each), ignoring overhead. Compare with a die area of 200 mm².
4. A wire has resistance 100 Ω and capacitance 200 fF. Estimate its RC delay. At 3 GHz (period 333 ps), how does this compare, and what is done about long wires?
5. GaAs electron mobility is about 8500 cm²/(V·s), silicon 1350. For a field of 1000 V/cm, compare drift velocities, noting silicon's saturation velocity near 10^{7} cm/s. Why does GaAs still win in some radio-frequency amplifiers?
6. A flash cell threshold shifts by 3 V when charge is stored on a floating gate with capacitance 1 fF to the control gate. Estimate stored charge and electron count.

### Solutions

1. Y = exp(−AD_0): 0.25 cm² → exp(−0.0125) ≈ 0.988; 1 cm² → exp(−0.05) ≈ 0.951; 4 cm² → exp(−0.2) ≈ 0.819. Small dies yield best and cost least per function if the function fits; but packaging, testing, and the need for a minimum feature set may favour larger dies, and splitting into chiplets adds package complexity. Yield is one term in total cost.
2. Density = 95/4 ≈ 24 W/cm², well under 100 W/cm² on average — but hot spots, where activity concentrates, can be several times the average. When limits bind: lower voltage and frequency, power-gate idle blocks, spread activity, add accelerators that finish sooner and sleep, improve cooling. Average density misleads; peak density and total package power both matter.
3. Bits = 64 × 10^{6} × 8 = 5.12 × 10^{8}. Area = 5.12 × 10^{8} × 0.02 μm² = 1.02 × 10^{7} μm² = 10.2 mm². That is about 5 percent of a 200 mm² die before overhead (decoders, sense amplifiers, error correction) — cache is affordable on-chip, which is why hierarchies exist. Main memory at gigabytes cannot fit this way and uses DRAM.
4. RC = 100 × 200 × 10^{-15} = 2 × 10^{-11} s = 20 ps, small against a 333 ps period for this short wire. Long wires scale badly: resistance and capacitance both grow with length, so delay grows as length squared; a wire ten times longer has roughly 100 times the delay, 2 ns, many cycles. Repeaters (buffers inserted along the wire) break it into segments, trading power and area for delay; architecture also avoids long global wires where possible.
5. GaAs: v = μE = 8500 × 1000 = 8.5 × 10^{6} cm/s. Silicon: 1350 × 1000 = 1.35 × 10^{6} cm/s, below its saturation velocity. GaAs carriers move about six times faster at this field, giving higher frequency response and gain; combined with semi-insulating substrates (low parasitic capacitance) this suits low-noise, high-frequency amplifiers, despite cost. At very high fields both saturate and the advantage narrows.
6. Q = CΔV = 10^{-15} × 3 = 3 × 10^{-15} C, about 3 × 10^{-15}/1.602 × 10^{-19} ≈ 19,000 electrons. Losing a few hundred electrons measurably shifts threshold, which is why flash retention over years, at temperature, is a demanding materials problem.

## Essay prompts

1. Integrated circuits inverted the economics of complexity. Explain using yield, lithography, and design automation, and discuss why chiplets and three-dimensional stacking are responses to the same economics at the scaling frontier.
2. Energy per operation and energy per bit moved now shape architecture more than transistor count. Develop this claim with the memory hierarchy, dark silicon, and accelerators as evidence, and assess what could change the balance.
