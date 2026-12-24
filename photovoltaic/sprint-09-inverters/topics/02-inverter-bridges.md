# Topic 2 — Inverter Bridges: Half, Full, and Three-Phase

The bridge is the circuit that alternates polarity. Switches connect the load alternately to the positive and negative rails of a DC bus, synthesising AC from DC. Half-bridge, full-bridge (H-bridge), and three-phase bridge configurations cover nearly all inverters, from a 300 W camping unit to megawatt grid plants. Understanding the bridge explains output voltage limits, modulation strategies, and fault behaviour.

## Half-bridge and full-bridge

A half-bridge has two switches in series across the DC bus; the load connects between their midpoint and the bus midpoint (split capacitors or a centre tap). Output swings between +V_{bus}/2 and −V_{bus}/2. A full bridge has two legs, four switches; the load connects between the two midpoints, and output swings between +V_{bus} and −V_{bus}, doubling voltage from the same bus. For 220 V RMS output (311 V peak), a full bridge needs a bus above about 311 V plus margin; a half-bridge needs above about 622 V. Half-bridges suit high-voltage buses and lower power; full bridges dominate single-phase inverters.

Each leg must never have both switches on together (shoot-through). Gate drivers enforce dead time, typically hundreds of nanoseconds to microseconds, during which inductor current freewheels through antiparallel diodes. Dead time distorts output slightly, an effect control compensates. Switch voltage rating must exceed bus voltage plus transient overshoot from stray inductance; layout minimises loop inductance, and snubbers or clamping absorb spikes. Current rating must cover load current plus filter ripple, with thermal margin.

## Modulation: square, modified sine, sine PWM

The crudest bridge control alternates polarity at mains frequency, producing a square wave: rich in harmonics, harsh on motors and transformers, acceptable only for resistive loads and the cheapest inverters. Modified sine (quasi-square) inserts zero-voltage dwell periods, reducing harmonics somewhat; many small off-grid inverters still use it, and some loads — motors, audio equipment, certain chargers — run hot or noisy on it. Sine-wave pulse-width modulation (SPWM) switches at kilohertz frequencies with duty cycle following a sine reference, producing, after filtering, a clean sinusoid with total harmonic distortion below a few percent. Topic 3 develops SPWM; the bridge hardware is identical, only gate timing differs, which is why pure-sine inverters cost more in control and filtering rather than in switches alone.

Bipolar and unipolar switching differ in how legs commutate: unipolar SPWM switches one leg at high frequency while the other follows mains polarity, halving effective ripple and reducing filter size and switching loss. Multilevel inverters (neutral-point-clamped, cascaded H-bridge) synthesise output in several voltage steps, approaching sine shape before filtering, reducing harmonic distortion and switch stress in high-power grid applications. Three-level topologies are now common in residential hybrid inverters.

## Three-phase bridges

Three legs, six switches, produce three outputs 120° apart. Each phase connects to a common load neutral (wye) or phases interconnect (delta). Line-to-line voltage exceeds phase voltage by √3. A 400 V line-to-line three-phase system has 230 V phase-to-neutral, the common Brazilian and European pattern alongside 220/127 V systems. Three-phase bridges serve larger grid-tie inverters, motor drives, and industrial supplies; power flow is smoother, DC-bus ripple smaller, and conductors carry less current per kilowatt than single-phase. Control typically uses space-vector modulation, an efficient generalisation of SPWM.

## Protection and failure

Bridge faults are violent: shoot-through or a shorted output discharges bus capacitors through switches in microseconds. Desaturation detection, fast current sensing, and gate shutdown within microseconds protect devices; fuses protect wiring, not semiconductors, which fail faster than fuses melt. DC-bus capacitors store serious energy — 2 mF at 400 V stores 160 J — demanding discharge resistors and safe service procedures. Inverter enclosures are not user-serviceable; internal work belongs with qualified professionals, and NR-10 governs electrical work in Brazil.

Parallel operation adds bridge-level coordination. Two voltage-source inverters in parallel must synchronise phase, frequency, and voltage, and share load current without circulating currents between them. Droop control — frequency falling slightly with active power, voltage with reactive power — lets units share without fast communication, mimicking rotating generators. Master–slave and communication-based sharing achieve tighter balance at the cost of dependence on the link. Off-grid systems scaling beyond one inverter, and microgrids generally, live or die by this coordination.

