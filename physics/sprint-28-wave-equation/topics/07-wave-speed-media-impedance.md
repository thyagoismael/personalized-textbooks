# 7. Wave Speed in Strings and Media; the Impedance Idea

Why does sound travel 343 m/s in air, 1480 m/s in water, 5000 m/s in steel, while a guitar string carries waves at a few hundred m/s and a power line at 140 m/s? One pattern answers all: speed is square root of stiffness over inertia. Impedance, the companion quantity, is square root of stiffness times inertia, and it decides reflection (Topic 6) and how much motion a given force produces. This topic builds the table across media so formulas stop being separate facts to memorize.

## The pattern

For a string: v = √(F_T/μ), Z = √(F_Tμ). Note vZ = F_T and Z/v = μ. Given any two of stiffness, inertia, v, Z, get the rest. Stiffness here is tension (force), inertia is mass per length.

For sound in fluid: v = √(B/ρ), where B is **bulk modulus** (pressure needed for fractional volume change, Pa) and ρ density. Z = ρv = √(Bρ), specific acoustic impedance. Air: B ≈ 1.42 × 10⁵ Pa (γP, adiabatic), ρ = 1.20 kg/m³, v = √(1.42×10⁵/1.20) = 344 m/s. Water: B = 2.2 × 10⁹ Pa, ρ = 1000, v = 1483 m/s. Water is 800 times denser but 15,000 times stiffer; stiffness wins, sound is faster. Intuition that dense means slow fails when stiffness changes more.

For longitudinal waves in a slender solid rod: v = √(E/ρ), E **Young's modulus**. Steel E = 200 GPa, ρ = 7800, v = √(2.0×10¹¹/7800) ≈ 5060 m/s. Aluminium E = 69 GPa, ρ = 2700, v ≈ 5050 m/s — nearly same speed, coincidence of ratios. Concrete E ≈ 30 GPa, ρ = 2400, v ≈ 3540 m/s. Wood along grain E ≈ 12 GPa, ρ = 600, v ≈ 4470 m/s; across grain far slower, anisotropy matters.

Shear waves in solid: v_s = √(G/ρ), G shear modulus, roughly 0.55–0.6 of longitudinal speed in rock. Fluids have G = 0: no shear waves in air or water. Earthquakes emit P (compressional, faster) and S (shear, slower) waves; arrival gap gives distance to epicentre. Earth's liquid outer core transmits P but not S — the S-wave shadow proved the core is liquid. Wave speeds are a probe of interiors you cannot drill.

## Temperature and composition effects

Sound in ideal gas: v = √(γRT/M), γ heat-capacity ratio, R gas constant, T kelvin, M molar mass. At 20 °C air gives 343 m/s; rule of thumb v ≈ 331 + 0.6 × (temperature in °C) m/s. Hot day, faster sound, wind instruments go sharp; organ pipes and brass drift with hall temperature, strings drift opposite (thermal expansion lowers tension). Helium: low M, v ≈ 965 m/s, voice resonances shift up — chipmunk effect is formants moving, vocal fold frequency roughly unchanged. Hydrogen faster still. Composition is measurable by sound speed: ultrasonic gas analyzers, ocean temperature from sound travel time over thousands of kilometres (ocean acoustic tomography).

In seawater v depends on temperature, salinity, pressure: about 1450–1550 m/s, with a minimum near 1000 m depth forming the SOFAR channel that traps sound and carries whale calls and submarine signals across oceans. Refraction bends rays toward low-speed region — wavespeed gradients act like lenses. Same physics bends sound upward on a hot afternoon (hot ground, fast air near surface, rays curve up, distant sounds fade) and downward on a cold night (temperature inversion, sounds carry far). Speed varying with position turns straight rays into curves; Topic 8's dispersion is speed varying with frequency, a different axis.

> **Misconception:** "Denser medium, slower wave, always." False as water versus air shows. Speed compares stiffness to density. Lead is dense and soft: longitudinal v about 1960 m/s, slower than aluminium despite... precisely because E/ρ is small. Always compute ratio; never argue from density alone.

## Impedance as effort over flow

General definition: **impedance** Z = effort variable amplitude / flow variable amplitude, for a travelling wave. String: transverse force / transverse velocity, Z = √(F_Tμ), kg/s. Sound: pressure / particle velocity, Z = ρv, Pa·s/m. Electrical cable: voltage / current, Z₀ = √(L′/C′), ohms, where L′, C′ are inductance and capacitance per length; signal speed v = 1/√(L′C′). Same algebra: stiffness-like term (1/C′ or F_T or B) over inertia-like term (L′ or μ or ρ) under root for v; product under root for Z.

High impedance means large effort produces small motion: wall, heavy string, water for sound. Low impedance means easy motion: free end, light string, air. Reflection formula r = (Z₁ − Z₂)/(Z₁ + Z₂) from Topic 6 is then one law with many costumes. Power = (1/2) × effort amplitude × flow amplitude in phase; mismatch reflects power.

Worked example 1. Coaxial cable L′ = 250 nH/m, C′ = 100 pF/m. Z₀ = √(250×10⁻⁹/100×10⁻¹²) = √2500 = 50 Ω. v = 1/√(250×10⁻⁹ × 100×10⁻¹²) = 1/√(2.5×10⁻¹⁷) = 2.0 × 10⁸ m/s = 0.67c. Standard 50 Ω cable, numbers consistent with Topic 3's delay.

