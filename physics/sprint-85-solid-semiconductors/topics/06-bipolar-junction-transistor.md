# Topic 6 — The Bipolar Junction Transistor

A diode controls current with a barrier. A transistor adds a third terminal that controls that barrier's traffic, giving amplification and switching. The **bipolar junction transistor** (BJT), invented at Bell Laboratories in 1947–48, does this with two p–n junctions sharing a thin middle region. In an n–p–n transistor, a heavily doped n-type **emitter** injects electrons into a thin, lightly doped p-type **base**, across which most of them diffuse to a reverse-biased n-type **collector** that sweeps them away. A small base current sustains the injection; a much larger collector current results. The ratio is the current gain, and it turned electronics from vacuum-tube bulk into something that could shrink toward integrated circuits.

## Structure and modes of operation

The three regions are deliberately asymmetric. The emitter is doped heavily (10^{19}–10^{20} cm^{-3}) so that forward biasing the emitter–base junction injects electrons into the base far more efficiently than it injects holes back into the emitter. The base is thin — from about a micrometre in early devices to tens of nanometres in modern ones — and lightly doped, so injected electrons cross it by diffusion in a time short compared with their recombination lifetime there; only a small fraction recombine, and the base current mainly replaces those losses plus the back-injected holes. The collector is larger, moderately or lightly doped, and its junction with the base is reverse-biased in normal operation, so its depletion field collects arriving electrons and accelerates them into the collector region. The collector can support substantial voltage because its light doping gives a wide depletion region (Topic 4).

Four bias combinations give four modes. **Forward-active**: emitter–base forward, collector–base reverse — the amplifying mode. **Saturation**: both junctions forward — the switch-on mode, with small collector–emitter voltage, typically 0.1–0.3 V. **Cutoff**: both reverse (or emitter–base at zero) — switch-off, with only leakage. **Reverse-active**: emitter and collector roles swapped — poor gain, because the structure is asymmetric, occasionally used in switching circuits. A p–n–p transistor mirrors all polarities, with holes as the injected carriers; because hole mobility is lower, p–n–p devices are generally slower at the same geometry.

## Currents and gain

In forward-active mode the collector current follows the emitter–base junction exponential, like a diode current controlled by V_{BE}:

$$ I_C = I_S exp(V_{BE}/V_T) $$

where I_S here is a transistor saturation current set by base doping, base width, and area — typically 10^{-15}–10^{-12} A for small devices. Base current is a roughly fixed fraction: I_B = I_C/β, where **β** (also written h_{FE}) is the common-emitter current gain, commonly 50–300 for discrete transistors and deliberately lower in power devices. Emitter current I_E = I_C + I_B, and the ratio α = I_C/I_E = β/(β + 1) is close to unity: β = 100 gives α = 0.990. The physics inside α has two factors: emitter injection efficiency (fraction of emitter current that is useful injected carriers) and base transport factor (fraction of injected carriers reaching the collector). Both must be near one; their small deficits add up to 1 − α, and β = α/(1 − α) amplifies small improvements enormously. Raising α from 0.99 to 0.995 doubles β from 100 to 200.

Small-signal behaviour follows by differentiating: the transconductance

$$ g_m = dI_C/dV_{BE} = I_C/V_T $$

At I_C = 1 mA, g_m = 1 mA/25.85 mV ≈ 38.7 mS; at 10 mA, 387 mS. This is the highest transconductance per unit current of any transistor type — a direct gift of the exponential — and it is why BJTs remain excellent for precision analogue circuits. Input resistance at the base is r_π = β/g_m; output resistance is finite because collector voltage slightly modulates effective base width (the Early effect), giving r_o = V_A/I_C with Early voltage V_A typically 50–200 V. A common-emitter stage with collector resistor R_C has voltage gain near −g_m R_C (in parallel with r_o): at I_C = 1 mA and R_C = 5 kΩ, gain ≈ −0.0387 × 5000 ≈ −193, from a single transistor.

Base width also sets speed. Diffusion across the base takes roughly τ_B = W_B²/(2D_n). For W_B = 0.5 μm and D_n = 20 cm²/s (base doping reduces mobility), τ_B = (5 × 10^{-5})²/40 ≈ 6 × 10^{-11} s, corresponding to a transition frequency f_T = 1/(2πτ) of order a few GHz once other delays are included. Modern silicon–germanium heterojunction bipolar transistors (HBTs), where a graded SiGe base adds a drift field aiding carriers across, reach f_T above 300 GHz and serve in high-speed communications. The heterojunction — different semiconductor materials on the two sides — also improves injection efficiency, allowing a more heavily doped base, hence lower base resistance, without sacrificing gain.

## Switching, saturation, and limits

As a switch, the BJT is driven between cutoff and saturation. Saturation stores excess minority charge in base and collector, which must be removed before turn-off; this storage time, tens to hundreds of nanoseconds in saturated logic, historically limited bipolar logic speed and motivated Schottky-clamped designs that prevent deep saturation. Power BJTs switch amperes to hundreds of amperes but need continuous base current (I_C/β, with β possibly only 10–30 at high current), so drive power is significant; this, plus secondary breakdown — a thermal-electrical instability where current crowds into a hot spot — is why MOSFETs and IGBTs displaced BJTs in most power switching. The IGBT is itself a hybrid: a MOSFET gate controlling a bipolar conduction path, combining easy drive with low on-state drop at high voltage.

Thermal behaviour needs care. V_{BE} at fixed I_C falls about 2 mV/K, so a voltage-driven base draws more current as it heats: thermal runaway unless emitter degeneration resistors or thermal feedback stabilize the bias point. Gain β rises with temperature and falls at very low and very high currents (high-injection effects), so designs must tolerate β varying by a factor of two or three across conditions. Good circuit design therefore sets currents with resistors and feedback, never by trusting β or V_{BE} exactly.

