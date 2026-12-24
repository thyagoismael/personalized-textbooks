# Topic 1 — Switching Converters: The Building Block

An inverter turns direct current into alternating current, but its heart is the same switching converter met in charge controllers: semiconductor switches that are either fully on, carrying current with minimal voltage drop, or fully off, blocking voltage with minimal current. Because a switch ideally never sustains voltage and current simultaneously, it dissipates little power, and conversion efficiencies above 95 percent become possible. Linear regulation, by contrast, burns the voltage difference as heat. All modern power electronics — inverters, MPPT stages, motor drives, phone chargers — is variations on switching, energy storage in inductors and capacitors, and control of duty cycle.

## Buck, boost, and the inductor

The buck converter steps voltage down: a switch connects input to an inductor for duty cycle D, and output voltage averages D × V_{in}. The boost converter steps up: a switch periodically shorts an inductor across the input, building current, then releases it through a diode or switch into a higher-voltage output; ideal relation V_{out} = V_{in}/(1 − D). At D = 0.5 output doubles; at D = 0.75 it quadruples, though losses and current stress grow sharply at extreme duty cycles. Buck-boost and isolated variants (flyback, forward, LLC resonant) add transformers for voltage scaling and galvanic isolation, the electrical separation between input and output circuits.

The inductor is the energy shuttle. Current through it cannot change instantly; during switch-on it stores energy in its magnetic field, during switch-off it releases energy to the load. Capacitor smoothing holds output voltage between pulses. Switching frequency, typically 16–100 kHz in inverters, trades component size against switching loss: higher frequency shrinks inductors and capacitors but switches more often, each transition dissipating energy as voltage and current overlap briefly. Wide-bandgap semiconductors — silicon carbide (SiC) and gallium nitride (GaN) — switch faster with lower loss than silicon, pushing frequencies and efficiencies up and heatsinks down.

## Switches: MOSFETs and IGBTs

Metal-oxide-semiconductor field-effect transistors (MOSFETs) dominate below a few hundred volts: fast, with on-resistance in milliohms. A MOSFET with R_{DS(on)} = 10 mΩ carrying 30 A drops 0.3 V and dissipates 9 W conduction loss. Insulated-gate bipolar transistors (IGBTs) handle higher voltages and currents with a roughly fixed saturation voltage near 1.5–2.5 V, suiting 600–1700 V applications such as large inverters and motor drives. Gate drivers deliver the charge needed to switch devices in nanoseconds; dead time, a brief interval with both switches of a leg off, prevents shoot-through, the destructive short circuit when upper and lower switches conduct simultaneously. Body diodes and antiparallel diodes carry inductor current during dead time and freewheeling intervals.

Loss accounting separates conduction loss (I²R or V_{sat} × I, proportional to load), switching loss (proportional to frequency, voltage, and current), magnetic losses in inductors and transformers, and fixed losses in control and gate drive. Efficiency therefore varies with load, peaking typically at 50–80 percent of rated power and falling at light load where fixed losses dominate — the efficiency curve of Topic 6.

## From DC–DC to DC–AC

An inverter bridge switches a DC bus to produce alternating polarity. If the DC bus voltage is modulated slowly — duty cycle following a sine wave — the filtered output is sinusoidal AC. Two-stage inverters first boost battery or array voltage to a high DC bus (about 400 V for 230 V AC output, since sine peak is √2 × RMS), then invert. Single-stage designs invert directly with a transformer providing voltage scaling and isolation. Grid-tie inverters combine an MPPT DC–DC stage with the bridge; off-grid inverters draw from battery through a boost or transformer stage. The topology choices are Topic 5; the switching fundamentals are common.

Thermal design follows loss: a 5 kW inverter at 96 percent efficiency dissipates about 200 W, requiring heatsinks, fans, or liquid cooling and derating in hot enclosures. Semiconductor junction temperature limits, capacitor ripple-current ratings, and inductor saturation set reliability. Electrolytic capacitors are often the life-limiting component, ageing faster when hot; film capacitors last longer at higher cost and size.

Control closes the loop around the switch. A feedback controller measures output voltage or current, compares with a reference, and adjusts duty cycle thousands of times per second. Feedforward from input voltage anticipates disturbances before output moves. Current-mode control limits inductor current cycle by cycle, giving inherent short-circuit protection and easier paralleling. The control design — loop bandwidth, stability margins against filter resonance, response to load steps — separates a laboratory converter from a product that survives motors, faults, and grid disturbances without oscillation or shutdown.

