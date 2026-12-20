# 6. Reflection and Transmission at Boundaries

Shout at a cliff and hear echo. Send a pulse down a rope tied to a heavier rope: part bounces back, part continues, neither full strength. Every boundary between media splits a wave into reflected and transmitted parts. The split ratio is fixed by one quantity per medium — impedance, Topic 7 — and the same formulas govern sound at walls, light at glass, signals at cable junctions, and seismic waves at rock layers. This topic derives the coefficients for strings; the pattern transfers.

## Two strings joined

String 1 (x < 0) with density μ₁, string 2 (x > 0) with μ₂, same tension F_T (junction massless, tension continuous), joined at x = 0. Wave speeds v₁ = √(F_T/μ₁), v₂ = √(F_T/μ₂). Incident wave from left, amplitude A_i, frequency ω. Reflected wave amplitude A_r, transmitted A_t, same ω — boundary must match at every instant, so frequency is preserved, as Topic 1 promised. Wavelengths differ: λ₁ = 2πv₁/ω, λ₂ = 2πv₂/ω.

Two conditions at x = 0. First, displacement continuous (strings joined): A_i + A_r = A_t. Second, transverse force continuous, i.e. slope continuous since F_T common: k₁(A_i − A_r) = k₂A_t, where sign reflects reflected wave travelling left. Solve: using k = ω/v,

$$A_r/A_i = (v₂ − v₁)/(v₂ + v₁), \quad A_t/A_i = 2v₂/(v₁ + v₂)$$

Define **characteristic impedance** of a string Z = F_T/v = √(F_Tμ) = μv, units kg/s. Then coefficients take the universal form

$$r = A_r/A_i = (Z₁ − Z₂)/(Z₁ + Z₂), \quad t = A_t/A_i = 2Z₁/(Z₁ + Z₂)$$

Check equivalence: Z ∝ 1/v at fixed tension, so (Z₁ − Z₂)/(Z₁ + Z₂) = (1/v₁ − 1/v₂)/(1/v₁ + 1/v₂) = (v₂ − v₁)/(v₂ + v₁). Yes. Impedance form is the one to memorize; it recurs for sound (Z = ρv), cables (Z₀ in ohms), and light (refractive index plays analogous role).

## Reading the coefficients

If Z₂ is much larger than Z₁ (heavy second string, or wall): r → −1. Reflected wave inverted, amplitude equal. That is fixed-end reflection: pulse flips sign, node at boundary. If Z₂ much smaller (light string, free end): r → +1, reflected upright, antinode at boundary. If Z₂ = Z₁: r = 0, no reflection, t = 1 — matched media, wave unaware of boundary. **Impedance matching** is the engineering goal wherever reflection wastes power or corrupts signals: audio speakers, antennas, ultrasound gel on skin, anti-reflection coatings.

Transmitted amplitude can exceed incident: t up to 2 when Z₂ → 0. That does not violate energy; power depends on Z as well. Power carried P = (1/2)Zω²A² for string (from Topic 2, P = (1/2)μvω²A² and Z = μv). Reflected power fraction R = r². Transmitted fraction T = (Z₂/Z₁)t² = 4Z₁Z₂/(Z₁ + Z₂)². Check R + T = 1: (Z₁ − Z₂)² + 4Z₁Z₂ = (Z₁ + Z₂)². Energy conserved, as required. Amplitude coefficients deceive; power coefficients audit.

Worked example 1. μ₁ = 0.010 kg/m, μ₂ = 0.040 kg/m, F_T = 100 N. v₁ = 100 m/s, v₂ = 50 m/s. Z₁ = F_T/v₁ = 1.0 kg/s, Z₂ = 2.0 kg/s. r = (1 − 2)/3 = −0.333, t = 2/3 = 0.667. Power: R = 0.111, T = 0.889. Most energy transmits into heavier string despite amplitude dropping to two-thirds. Pulse into heavy rope: reflected inverted at one-third height, transmitted upright at two-thirds, shorter wavelength (slower speed, same f).

Worked example 2. Reverse direction: incident from heavy side, Z₁ = 2.0, Z₂ = 1.0. r = +0.333 (upright reflection), t = 4/3 = 1.333 (transmitted amplitude larger). Power R = 0.111, T = (1/2)(1.333)² = 0.889. Same power split, different amplitudes. Direction matters for amplitude, not for power fractions — reciprocity in action.

> **Misconception:** "Transmitted amplitude bigger than incident means energy was created." No: lighter medium moves more for same power. A_t = 1.33A_i into half the impedance carries (Z₂/Z₁)t² = 0.889 of power. Always audit with power, never amplitude alone. The same trap appears in transformers (voltage up, current down) and levers.

## Fixed and free ends as limits

Fixed end: Z₂ → ∞, r = −1. Pulse inverts. Standing wave node at end, Topic 5. Free end: Z₂ → 0, r = +1, pulse upright, antinode. Real ends are between: bridge of guitar is near-fixed but moves slightly, leaking energy into soundboard — that leak is the sound. A perfectly fixed bridge would ring forever and be silent. Instrument design is controlled imperfect reflection.

