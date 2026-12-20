# 8. Dispersion: Phase Speed versus Group Speed

Throw a stone in a pond and watch ripples: the ring pattern expands, but individual crests move through the pattern, appearing at the back and vanishing at the front. Pattern speed and crest speed differ. That is dispersion: wave speed depends on frequency, so a pulse made of many frequencies changes shape as components separate. Everything so far assumed one speed v for all frequencies — non-dispersive idealization, good for strings and sound in air, false for water waves, light in glass, and waves in waveguides. This topic introduces the two speeds and the dispersion relation, previewing optics and signal engineering.

## Dispersion relation

For each sinusoidal component, relation between ω and k is the **dispersion relation** ω(k). Non-dispersive: ω = vk, straight line through origin, all components same speed. Dispersive examples: deep-water gravity waves ω = √(gk); flexural waves in a beam ω ∝ k²; light in plasma ω² = ω_p² + c²k²; string with stiffness, ω slightly above vk at large k.

**Phase speed** v_p = ω/k: speed of a crest of a single infinite sine wave. **Group speed** v_g = dω/dk: speed of envelope of a packet, of modulation, of energy and information in most cases. For ω = vk, v_p = v_g = v, no distinction — which is why earlier topics never needed two names. For dispersive media they split, and confusing them gives wrong arrival times for signals.

Derivation sketch: add two waves close in frequency, ω ± Δω, k ± Δk. Sum is carrier cos(kx − ωt) times envelope cos(Δk x − Δω t). Envelope moves at Δω/Δk, limit dω/dk. Beats from the damped-driven sprint, in space: envelope is the beat pattern. A pulse is many components; envelope travels at v_g evaluated at centre frequency, while crests inside travel at v_p, sliding through envelope if speeds differ.

## Worked examples

Deep-water waves: ω = √(gk). v_p = √(g/k) = √(gλ/2π). Long waves faster: λ = 100 m swell, v_p = √(9.81 × 100/6.28) = 12.5 m/s, about 45 km/h, crossing oceans in days. v_g = (1/2)√(g/k) = v_p/2. Energy travels half crest speed. Crests run through the group from back to front, matching pond observation. Storm swell sorts by wavelength: longest arrive first, period of arriving swell decreases over days — forecasters read storm distance from that sorting, dispersion as measurement.

Capillary ripples (surface tension σ): ω² = (σ/ρ)k³ for short waves. v_p ∝ √k, short ripples faster in phase, v_g = (3/2)v_p. Combined gravity-capillary has minimum phase speed near λ = 1.7 cm, about 0.23 m/s. Insects and radar sea-clutter live in this regime.

Light in glass: refractive index n depends on frequency, higher for blue than red in normal dispersion. Prism spreads colours because bending depends on n. Phase speed c/n. Group speed c/(n + ω dn/dω), slower than phase speed in normal dispersion. Optical fibre pulses spread because frequency components of a pulse travel at different group speeds — chromatic dispersion limits bit rate over distance; engineers compensate with dispersion-shifted fibre and chirped gratings. A 1 ns pulse over 100 km can broaden to many ns if unmanaged, overlapping neighbouring bits.

Waveguide / plasma: ω² = ω_p² + c²k². v_p = ω/k > c. v_g = c²k/ω < c. Product v_p v_g = c². Phase speed exceeding c violates nothing: infinite sine wave carries no information; envelope and energy go at v_g < c. This is the standard resolution of "faster than light" headlines. Ionosphere reflects radio below plasma frequency; above it, waves propagate with this dispersion.

> **Misconception:** "Group speed is just average phase speed." No: v_g = dω/dk is slope of dispersion curve, v_p = ω/k is slope of line from origin. On a curved ω(k) they differ, can differ in sign (backward waves in some metamaterials and backward-wave oscillators: energy flows opposite phase). Draw the curve; read both slopes geometrically.

## String stiffness: small dispersion, audible effect

Real string bending stiffness adds term: ω² = v²k² + (EI/μ)k⁴, E Young's modulus, I area moment. High harmonics (large k) run sharp: f_n slightly above n f₁, inharmonicity. Piano strings, short and thick in bass, show strong inharmonicity; tuners stretch octaves so harmonics align perceptually. Guitar intonation adjustments partly compensate. Ideal string Topic 5 series is first approximation; stiffness is measured correction.

Similarly sound in air has tiny dispersion and absorption from molecular relaxation; over kilometres, high frequencies fade — thunder rumbles low because highs absorbed, not because lightning is bass-only. Attenuation and dispersion come as a pair in causal media (Kramers–Kronig relations, later physics): frequency-dependent absorption implies frequency-dependent speed.

## Information, energy, causality

