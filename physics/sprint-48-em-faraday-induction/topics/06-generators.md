# 6. Generators: Rotation Into Alternating Current

Brazil's electricity comes overwhelmingly from rotating machines: hydroelectric turbines at Itaipu and Belo Monte, thermal plants, wind turbines. Every one is Faraday's law with a shaft. Rotate a coil in a magnetic field and flux varies sinusoidally; EMF follows as the derivative. This topic derives the AC generator, quantifies power and torque, and explains why the grid is alternating current at 60 Hz in Brazil — a frequency chosen by history and engineering compromise, not by physics.

## 6.1 Rotating coil EMF

Coil of N turns, area A, rotating at constant angular speed ω in uniform **B**. Angle between normal and **B**: θ = ωt. Flux per turn Φ = BA cos(ωt). EMF:

$$ ε(t) = N B A ω sin(ωt) = ε₀ sin(ωt) $$

with amplitude ε₀ = NBAω. Four knobs raise output: turns, field, area, speed. Real machines trade them against size, heating, insulation, and mechanical stress. Note EMF peaks when flux is zero (coil edge-on, flux changing fastest) and vanishes when flux peaks — topic 1, exercise 8, now with money attached.

Frequency f = ω/(2π). A two-pole machine at 3600 rpm gives ω = 377 rad/s, f = 60 Hz. Hydro turbines turn slowly, so their generators use many pole pairs: f = (pole pairs) × (revolutions per second). Itaipu units run near 90 rpm with 40 pole pairs: 40 × 1.5 = 60 Hz. The formula ε₀ = NBAω generalises with electrical angular frequency; the physics is unchanged.

**Worked check.** N = 200, B = 0.50 T, A = 0.020 m², ω = 377 rad/s. ε₀ = 200 × 0.50 × 0.020 × 377 = 754 V peak, 533 V rms. Plausible small industrial machine. Halve speed and both amplitude and frequency halve — a generator is not a battery; output depends on shaft speed, which is why grid frequency sags when load exceeds generation: rotating machines literally slow down, and frequency is the grid's speedometer and balance indicator.

## 6.2 RMS values and power

For sinusoid ε = ε₀ sin(ωt) driving resistive load R, current I = I₀ sin(ωt), I₀ = ε₀/R. Instantaneous power εI = ε₀I₀ sin²(ωt); average over cycle: P_avg = (1/2)ε₀I₀ = ε_rms I_rms, where rms (root mean square) values are ε_rms = ε₀/√2, I_rms = I₀/√2. RMS is the DC-equivalent heating value: 127 V rms household supply in much of Brazil peaks at 180 V; 220 V rms peaks at 311 V. Insulation and electronics must withstand peak; heating and billing follow rms. Confusing them destroys equipment and calculations alike.

With inductive or capacitive loads, current shifts phase relative to voltage; average power P = ε_rms I_rms cos φ, where φ is phase angle and cos φ the **power factor**. Motors draw lagging current, power factor below 1, so lines carry more current than the delivered power alone requires, wasting I²R heating. Utilities penalise poor power factor; capacitor banks correct it. Full AC circuit analysis is a later sprint; register the concept and the cost.

## 6.3 Torque, back-EMF, and motors as generators

Delivering electrical power P requires mechanical power P (ideal) = τω, so shaft torque τ = P/ω. Connect load, torque demand rises — Lenz again. A motor is the same machine reversed: supply current in field produces torque; as it spins up, generated EMF (back-EMF) opposes supply, limiting current. At standstill back-EMF is zero, current is limited only by winding resistance — hence starting current surges, dimming lights when a big motor or air conditioner starts. A stalled motor draws locked-rotor current and burns unless protected. Generator and motor are one device with power flowing either way; regenerative braking in electric vehicles and elevators runs the machine as generator, returning energy to battery or grid.

**Worked check.** Generator delivers 10 kW electrical at ω = 377 rad/s, efficiency 90%. Mechanical input 11.1 kW, torque = 11100/377 = 29 N·m. If load doubles, torque demand doubles at same speed; prime mover must supply it or speed and frequency fall.

## 6.4 DC generators and rectification

Slip rings give AC. A split-ring commutator flips connections each half-turn, rectifying output to pulsating DC; many coils at angles smooth it. Modern practice: generate AC, rectify with diodes or power electronics where DC is needed — vehicle alternators, wind turbines with converters, HVDC links such as Itaipu's transmission to São Paulo, where AC is converted to DC for long-distance efficiency and back. The rotating machine still obeys ε₀ = NBAω; electronics handle the rest.

Three-phase generation: three coils at 120 degrees give three sinusoids summing to constant total power delivery, smoother torque, and efficient transmission with three wires. The grid is three-phase; household supply is one phase tapped from it. Constant power is why three-phase motors start smoothly and single-phase motors need starting capacitors.