Echo timing uses same idea: pulse reflects, return time gives distance. Sonar, radar, ultrasound imaging, cable fault location (time-domain reflectometry): send pulse, time echo, locate impedance change. A cable fault at distance d returns reflection after 2d/v; sign of r says whether fault is open (r → +1) or short (r → −1). Technicians read faults from echo sign and delay.

## Sound and light versions

Sound at boundary between fluids: Z = ρv (specific acoustic impedance, Pa·s/m). Air Z ≈ 415, water Z ≈ 1.48 × 10⁶. Ratio about 3600. Sound from air hitting water: r = (415 − 1.48×10⁶)/(sum) ≈ −0.9994, power transmitted T = 4Z₁Z₂/(Z₁+Z₂)² ≈ 0.0011, about 0.1%. Shouting at a pool surface barely enters water; fish barely hear airborne sound, and underwater sound barely escapes. Ultrasound gel eliminates air gap between transducer and skin for exactly this reason: match impedance, kill reflection.

Light at normal incidence, glass n = 1.5 from air n = 1: amplitude r = (n₁ − n₂)/(n₁ + n₂) = −0.20, power R = 0.04. Four percent reflects off each glass surface — camera lenses with many elements lose much light and ghost, hence anti-reflection coatings: thin layer with intermediate impedance, reflections cancel by interference (next sprint). Same formula, optical clothing.

Worked example 3. Speaker cable / antenna: 50 Ω source into 75 Ω load. r = (50 − 75)/125 = −0.20, R = 4% power reflected, SWR = 1.5 (Topic 4). Into open circuit r = +1, all power reflects, voltage doubles at end — can damage transmitter. Matching networks exist to make Z₂ look like Z₁.

## Multiple boundaries

Two boundaries close together (thin layer) reflect twice; reflections interfere, total reflection depends on layer thickness versus λ. Quarter-wave layer with Z = √(Z₁Z₂) gives perfect matching at design frequency: anti-reflection coating, impedance transformer in RF, acoustic matching layer in ultrasound transducer. Half-wave layer is transparent (reflections cancel, as if absent). This is interference applied to boundaries; next sprint develops the phase bookkeeping.

## Exercises

1. Z₁ = 2.0, Z₂ = 6.0 (units kg/s). Find r, t, R, T.
2. Incident amplitude 10 mm in Exercise 1. Reflected and transmitted amplitudes?
3. String μ₁ = 0.0050, μ₂ = 0.020 kg/m, F_T = 80 N. v₁, v₂, Z₁, Z₂, r, t.
4. What Z₂ gives r = −0.50 from Z₁ = 4.0? Power transmitted fraction?
5. Sound air to water using Z values in text: compute T more precisely and r.
6. Cable fault echo returns in 2.0 μs, v = 2.0 × 10⁸ m/s, reflection inverted. Distance and fault type?
7. Glass surface R = 4%. Two surfaces of a window, ignoring multiple reflections: transmitted fraction? Why do multiple reflections raise it slightly?
8. Design quarter-wave matching impedance between Z₁ = 50 Ω and Z₂ = 200 Ω.

## Solutions

1. r = (2 − 6)/8 = −0.50. t = 4/8 = 0.50. R = 0.25. T = (6/2)(0.25) = 0.75. Sum 1.
2. Reflected −5.0 mm (inverted), transmitted 5.0 mm.
3. v₁ = √(80/0.005) = 126 m/s, v₂ = √(80/0.020) = 63 m/s. Z₁ = 80/126 = 0.63, Z₂ = 80/63 = 1.26 kg/s. r = (0.63 − 1.26)/1.89 = −0.33, t = 0.67.
4. (4 − Z₂)/(4 + Z₂) = −0.5 gives 4 − Z₂ = −2 − 0.5Z₂, so 6 = 0.5Z₂, Z₂ = 12. T = 1 − r² = 0.75.
5. r = (415 − 1480000)/1480415 ≈ −0.99944. T = 4 × 415 × 1.48×10⁶/(1.4804×10⁶)² ≈ 0.00112, about 0.11%.
6. d = vt/2 = 200 m. For cable voltage, short circuit Z₂ = 0 gives r = −1, so inverted reflection means a short (or low-impedance fault). An open circuit would reflect upright, r = +1.
7. Each surface transmits 96%, two surfaces 0.96² = 0.922, about 92%. Multiple internal reflections send some reflected light forward again, raising total toward about 92.3% for lossless glass; energy audit still sums to 1.
8. Z = √(50 × 200) = 100 Ω.

## Essay prompts

1. Derive r and t from continuity conditions. State both conditions physically and why frequency must match.
2. Impedance matching: give three engineering examples from different domains and explain what failure looks like when mismatched.
3. Amplitude can rise across a boundary while power falls. Explain with numbers, and connect to transformers or levers.

## Summary

Boundary splits wave: r = (Z₁ − Z₂)/(Z₁ + Z₂), t = 2Z₁/(Z₁ + Z₂), power R = r², T = 4Z₁Z₂/(Z₁ + Z₂)², R + T = 1. Fixed end r = −1, free end r = +1, matched r = 0. Frequency preserved, wavelength changes.

What you can now do: compute reflection/transmission amplitude and power for strings, sound, cables, light; interpret echo sign and timing; specify matching impedance.

Forward link: Topic 7 defines impedance and wave speed across media systematically — strings, fluids, solids, cables (wave-equation).
