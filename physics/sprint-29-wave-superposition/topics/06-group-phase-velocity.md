# 6. Group velocity versus phase velocity

Watch ocean swell from a pier. Individual crests move through the group: a crest appears at the back, grows, travels forward through the packet, and dies at the front, while the group as a whole moves slower. Two speeds are visible at once. The crest speed is **phase velocity**. The packet speed is **group velocity**. In non-dispersive media they coincide and the distinction is invisible. In dispersive media they differ, and confusing them produces real errors, including apparent faster-than-light claims.

## 6.1 Definitions from the dispersion relation

A medium is described by its **dispersion relation** ω(k): the frequency of a wave as a function of wavenumber. For an ideal string, ω = vk, a straight line through the origin. For deep-water waves, ω = √(gk). For light in a plasma or a waveguide, ω² = ω₀² + c²k².

**Phase velocity** is the speed of a point of constant phase, a crest:

$$ v_p = ω/k $$

**Group velocity** is the speed of the envelope of a packet centred at k:

$$ v_g = dω/dk $$

the slope of the dispersion curve, where v_p is the slope of the line from the origin to the point. On a straight-line dispersion relation the two slopes are equal. On a curved one they differ. That picture is worth memorising: chord slope versus tangent slope.

Derivation sketch, from beats. Two waves k ± Δk/2, ω ± Δω/2. Their envelope (Topic 3, in space) moves at Δω/Δk. Let Δk shrink: envelope speed becomes dω/dk. With many components the packet envelope moves at v_g evaluated at the centre wavenumber, provided the packet is narrow in k. Energy and information travel at v_g in ordinary media. Crests travel at v_p and carry neither by themselves.

Worked example. Deep water, ω = √(gk), g = 9.8 m/s². Then v_p = ω/k = √(g/k) and v_g = (1/2)√(g/k) = v_p/2. For λ = 100 m, k = 2π/100 = 0.0628 rad/m. v_p = √(9.8/0.0628) ≈ 12.5 m/s. v_g ≈ 6.2 m/s. A swell group crosses 1,000 km at group speed in about 45 hours, while crests move through it twice as fast. Check units: g/k has units (m/s²)/(1/m) = m²/s²; square root is m/s. Correct.

## 6.2 When phase velocity exceeds c

For ω² = ω₀² + c²k² (plasma, waveguide, relativistic particle), v_p = ω/k is greater than c, while v_g = c²k/ω = c²/v_p is less than c. Numbers: if v_p = 1.25c, then v_g = c/1.25 = 0.80c. No information travels at v_p; a pure sinusoid is infinite and unchanging, so its crests arriving early transmit nothing. Modulate it into a packet and the modulation, the actual signal, travels at v_g below c. Relativity is safe, and the resolution is exactly the packet picture of Topic 5.

> **Misconception:** "Phase velocity above c breaks relativity, so the formula must be wrong." The formula is right and relativity is unbroken. Only energy and information are limited to c, and they travel at group velocity in these systems. A crest is a pattern, like the spot of a sweeping searchlight, not a moving object.

In regions of strong absorption, **anomalous dispersion** can make v_g formally exceed c or go negative. The packet is then severely distorted and absorbed; the front of a true signal still respects c. Treat such numbers as signs that the simple envelope picture has broken down, not as usable faster signalling.

## 6.3 Dispersion in practice

- **Sound in air:** nearly non-dispersive; v_p ≈ v_g ≈ 343 m/s across audible frequencies. Speech arrives undistorted over distance, only weaker. Good design by nature for communication.
- **Light in glass:** v depends on colour; blue slower than red in normal dispersion. A lens focuses colours at slightly different points (chromatic aberration); a prism separates them. In fibre, pulse spreading from dispersion limits bit rate times distance.
- **Water waves:** strongly dispersive; long swell outruns short chop, sorting storm waves by period over ocean distances. Surfers and forecasters use period as a proxy for distance travelled.
- **Seismic waves, bending waves in beams, waves on a stiff string:** all dispersive, each with its own ω(k). A piano string's stiffness makes high harmonics slightly sharp relative to exact integer multiples, an inharmonicity tuners compensate for. Topic 4's perfect ladder assumed a perfectly flexible string.

The general method never changes: get ω(k), differentiate for v_g, divide for v_p, and ask which speed your measurement actually tracks. A crest-timing measurement and an envelope-timing measurement of the same waves give different answers in dispersive media, and both are correct.

Worked check. Stiff string, approximately ω = vk√(1 + Bk²) with small B. Then v_p = v√(1 + Bk²) rises with k, and v_g = v(1 + 2Bk²)/√(1 + Bk²) rises faster. Higher harmonics travel faster and sound sharp. Limit B → 0 recovers v_p = v_g = v. Always run that limit; a dispersion formula that does not reduce to the non-dispersive case when its small parameter vanishes is suspect.