Magnetics deserve equal billing with semiconductors. Inductor core material, saturation current, winding resistance, and thermal class decide ripple, loss, and size; transformer design decides isolation voltage, leakage inductance, and efficiency in isolated stages. A converter that is electrically correct with ideal components can fail from a saturating inductor at peak current on a hot day. Datasheets therefore specify saturation and temperature-rise currents separately, and design checks both.

Resonant converters soften switching transitions by timing them at zero voltage or zero current, cutting loss and interference at the cost of control complexity; they appear in high-efficiency isolated stages and chargers.

> **Misconception:** Switching converters chop power and throw away the off-period energy, so they must be wasteful. The inductor stores and returns energy each cycle; ideally nothing is discarded, only redirected. Real losses are conduction, switching transitions, and magnetics — a few percent, not the duty-cycle fraction. The same misconception applied to PWM charge controllers confuses curtailment of a source with loss in a converter.

## Worked examples

**Example 1 — Boost stage.** A 48 V battery feeds a boost converter producing a 400 V DC bus. Ideal duty cycle: D = 1 − V_{in}/V_{out} = 1 − 48/400 = 0.88. Such extreme duty cycle is impractical in a simple boost, which is why battery inverters use transformer-based stages or higher battery voltages. At 200 V battery, D = 0.5, comfortable.

**Example 2 — Conduction loss.** A MOSFET leg carries 40 A RMS with R_{DS(on)} = 8 mΩ hot. Conduction loss ≈ 40² × 0.008 = 12.8 W per device. Four devices in a bridge dissipate about 51 W conduction loss alone, before switching and magnetics.

**Example 3 — Efficiency and heat.** A 3 kW inverter at 95 percent efficiency: input = 3000/0.95 ≈ 3158 W, loss ≈ 158 W. At 300 W output with efficiency 88 percent, loss ≈ 41 W. Light-load efficiency matters for systems idling overnight on battery.

## Exercises

1. Boost converter: input 24 V, duty cycle 0.75. Find ideal output voltage. What duty cycle gives 400 V from 24 V, and why is it impractical?
2. Buck converter: input 350 V, output 48 V. Find duty cycle and output current for 20 A input, ideal.
3. MOSFET R_{DS(on)} = 15 mΩ carries 25 A. Find voltage drop and conduction loss. Two such devices conduct in series in a bridge path: total?
4. Switching loss is 0.4 mJ per transition, two transitions per cycle, frequency 50 kHz, per device. Find switching loss per device and for four devices.
5. An inverter delivers 5 kW at 96.5 percent efficiency. Find input power and heat. At 500 W and 90 percent efficiency, repeat.
6. DC bus must exceed sine peak for 220 V RMS output with 10 percent modulation margin. Find minimum bus voltage.

## Solutions

1. V_{out} = 24/0.25 = 96 V. For 400 V, D = 1 − 24/400 = 0.94; switch and inductor currents become extreme, losses and control difficulty explode.
2. D = 48/350 ≈ 0.137. Ideal output current = 20/0.137 ≈ 146 A (power conserved: 7000 W both sides).
3. Drop = 25 × 0.015 = 0.375 V; loss = 25² × 0.015 ≈ 9.4 W. Two in series: about 18.8 W and 0.75 V total drop.
4. Per device: 0.4 mJ × 2 × 50 000 = 40 W. Four devices: 160 W — showing why switching loss dominates at high frequency and wide-bandgap devices matter.
5. Input = 5000/0.965 ≈ 5181 W; heat ≈ 181 W. At 500 W: input ≈ 556 W; heat ≈ 56 W.
6. Peak = 220 × √2 ≈ 311 V; with margin, bus ≥ 311 × 1.10 ≈ 342 V. Practical buses near 360–400 V.

## Essay prompts

1. Explain switching conversion from first principles: why switches dissipate little, what inductors and capacitors do, and how buck and boost relations follow from duty cycle. Where do real losses arise?
2. Compare MOSFETs, IGBTs, SiC, and GaN devices for inverter design across voltage, frequency, loss, and cost. How do device choices shape topology and heatsinking?