> **Misconception:** The base current controls the collector current, full stop, so β is the fundamental parameter. Physically, V_{BE} controls injection exponentially, exactly as in a diode; base current is a by-product — the cost of replacing recombined and back-injected carriers. β is a derived, variable ratio, not a constant of nature, and circuits that depend on its exact value are fragile. The charge-control view is more robust: collector current is set by stored base charge divided by base transit time, I_C = Q_B/τ_B, which explains both amplification and switching storage in one picture.

## Worked examples

**Example 1 — Bias point and gain.** An n–p–n transistor has β = 150 and is biased at I_C = 2 mA. Then I_B = 2 mA/150 ≈ 13.3 μA and I_E ≈ 2.013 mA, α = 150/151 ≈ 0.993. Transconductance g_m = 2 mA/25.85 mV ≈ 77 mS. With R_C = 2 kΩ, small-signal voltage gain ≈ −g_m R_C ≈ −155. Input resistance at the base r_π = β/g_m = 150/0.077 ≈ 1.9 kΩ. A 10 mV peak signal at the base (through a coupling capacitor, small enough to stay linear-ish; in practice a few millivolts) would ideally give about 1.55 V peak at the collector.

**Example 2 — V_{BE} for a given current.** A transistor has I_S = 10^{-15} A. For I_C = 1 mA, V_{BE} = V_T ln(I_C/I_S) = 25.85 mV × ln(10^{12}) ≈ 0.714 V. For I_C = 10 mA, V_{BE} ≈ 0.774 V; for 10 μA, ln(10^{10}) = 23.0, V_{BE} ≈ 0.595 V. Six decades of current span only about 0.36 V of V_{BE}. This logarithmic compression is exploited in log amplifiers and in bandgap voltage references, where the difference of two V_{BE} values at different current densities, ΔV_{BE} = V_T ln(ratio), provides a precise temperature-proportional voltage used to cancel the −2 mV/K drift and make a stable reference near 1.25 V.

**Example 3 — Switching drive.** A transistor with β = 50 (minimum, at the relevant current) must switch a 500 mA load. For firm saturation, designers overdrive the base, using a forced β of about 10: I_B = 500 mA/10 = 50 mA. From a 5 V logic signal through a resistor, with V_{BE(sat)} ≈ 0.8 V, R_B = (5 − 0.8)/0.050 = 84 Ω. Base drive power is about 5 V × 50 mA = 250 mW drawn from the driver — a heavy burden that illustrates why MOSFETs, needing only gate charge, took over switching. If the load is inductive, a flyback diode must clamp the turn-off voltage spike.

## Exercises

1. A transistor has α = 0.995. Find β. If process changes raise α to 0.998, find the new β and comment.
2. At I_C = 5 mA, find g_m and r_π for β = 200. A stage uses R_C = 1 kΩ; estimate voltage gain, ignoring r_o.
3. Two transistors have I_S = 10^{-15} A and 10^{-14} A (different areas). At the same V_{BE} = 0.70 V, find each I_C and their ratio. What V_{BE} difference makes their currents equal?
4. Base width is 0.2 μm and D_n in the base is 15 cm²/s. Estimate base transit time and the corresponding f_T limit from this delay alone.
5. A common-emitter stage must give gain magnitude 100 with R_C = 4 kΩ. What g_m and hence I_C are required? If β = 120, what base current bias is needed?
6. A power BJT switches 20 A with β = 15 at that current. Find base current for active-mode operation and for forced-β = 5 saturation drive. Estimate drive power if base drive voltage is 2 V.

### Solutions

1. β = α/(1 − α) = 0.995/0.005 = 199. At α = 0.998, β = 0.998/0.002 = 499. Tiny improvements in injection efficiency or base transport multiply β, which is why β spreads widely in manufacturing while V_{BE} at fixed current is well controlled.
2. g_m = 5 mA/25.85 mV ≈ 193 mS. r_π = β/g_m = 200/0.193 ≈ 1.04 kΩ. Gain ≈ −g_m R_C = −193. Such gain from one device is routine; linearity and output swing, not gain, usually limit the design.
3. I_C = I_S exp(0.70/0.02585) = I_S × 5.8 × 10^{11}. First: 5.8 × 10^{-4} A; second: 5.8 × 10^{-3} A; ratio 10, the area ratio. Equal currents need V_{BE} lower by V_T ln 10 ≈ 59.5 mV for the larger device. Matched-pair design and current mirrors exploit exactly this area–current scaling.
4. τ_B = W_B²/(2D_n) = (2 × 10^{-5} cm)²/(30) = 4 × 10^{-10}/30 ≈ 1.3 × 10^{-11} s. f_T ≈ 1/(2πτ_B) ≈ 12 GHz from base transit alone; emitter charging and collector depletion transit reduce the achieved f_T below this.
5. g_m = 100/4000 = 25 mS. I_C = g_m V_T = 0.025 × 0.02585 ≈ 0.65 mA. I_B = I_C/β ≈ 5.4 μA.
6. Active: I_B = 20/15 ≈ 1.33 A. Forced-β saturation: I_B = 20/5 = 4 A. Drive power at 2 V is about 8 W — comparable to the conduction loss saved, and a decisive argument for MOS-gated devices at this power level.

## Essay prompts

1. "V_{BE} controls, I_B is the cost." Defend this view of BJT operation from injection and recombination physics, and show how it changes design practice compared with treating β as a constant.
2. BJTs lost digital logic and most power switching to MOSFETs but retain precision analogue and some radio-frequency roles. Explain, from g_m per unit current, stored charge, drive requirements, and matching, why the division of labour fell out this way.