Worked example 2. Ultrasound transducer to tissue: tissue Z ≈ 1.6 × 10⁶ Pa·s/m, piezoceramic Z ≈ 30 × 10⁶. Bare interface r = (30 − 1.6)/31.6 = 0.90, power transmitted only 1 − 0.81 = 19%. Matching layer Z = √(30 × 1.6) ≈ 6.9 × 10⁶, quarter-wave thick, fixes most of it. Gel then matches layer to skin, eliminating air (Z = 415, near-total reflection). Two matching steps, one formula.

Worked example 3. Steel rod struck at end: compression wave 5060 m/s crosses 2.0 m rod in 0.40 ms, reflects, returns 0.79 ms. Strain gauges read this; pile-driving analysis uses wave speed and impedance of pile (Z = EA/v for rod force/velocity) to infer soil resistance from reflections. Civil engineering runs on Topic 6 plus this table.

## Table to keep

| Medium / wave | v formula | Typical v | Z formula |
|---|---|---|---|
| String | √(F_T/μ) | 50–450 m/s | √(F_Tμ) |
| Air sound 20 °C | √(γP/ρ) | 343 m/s | ρv ≈ 415 |
| Water sound | √(B/ρ) | 1480 m/s | 1.48 × 10⁶ |
| Steel rod | √(E/ρ) | 5060 m/s | ρv ≈ 3.9 × 10⁷ |
| Coax cable | 1/√(L′C′) | 2.0 × 10⁸ m/s | √(L′/C′) = 50 Ω |
| Light vacuum | c | 3.00 × 10⁸ m/s | 377 Ω (E/H) |

Light's impedance 377 Ω is ratio of electric to magnetic field amplitudes in vacuum, √(μ₀/ε₀). Antennas match to it imperfectly; that mismatch is part of antenna design. The pattern really is universal.

## Choosing numbers in practice

Estimate before calculating: sound in air 340, water 1500, steel 5000, cable signal 2×10⁸, light 3×10⁸ m/s. Wavelength from λ = v/f then tells whether an object is acoustically small or large, whether a room mode fits, whether diffraction matters (next sprint). A 100 Hz tone λ = 3.4 m: room dimensions comparable, standing modes dominate bass response. A 10 kHz tone λ = 3.4 cm: head shadows sound, stereo localization uses that. Same formula, design consequences.

Also attenuation: real media absorb, amplitude decays e^(−αx), α often rising with frequency squared in fluids. Ultrasound imaging trades frequency (resolution, λ small) against penetration (α large). Seismic, sonar, and medical imaging all live on that trade-off curve.

## Exercises

1. String F_T = 120 N, μ = 0.0030 kg/m. v and Z?
2. Sound speed in air at 0 °C and 35 °C using v ≈ 331 + 0.6T_C. Wavelength of 440 Hz at each.
3. Copper E = 117 GPa, ρ = 8960 kg/m³. Rod wave speed.
4. Cable Z₀ = 75 Ω, v = 2.0 × 10⁸ m/s. Find L′ and C′ per metre. Hint: Z₀v = 1/C′? Derive: Z₀ = √(L′/C′), v = 1/√(L′C′), so L′ = Z₀/v, C′ = 1/(Z₀v).
5. Air Z = 415, tissue Z = 1.6 × 10⁶. Power fraction transmitted air to tissue. Why gel?
6. P wave 6000 m/s, S wave 3500 m/s, S arrives 20 s after P. Distance to source?
7. Helium v = 965 m/s, pipe resonance that was 200 Hz in air, same pipe filled helium: new f (mode shape same, f ∝ v).
8. Lead E = 16 GPa, ρ = 11340. v? Compare aluminium from text and explain.

## Solutions

1. v = √(120/0.0030) = 200 m/s. Z = √(120 × 0.0030) = √0.36 = 0.60 kg/s.
2. 0 °C: 331 m/s, λ = 0.752 m. 35 °C: 352 m/s, λ = 0.800 m. About 6% change.
3. v = √(1.17×10¹¹/8960) = √(1.31×10⁷) ≈ 3610 m/s.
4. L′ = 75/(2.0×10⁸) = 3.75 × 10⁻⁷ H/m = 375 nH/m. C′ = 1/(75 × 2.0×10⁸) = 6.67 × 10⁻¹¹ F/m = 66.7 pF/m.
5. T = 4Z₁Z₂/(Z₁+Z₂)² ≈ 4 × 415/1.6×10⁶ ≈ 0.00104, about 0.1%. Gel replaces air with tissue-like Z, removing the mismatch.
6. t_S − t_P = d(1/3500 − 1/6000) = d × 1.19 × 10⁻⁴. d = 20/1.19×10⁻⁴ ≈ 168,000 m = 168 km.
7. f scales with v: 200 × 965/343 ≈ 563 Hz.
8. v = √(1.6×10¹⁰/11340) = √(1.41×10⁶) ≈ 1190 m/s for rod formula with given E (bulk longitudinal higher). Far below aluminium 5050 m/s: lead is soft and dense, ratio E/ρ small. Density alone did not decide; stiffness did.

## Essay prompts

1. State the stiffness-over-inertia pattern and instantiate it in three media, with numbers. Where does the analogy strain?
2. Impedance as effort/flow: explain reflection in those terms to an electrician who knows cable impedance but not acoustics.
3. Wave speed as measurement tool: pick seismology, ultrasound, or ocean tomography and explain what interior property is inferred and how.

## Summary

v = √(stiffness/inertia), Z = √(stiffness × inertia) across strings, fluids, solids, cables, light. Memorize benchmark speeds; compute Z for reflection; density alone never decides speed.

What you can now do: estimate v and Z in common media, convert temperature to sound speed, size wavelengths for design, and explain matching in any domain.

Forward link: Topic 8 removes the assumption that v is frequency-independent — dispersion, phase versus group speed (wave-equation).
