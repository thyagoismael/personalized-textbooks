# Topic 7 — Orbital Angular Momentum, Space Quantization, and Spin

A figure skater spins faster pulling arms in. Angular momentum is conserved, tangible, classical. In the atom it survives, but quantized in a way no skater obeys: magnitude fixed by l, one component fixed by m, the other components fundamentally indefinite. This topic states the rules, computes with them, and connects them to magnetic fields, spectral splitting, and the spin that Topic 3 introduced. It also kills the orbit picture a second time, with numbers.

## Magnitude and component

For a state with quantum number l, the magnitude of **orbital angular momentum** L is

$$ |L| = sqrt(l(l+1)) (h/(2π)) $$

Not l times h/(2π). The sqrt(l(l+1)) is the separation constant from Topic 2 returning with physical meaning. For l = 0, |L| = 0. Ground-state hydrogen has no orbital angular momentum. No orbit, no circulation, confirmed by the spherical cloud. For l = 1, |L| = sqrt(2) h/(2π) = 1.49 × 10^-34 J s. For l = 2, sqrt(6) h/(2π). Large l, sqrt(l(l+1)) approaches l + 1/2, and classical intuition improves, as correspondence demands.

The z-component is quantized separately:

$$ L_z = m (h/(2π)), m = −l, ..., +l $$

This is **space quantization**: relative to a chosen axis, usually set by a magnetic field, L_z takes only 2l + 1 discrete values. L_x and L_y are not simultaneously definite. If L_z is sharp, the vector L is pictured on a cone around z, with fixed magnitude and fixed z-projection, azimuth indefinite. The cone picture is a mnemonic, not a trajectory. Its quantitative content is this: |L_z| maximum is l h/(2π), strictly less than |L| = sqrt(l(l+1)) h/(2π). Angular momentum never aligns fully with an axis for l > 0. For l = 1, m = 1: cos of cone angle = L_z/|L| = 1/sqrt(2), angle 45°. The vector cannot point along z. Uncertainty relations between components forbid it. A classical vector could. Measurement confirms the quantum rule through Zeeman splitting into 2l + 1 components.

Choice of z axis is ours unless a field or crystal chooses. Physics does not prefer z. We name the axis along the applied field and m becomes meaningful relative to it. Rotate the field, m redefines. States are physical, labels are relative to apparatus. Keep that distinction and many paradoxes dissolve.

## Magnetic moment and Zeeman splitting

Orbital motion of charge is a current loop, so orbital angular momentum carries a **magnetic moment**. For the electron, moment magnitude per unit angular momentum gives the Bohr magneton μ_B = e h/(4π m_e) = 9.27 × 10^-24 J/T = 5.79 × 10^-5 eV/T. The z-component is

$$ μ_z = − m μ_B $$

Minus sign: electron charge is negative, moment opposes angular momentum. In magnetic field B along z, energy shift is ΔE = −μ_z B = m μ_B B. Adjacent m levels split by μ_B B. At B = 1 T, splitting 5.79 × 10^-5 eV, frequency equivalent ΔE/h = 14 GHz, microwave range. At laboratory fields of 0.1 T to 10 T, splitting is spectroscopically routine. The normal Zeeman effect, splitting of spectral lines into components, was observed in 1896 and helped establish the electron. Anomalous Zeeman patterns, more components than orbital theory predicts, pointed to spin.

Spin angular momentum S has s = 1/2 fixed, magnitude sqrt(s(s+1)) h/(2π) = sqrt(3)/2 h/(2π), component S_z = m_s h/(2π) with m_s = ±1/2. Its magnetic moment is about twice as effective per unit angular momentum, g-factor near 2: μ_z for spin is approximately −2 m_s μ_B, so spin-up and spin-down split by 2 μ_B B in field B. The g-factor is not exactly 2. It is 2.002319..., measured to extraordinary precision and calculated by quantum electrodynamics. That small excess is among the most precisely verified predictions in science. Engineering uses g ≈ 2. Metrology does not.

Total angular momentum J combines orbital and spin, J = L + S as vectors, quantum number j = l + 1/2 or |l − 1/2|. Spin-orbit coupling, interaction between spin magnetic moment and the magnetic field the electron experiences moving through the nuclear electric field, splits levels by j. In hydrogen the splitting is near 10^-4 eV, fine structure. In heavy atoms it grows roughly as Z^4 and becomes chemically important, affecting spectra, magnetism, and even colour, gold's colour being partly relativistic and spin-orbit in origin. State labels in spectroscopy, like 2P_3/2, encode n, l letter, and j. You can now read them.

## Conservation and selection rules revisited

Angular momentum conservation explains selection rules from Topic 4. A photon carries angular momentum of one unit, h/(2π), in dipole emission. The atom's l must change by one to balance the books: Δl = ±1. m changes by 0 or ±1 depending on photon polarization and direction. Forbidden transitions are not violations waiting to happen. They proceed by slower routes, two photons, magnetic dipole, each conserving angular momentum in its own way. Conservation laws are accounting that nature never fudges. When a proposed process breaks one, look for the missing carrier.

> **Misconception:** "m tells you the tilt of the orbit plane, so m = l means the electron orbits in the xy-plane." Wrong. There is no orbit plane. m fixes L_z only. L_x and L_y remain indefinite, |L| exceeds maximum |L_z|, and the cloud for m = l is a torus-like distribution around z, not a ring trajectory. The cone mnemonic describes component statistics, not a tilted racetrack.

## Worked examples