> **Misconception:** "Generator voltage is fixed by the machine, like a battery label." Output amplitude is proportional to speed and field excitation. Grid machines regulate field current to hold voltage and governor turbines to hold frequency. A small unregulated generator's voltage and frequency wander with load and engine speed — measurable with any multimeter.

## 6.5 Limits: saturation, heating, stress

Iron cores saturate near 1.5–2 T; beyond that B barely grows with excitation, capping NBA. Copper heating I²R caps current. Centrifugal stress caps ω and rotor size. Insulation caps voltage. Machine design is optimisation inside these four walls. Superconducting generators relax field and heating limits at cryogenic cost, still niche. The physics formula is simple; engineering is the constraints.

## 6.6 Small generators and practical checks

A portable generator rated 5 kVA at 220 V can supply about 23 A rms resistive, less with motor loads whose starting surge and power factor demand headroom. Voltage regulation matters: cheap units sag under load and overshoot when load drops, stressing electronics. Frequency follows engine speed through the governor; a unit running at 58 Hz instead of 60 Hz is telling you it is overloaded or misadjusted. These are not separate facts from the theory. They are ε₀ = NBAω, τ = P/ω, and I²R heating, observed at a building site. Before connecting sensitive loads, measure voltage and frequency unloaded and loaded; the two readings diagnose most small-generator problems.

## Exercises

### Calculation

1. N = 500, B = 0.40 T, A = 0.010 m², f = 60 Hz. ε₀ and ε_rms?
2. A generator must deliver 220 V rms at 60 Hz with N = 100, A = 0.050 m². Required B?
3. ε₀ = 311 V drives R = 48 Ω resistive. I₀, I_rms, P_avg?
4. Hydro unit: 100 rpm, needs 60 Hz. Pole pairs required?
5. Generator delivers 50 kW at 1800 rpm. Shaft torque ideal? Efficiency 92%: mechanical power and torque?
6. Motor on 220 V rms, winding resistance 2.0 Ω, running back-EMF 200 V rms (in phase, simplified). Running current? Starting current at standstill? Ratio?
7. Small generator ε₀ = 170 V at 3600 rpm. At 3000 rpm, ε₀ and f (two-pole)?
8. Load draws I_rms = 20 A at 220 V rms, power factor 0.80. Real power? Apparent power? Current if power factor corrected to 1.0 at same real power?

### Solutions

1. ω = 2π × 60 = 377 rad/s. ε₀ = 500 × 0.40 × 0.010 × 377 = 754 V. ε_rms = 754/√2 = 533 V.
2. ε₀ = 220√2 = 311 V. B = ε₀/(NAω) = 311/(100 × 0.050 × 377) = 0.165 T. Modest field; turns and area do the work.
3. I₀ = 311/48 = 6.48 A. I_rms = 4.58 A. P = ε_rms I_rms = 220 × 4.58 = 1008 W. Check ε_rms²/R = 48400/48 = 1008 W.
4. Revolutions per second = 100/60 = 1.667. Pole pairs = f/(rev/s) = 60/1.667 = 36 pole pairs (72 poles).
5. ω = 1800 × 2π/60 = 188 rad/s. Ideal torque = 50000/188 = 266 N·m. At 92% efficiency mechanical input = 54.3 kW, torque = 289 N·m.
6. Running: net voltage 20 V, I = 10 A. Starting: I = 220/2.0 = 110 A. Ratio 11. Real motors include inductance limiting somewhat; surge is still several times running current.
7. ε₀ scales with speed: 170 × 3000/3600 = 142 V. f = 60 × 3000/3600 = 50 Hz.
8. Real P = VI cos φ = 220 × 20 × 0.80 = 3520 W. Apparent = 4400 VA. Corrected current = 3520/220 = 16 A. Line heating falls by factor (16/20)² = 0.64.

### Essay prompts

1. Why is grid frequency a measure of generation-load balance? Trace what happens, mechanically and electrically, when a large load switches on.
2. A motor and generator are the same machine. Explain back-EMF, starting surge, regenerative braking, and why a stalled motor burns, in one coherent account.
3. Brazil uses 60 Hz; much of the world 50 Hz. What engineering quantities scale with frequency in generators, transformers, and motors, and why is changing a national frequency nearly impossible once built?

## Summary

Rotating coil: ε = NBAω sin(ωt). Amplitude scales with turns, field, area, speed. RMS = peak/√2 governs heating and power; peak governs insulation. Power factor cos φ separates real from apparent power. Torque demand τ = P/ω is Lenz's law at the shaft; back-EMF unifies motors and generators.

**What you can now do:** size a generator's EMF, convert peak/rms, compute power and torque, explain frequency regulation and starting surge.

**Forward:** topic 7 transforms AC voltage levels; AC circuits and resonance come in later sprints.