## 6.4 Measuring the two speeds

To measure v_p: track a crest, or measure λ and f and divide. To measure v_g: send a pulse or a modulated signal and time the envelope, or measure ω at two nearby k and take the slope. Radar, sonar, and fibre time-of-flight measurements are group-velocity measurements. Interferometer fringe spacing measures phase. Confusing the two in a dispersive medium is a systematic error no amount of precision removes; in fibre optics the difference between phase and group index is a standard correction, of order one percent, enormous by timing standards.

## Summary

Phase velocity v_p = ω/k tracks crests; group velocity v_g = dω/dk tracks the envelope, energy, and information. They agree only without dispersion. Deep-water v_g = v_p/2. Phase velocity may exceed c without violating relativity; signal velocity does not.

**What you can now do:** compute both velocities from a dispersion relation, identify which one a given measurement tracks, explain crest motion through a swell group, and dispose of faster-than-light phase claims correctly.

**Used later in:** acoustics and ocean waves, optics and fibre communications, plasma and waveguide physics, and quantum mechanics, where a particle's velocity is the group velocity of its packet.

## Calculation exercises

1. String, ω = 250k (SI). v_p and v_g? Dispersive or not?
2. Deep water, λ = 60 m, g = 9.8 m/s². Find k, ω, f, v_p, v_g.
3. Dispersion ω = αk² with α = 0.50 SI (bending-wave type). v_p and v_g at k = 10 rad/m? Ratio v_g/v_p?
4. Plasma-type: ω² = ω₀² + c²k², with ω = 2ω₀. Find v_p and v_g in units of c.
5. A packet in glass: phase index 1.50, group index 1.52. Phase and group speeds, c = 3.0 × 10⁸ m/s. Time for a pulse to cross 1.0 km of fibre: which speed, what time?
6. Swell period 12 s in deep water. Using ω = √(gk), find λ, v_p, v_g. (ω = 2π/12.)
7. Two waves: k = 9.0 and 11 rad/m, ω = 90 and 104 rad/s. Estimate v_g at k = 10 and v_p there (interpolate ω). Dispersive?
8. A signal must cross 300 km of dispersive medium, v_g = 2.0 × 10⁸ m/s, v_p = 2.2 × 10⁸ m/s. Arrival time of information? Error if you used v_p?

## Solutions

1. v_p = ω/k = **250 m/s**; v_g = dω/dk = **250 m/s**. Equal: **non-dispersive**.
2. k = 2π/60 ≈ 0.105 rad/m. ω = √(9.8 × 0.105) ≈ 1.01 rad/s; f ≈ **0.16 Hz** (period about 6.2 s). v_p = ω/k ≈ **9.7 m/s**; v_g = **4.8 m/s**, half of v_p.
3. v_p = αk = **5.0 m/s**; v_g = 2αk = **10 m/s**; ratio **2**. Envelope outruns crests, opposite of deep water.
4. c²k² = ω² − ω₀² = 3ω₀², so ck = √3 ω₀. v_p = ω/k = 2ω₀/(√3 ω₀/c) = **1.15c**. v_g = c²/v_p = **0.87c**. Product v_p v_g = c², as it must here.
5. v_p = c/1.50 = **2.00 × 10⁸ m/s**; v_g = c/1.52 ≈ **1.97 × 10⁸ m/s**. Pulse timing uses **group** speed: t = 1000/1.97 × 10⁸ ≈ **5.07 µs**. Using phase speed gives 5.00 µs, a 1.4% error.
6. ω = 0.524 rad/s. k = ω²/g = 0.274/9.8 = 0.0280 rad/m; λ = 2π/k ≈ **224 m**. v_p = ω/k ≈ **18.7 m/s**; v_g ≈ **9.4 m/s**. Long-period swell is fast, hence its forecasting value.
7. v_g ≈ Δω/Δk = 14/2 = **7.0 m/s**. ω at k = 10 ≈ 97 rad/s, v_p ≈ **9.7 m/s**. v_g ≠ v_p: **dispersive**, envelope slower than crests.
8. Information at v_g: t = 3.0 × 10⁵/2.0 × 10⁸ = **1.50 ms**. Using v_p gives 1.36 ms, about **9% early**. A systematic error, not noise.

## Essay prompts

1. Explain to a surfer why crests appear at the back of a swell group, travel through it, and vanish at the front, while the group moves slower. Use v_p and v_g with the deep-water ratio.
2. A headline claims a laboratory wave with phase velocity 1.5c, "faster than light." Write the correction: what was measured, what carries information, and what would have to be shown to threaten relativity.
3. Sound in air is nearly non-dispersive and light in glass is dispersive. Give one practical consequence of each fact, and explain what would change if they were swapped.