**Example 1 — l = 2 angular momentum.** |L| = sqrt(6) h/(2π) = 2.449 × 1.055 × 10^-34 = 2.58 × 10^-34 J s. Allowed L_z: −2, −1, 0, 1, 2 in units of h/(2π). Maximum |L_z| = 2.11 × 10^-34 J s, less than |L|. Cone angle for m = 2: cos = 2/sqrt(6) = 0.816, angle 35.3°. Never zero.

**Example 2 — Zeeman splitting at 2.0 T.** Adjacent m splitting ΔE = μ_B B = 5.79 × 10^-5 × 2.0 = 1.16 × 10^-4 eV. For the 656 nm line, photon energy 1.89 eV, fractional shift 6.1 × 10^-5, wavelength shift about 0.040 nm. A grating spectrometer with resolving power λ/Δλ near 16000 separates it. Feasible, not trivial. Numbers decide instrument choice.

**Example 3 — spin splitting and resonance.** Electron spin resonance at B = 0.35 T: ΔE = 2 μ_B B = 2 × 5.79 × 10^-5 × 0.35 = 4.05 × 10^-5 eV. Frequency f = ΔE/h. Using h = 4.136 × 10^-15 eV s, f = 9.8 × 10^9 Hz, about 9.8 GHz, X-band microwaves. That is the standard ESR spectrometer design point. Field and frequency are locked by the constants. Choose one, the other follows.

## Calculation exercises

1. Compute |L| in units of h/(2π) and in J s for l = 0, 1, 3. Use h/(2π) = 1.055 × 10^-34 J s.
2. For l = 3, list L_z values and compute cone angle for m = 3 and m = 0. Interpret m = 0.
3. A field B = 0.80 T splits orbital m levels. Compute adjacent splitting in eV and equivalent frequency in GHz.
4. Spin resonance: find B needed for resonance at 9.5 GHz, using ΔE = 2 μ_B B and h = 4.136 × 10^-15 eV s.
5. State j values for l = 0, 1, 2 with s = 1/2. Write spectroscopic labels for n = 3, l = 2 states.
6. Magnetic moment z-component for m = −1 orbital state: compute μ_z in units of μ_B and energy shift in B = 1.5 T in eV.
7. Show |L_z| maximum is always less than |L| for l ≥ 1, by comparing l^2 with l(l+1). State the large-l limit of their ratio.
8. A transition changes l from 2 to 0 with one photon. Apply angular momentum conservation and Δl rule. What routes remain?

## Essay prompts

1. Space quantization offended classical intuition in 1922 and Stern-Gerlach confirmed it. Explain what was measured, what classical physics predicted, and why two spots rather than a smear settled the matter.
2. The electron g-factor differs from 2 by about 0.1%. Why does that tiny number matter scientifically, and when can an engineer ignore it?
3. Cone pictures of angular momentum help and mislead. State what the cone gets right quantitatively and what it falsely suggests.

## Solutions

1. l = 0: 0. l = 1: sqrt(2) = 1.414 units, 1.49 × 10^-34 J s. l = 3: sqrt(12) = 3.464 units, 3.65 × 10^-34 J s.
2. L_z/(h/(2π)) = −3, −2, −1, 0, 1, 2, 3. m = 3: cos = 3/sqrt(12) = 0.866, angle 30°. m = 0: cos = 0, angle 90°, L_z zero but |L| nonzero, components in xy-plane indefinite with zero average.
3. ΔE = 5.79 × 10^-5 × 0.80 = 4.63 × 10^-5 eV. Frequency = ΔE/h = 4.63 × 10^-5 / 4.136 × 10^-15 = 1.12 × 10^10 Hz = 11.2 GHz.
4. ΔE = h f = 4.136 × 10^-15 × 9.5 × 10^9 = 3.93 × 10^-5 eV. B = ΔE/(2 μ_B) = 3.93 × 10^-5/(1.158 × 10^-4) = 0.339 T.
5. l = 0: j = 1/2. l = 1: j = 1/2, 3/2. l = 2: j = 3/2, 5/2. Labels for 3d: 3D_3/2 and 3D_5/2.
6. μ_z = −m μ_B = +1 μ_B. Energy shift ΔE = −μ_z B = −μ_B × 1.5 = −8.69 × 10^-5 eV. Moment aligned with field lowers energy. Sign check passes.
7. l^2 < l(l+1) = l^2 + l for l ≥ 1, so l < sqrt(l(l+1)). Ratio l/sqrt(l(l+1)) = sqrt(l/(l+1)) approaches 1 as l grows. Classical alignment recovered asymptotically, never exactly.
8. Δl = −2 violates dipole rule and one-photon angular momentum balance. Routes: cascade 2 → 1 → 0 emitting two photons, or slower higher-multipole emission. Direct strong line absent.

## Summary

Orbital angular momentum magnitude is sqrt(l(l+1)) h/(2π), z-component is m h/(2π), with |m| ≤ l, so full alignment never occurs. Space quantization gives 2l + 1 orientations relative to a field axis. Orbital magnetic moment splits m levels by μ_B B, Zeeman effect. Spin s = 1/2, m_s = ±1/2, g near 2, splits by 2 μ_B B and enables ESR. Total j = l ± 1/2 with spin-orbit fine structure. Angular momentum conservation enforces Δl = ±1 dipole selection rules.

**What you can now do:** compute angular momentum magnitudes, components, and cone angles, predict Zeeman and spin-resonance splittings, read j labels, and use conservation to judge transitions.

Forward link: Topic 8 adds more electrons. Screening, Pauli, and filling order turn hydrogen orbitals into the periodic table.