Bridge topology also decides common-mode behaviour: voltage jumps applied to parasitic capacitances of modules, cables, and loads drive leakage currents and interference. Transformerless grid inverters must manage array parasitic capacitance to earth, with residual-current monitoring for safety. Topology selection is therefore simultaneously about efficiency, voltage utilisation, isolation, leakage, and protection, never only about switch count.

Switch selection follows bus voltage with margin for transients: 650 V devices for 400 V buses, 1200 V devices for 800 V buses, each generation of silicon carbide pushing loss down at a given rating. Paralleling devices shares current only with careful layout and gate timing, since small resistance or timing differences concentrate current and heat in one device. Thermal interfaces — mounting torque, interface material, heatsink flatness — decide whether rated current is achievable in the enclosure or only on the datasheet test bench.

Gate-driver isolation ratings must withstand bus voltage plus transients for the product's life, a frequent hidden limit in bridge reliability.

> **Misconception:** A modified-sine inverter is nearly as good as pure sine because RMS voltage matches. Motors, transformers, and many power supplies respond to waveform shape and peak voltage, not only RMS: modified sine can overheat motors, buzz audio equipment, and confuse chargers, while resistive heaters barely care. Waveform quality is a load-compatibility specification, not a luxury label.

## Worked examples

**Example 1 — Bus voltage requirement.** Full bridge, 127 V RMS output: peak = 127 × √2 ≈ 180 V; bus must exceed about 200 V with margin. The same output from a half-bridge needs bus above about 400 V. A 48 V battery inverter therefore boosts or transforms up by roughly 4–8 times before the bridge.

**Example 2 — Square-wave harmonics.** A square wave of amplitude A has fundamental component 4A/π ≈ 1.27A and odd harmonics falling as 1/n: third harmonic 33 percent of fundamental, fifth 20 percent. Total harmonic distortion is about 48 percent. A motor fed such a waveform dissipates harmonic currents as heat without useful torque.

**Example 3 — Three-phase currents.** A 10 kW three-phase inverter at 400 V line-to-line, power factor 1: line current = 10 000/(√3 × 400) ≈ 14.4 A per phase. Single-phase 230 V delivery of 10 kW needs 43.5 A in one pair of conductors. Three-phase distribution saves copper and balances the grid connection.

## Exercises

1. Full bridge bus 360 V. Maximum ideal sine output RMS voltage? Repeat for half-bridge on the same bus.
2. A 220 V RMS pure-sine inverter has DC bus 380 V. Find modulation margin: peak output divided by bus voltage.
3. Square wave amplitude 180 V. Find fundamental RMS voltage and third-harmonic RMS voltage.
4. Three-phase inverter delivers 15 kW at 380 V line-to-line, power factor 0.95. Find line current.
5. Bus capacitance 3 mF at 400 V. Find stored energy. Why does this matter for service safety?
6. Dead time is 1 μs, switching frequency 20 kHz. What fraction of each period is dead time (two transitions)? Qualitatively, what distortion results?

## Solutions

1. Full bridge peak ≈ 360 V, RMS ≈ 255 V ideal. Half-bridge peak 180 V, RMS ≈ 127 V.
2. Peak = 311 V; ratio 311/380 ≈ 0.82, leaving 18 percent margin for control and transients.
3. Fundamental amplitude = 4 × 180/π ≈ 229 V, RMS ≈ 162 V. Third harmonic amplitude = 229/3 ≈ 76 V, RMS ≈ 54 V.
4. I = 15 000/(√3 × 380 × 0.95) ≈ 24.0 A.
5. E = ½CV² = 0.5 × 0.003 × 160 000 = 240 J, enough for severe shock and arc burns; discharge time and procedures matter.
6. Period 50 μs; dead time total 2 μs, 4 percent. Output voltage error near current zero-crossings, adding low-order harmonics unless compensated.

## Essay prompts

1. Compare half-bridge, full-bridge, multilevel, and three-phase bridges: voltage utilisation, switch count and stress, filtering, and applications. Include bus-voltage arithmetic for 127 V and 220 V outputs.
2. Square, modified-sine, and sine-PWM outputs from identical bridge hardware: explain harmonic content, load compatibility, and why pure sine costs more.