Which speed carries a signal? A sharp front (switch-on) travels at highest-frequency limit speed, c in vacuum-like media — front velocity. Envelope peak travels near v_g in weak dispersion, but in strong absorption envelope can distort and peak appear to move faster than c without information doing so; reshaping, not transport. Careful statements: no information exceeds c; phase speed may; group speed usually is energy speed in lossless dispersive media. Engineering arrival-time budgets use group delay: filters, cables, fibre specify group delay versus frequency, and distortion is variation of group delay across signal bandwidth.

Worked example. Fibre group index about 1.47: signal delay 1.47/c per metre = 4.9 ns/m, 100 km gives 490 μs one way. Undersea cable latency is physics, not inefficiency; trading systems pay for shorter paths because c and n set floor. Satellite link adds path length at c: geostationary round trip about 240 ms minimum. Wave speed budgets decide system architecture.

Worked check. Packet centre λ = 10 m deep-water wave: k = 0.628 rad/m, ω = √(9.81 × 0.628) = 2.48 rad/s, f = 0.395 Hz, v_p = 3.95 m/s, v_g = 1.98 m/s. Energy crossing 1 km takes about 505 s, crests would suggest 253 s. Using wrong speed errs factor two.

A compact diagnostic: send a short pulse and a long sine burst at centre frequency through the medium. If pulse arrival (envelope peak) matches burst phase advance, medium is effectively non-dispersive over that bandwidth and earlier topics apply unchanged. If they disagree, measure ω at several k, plot the dispersion curve, and read v_p from origin slope and v_g from tangent slope at operating point. That plot is the medium's identity card: string, water, plasma, and fibre each have a characteristic curve shape, and most wave engineering reduces to placing your signal on the right part of it.

Bandwidth matters in that judgement. A narrowband signal sees locally almost straight ω(k), so one group speed describes it well even in a dispersive medium. A broadband pulse samples curvature and spreads. Radio channels, ultrasound pulses, and seismic waves are all specified by centre frequency and bandwidth for exactly this reason: dispersion damage scales with bandwidth and distance together.

## Exercises

1. Dispersion ω = 4k² (units SI). Find v_p and v_g at k = 2.0 rad/m.
2. Deep-water λ = 200 m. v_p, v_g, period.
3. Plasma relation ω² = ω_p² + c²k² with ω = 2ω_p. Find v_p and v_g in terms of c.
4. Light in glass n = 1.52 at given frequency, group index 1.54. Phase and group speeds.
5. Two waves f = 100 and 102 Hz, speeds such that k values 2.00 and 2.05 rad/m. Envelope speed estimate Δω/Δk.
6. Fibre 50 km, group index 1.47. One-way delay. Round trip?
7. String inharmonicity: f₁ = 100 Hz, measured f₄ = 404 Hz instead of 400. Percent sharp? Which direction does stiffness push?
8. Capillary wave v_p = 0.20 m/s. v_g? Crests move which way through group?

## Solutions

1. ω = 16 rad/s. v_p = ω/k = 8.0 m/s. v_g = dω/dk = 8k = 16 m/s. Group twice phase.
2. k = 2π/200 = 0.0314 rad/m. ω = √(9.81 × 0.0314) = 0.555 rad/s, T = 11.3 s. v_p = ω/k = 17.7 m/s. v_g = 8.8 m/s.
3. c²k² = 3ω_p², k = √3 ω_p/c. v_p = ω/k = 2c/√3 = 1.155c. v_g = c²k/ω = √3 c/2 = 0.866c. Product c².
4. v_p = c/1.52 = 1.97 × 10⁸ m/s. v_g = c/1.54 = 1.95 × 10⁸ m/s.
5. Δω = 2π × 2 = 12.57 rad/s, Δk = 0.05 rad/m, v_g ≈ 251 m/s.
6. Delay = n_g L/c = 1.47 × 50000/3.00×10⁸ = 245 μs one way, 490 μs round trip.
7. (404 − 400)/400 = 1.0% sharp. Stiffness raises high harmonics above integer multiples.
8. v_g = 1.5 v_p = 0.30 m/s. Group faster than crests; crests drift backward through envelope, opposite to gravity waves.

## Essay prompts

1. Explain phase versus group speed with the two-wave envelope derivation. Which carries information and why?
2. Phase speed above c: explain why relativity survives, using plasma or waveguide example with numbers.
3. Dispersion as tool and nuisance: one case where spreading is exploited (prism, swell forecasting, spectroscopy) and one where engineers pay to undo it.

## Summary

Dispersion relation ω(k) governs all: v_p = ω/k crest speed, v_g = dω/dk envelope/energy speed. Equal only when ω ∝ k. Water waves, glass, plasma, stiff strings are dispersive; pulses spread, signals travel at group speed.

What you can now do: compute v_p and v_g from a dispersion relation, interpret pond ripples and swell sorting, budget signal delay, and reject faster-than-light phase claims correctly.

Forward link: next sprint superposes waves generally — interference, beats, diffraction beginnings (wave-superposition); acoustics and optics then apply dispersion in earnest.
