# Topic 8 — The Zeeman Effect, and When Perturbation Theory Ends

Sunlight through a spectroscope shows dark absorption lines. In sunspot spectra those lines split into components, and the splitting measures the sunspot's magnetic field, thousands of gauss, from 150 million kilometres away. That is the **Zeeman effect**: magnetic field splitting of spectral lines, discovered by Pieter Zeeman in 1896. It is perturbation theory where the perturbation is a magnetic interaction, the good states carry magnetic quantum numbers, and the splitting pattern encodes angular momentum and g-factors. This topic closes the sprint by also marking where the whole method stops.

## The magnetic perturbation

Electron magnetic moment: orbital part −(e/(2m)) L, spin part −(e/m) S, the spin **g-factor** being 2, twice the orbital value. In a field **B** along z, energy −μ·B gives:

$$ H' = (μ_B B/(h/(2π))) × (L_z + 2 S_z) $$

where **μ_B**, the **Bohr magneton**, is e (h/(2π))/(2m) = 9.274 × 10⁻²⁴ J/T = 5.788 × 10⁻⁵ eV/T. A second term, diamagnetic, proportional to B² (x² + y²), exists and is usually negligible at laboratory fields for low states; it matters for Rydberg states and very strong fields. Size check: μ_B B at B = 1 T is 5.8 × 10⁻⁵ eV, comparable to fine structure. At Earth's field, 5 × 10⁻⁵ T, it is 2.9 × 10⁻⁹ eV. Perturbation theory is safe across this whole range against electron-volt gaps; the competition is with fine structure, exactly as in the Stark case.

## Weak field: anomalous Zeeman effect and Landé g-factor

Weak field means μ_B B much smaller than fine-structure splitting. Diagonalize fine structure first: good states |n l j m_j⟩. Then H' within a j level gives:

$$ E¹ = μ_B g_J m_J B $$

where the **Landé g-factor** is:

$$ g_J = 1 + [j(j+1) + 3/4 − l(l+1)]/[2 j(j+1)] $$

The level splits into 2j + 1 equally spaced components, spacing μ_B g_J B. Different j, different g_J, different patterns: the **anomalous Zeeman effect**, anomalous only because spin was unknown when it was named. Examples: 2S_1/2, l = 0, j = 1/2: g_J = 2. 2P_1/2: g_J = 2/3. 2P_3/2: g_J = 4/3. Measuring a splitting pattern reads off g_J, hence l and j, hence the identity of the level. Spectroscopy identifies states the way a fingerprint identifies a person, and Zeeman patterns are among the prints.

Check numbers: B = 1 T, 2P_3/2, m_J = 3/2: shift = 5.788 × 10⁻⁵ × (4/3) × (3/2) = 1.16 × 10⁻⁴ eV. Frequency 28 GHz. Adjacent component spacing μ_B g_J B/h = 13.996 GHz/T × 4/3 ≈ 18.7 GHz at 1 T. The constant μ_B/h = 13.996 GHz/T is worth memorizing; electron spin resonance, ESR, lives on it.

## Strong field: Paschen-Back effect

Strong field means μ_B B much larger than fine-structure splitting. Now diagonalize the field first. L and S decouple, good states |n l m_l m_s⟩, and:

$$ E¹ = μ_B B (m_l + 2 m_s) $$

with spin-orbit coupling demoted to a small correction. This is the **Paschen-Back effect**. The pattern simplifies toward the **normal Zeeman effect**, triplet splitting μ_B B, seen when spin plays no net role, for example singlet-to-singlet transitions. Crossover field for hydrogen n = 2: μ_B B ≈ 4.53 × 10⁻⁵ eV gives B ≈ 0.78 T. Ordinary laboratory magnets straddle the crossover, so real spectra often need both terms diagonalized together in the manifold, Topic 4's quasi-degenerate method once more. Three regimes, weak, intermediate, strong, decided by one ratio: μ_B B against fine splitting. The Stark topic had the identical structure with E. Learn the pattern once, recognize it everywhere: two competing perturbations, regimes set by their relative size, diagonalize the bigger first.

Selection rules for transitions in field: Δm = 0, ±1, with polarization depending on Δm and viewing direction. Δm = 0 components, π polarization, vanish viewed along the field. Δm = ±1, σ components, are circularly polarized along the field. Polarization is data: it labels components and, in astrophysics, gives field direction, not only strength.

## Where perturbation theory ends

Every tool in this sprint assumed corrections small against gaps. Collect the failure modes. Strong fields ionize atoms: Stark perturbation theory dies at field ionization. Near-degeneracies demand diagonalization, not denominators. Continuum coupling turns bound states into resonances with widths, needing methods beyond bound-state perturbation theory. Series can be asymptotic, best truncated, not summed. And some physics is nonperturbative in principle: no power series in the coupling reaches it, as with certain bound states in strong coupling. The professional skill is not applying perturbation theory everywhere. It is checking the ratio, coupling over gap, field energy over binding, correction over spacing, before applying it, and switching tools, exact diagonalization, numerics, experiment, when the ratio says no. The Practical Project trains exactly that judgement on a two-level system you can solve both ways.

What survives every regime is the habit of thought: find the solvable core, name the perturbation, find its small parameter, choose good states by symmetry, compute order by order, audit with limits and counting. Fine structure, Stark, Zeeman are three verses of that one song. Molecular spectra, solid-state bands under strain, qubit control, clock shifts: same song, new verses. You now own the method.

> **Misconception:** "Anomalous Zeeman effect means something is wrong with the theory." The name is a fossil. Patterns looked anomalous before electron spin was known in 1925. With spin g-factor 2 and Landé's formula, every pattern is predicted. When a name says anomalous, ask what was unknown when it was coined. Usually the anomaly is in the history, not the physics.

## Worked examples

**Example 1 — normal triplet at 656.3 nm.** Singlet transition, splitting μ_B B, B = 1.0 T: ΔE = 5.788 × 10⁻⁵ eV. Δλ = λ² ΔE/(h c) = 656.3² × 5.788 × 10⁻⁵/1240 = 0.0201 nm. Resolving power needed: 656.3/0.0201 ≈ 33,000. Sunspot fields near 0.3 T give a third of this splitting in suitable lines, measurable, and measured routinely. That measurement is solar magnetometry.

**Example 2 — g-factor readout.** A level splits into 4 components with spacing 9.33 GHz at B = 0.50 T. Components 4 means 2j + 1 = 4, j = 3/2. Spacing μ_B g_J B/h: g_J = 9.33/(13.996 × 0.50) = 1.333 = 4/3. Matches 2P_3/2. Level identified from pattern alone. Check alternative: j = 3/2 with l = 2 gives g_J = 4/5 = 0.8, spacing 5.6 GHz. Excluded. The pattern discriminates.

**Example 3 — regime decision.** Hydrogen n = 2, B = 0.010 T. μ_B B = 5.79 × 10⁻⁷ eV against fine splitting 4.53 × 10⁻⁵ eV: ratio 0.013. Weak field, Landé formula applies, shifts near 10⁻⁶ eV, frequencies near 10⁸ Hz. At B = 5 T: μ_B B = 2.9 × 10⁻⁴ eV, ratio 6.4. Paschen-Back regime. Same atom, same formula sheet, different diagonalization order, decided by one ratio computed before anything else.

## Calculation exercises

1. Compute g_J for 3D_5/2 (l = 2, j = 5/2) and 3D_3/2. Which level splits wider per tesla?
2. B = 0.20 T, level 2S_1/2. List m_J values and shifts in eV and GHz.
3. ESR: electron spin resonance at B = 0.34 T. Estimate resonance frequency using μ_B/h = 13.996 GHz/T and g = 2. Which microwave band is that?
4. Proton magnetic moment is smaller by about 658 than the electron's spin moment scale: proton resonance is 42.58 MHz/T. Compute MRI proton frequency at 1.5 T and 3.0 T.
5. Find the Paschen-Back crossover field for n = 3 fine splitting, using the n = 3 spread 1.8 × 10⁻⁵ eV from Topic 6.
6. Strong field B = 2 T, state m_l = 1, m_s = −1/2. Compute E¹ = μ_B B (m_l + 2 m_s). Comment on the result.
7. Earth field 5 × 10⁻⁵ T: Zeeman shift scale in eV and Hz. Why do precision clocks shield magnetic fields or choose m = 0 states?
8. A transition shows three components, spacing proportional to B, central component absent viewed along B. Identify Δm assignments and polarizations.

## Essay prompts

1. Weak, intermediate, strong: describe the Zeeman regimes and the diagonalization order in each. Then map the same structure onto the Stark effect.
2. Zeeman patterns identify levels. Explain how component count and spacing determine j and g_J, and what ambiguity remains.
3. Collect this sprint's failure modes of perturbation theory. For each, state the diagnostic ratio you would compute before trusting the method.

## Solutions

1. j = 5/2: g_J = 1 + [8.75 + 0.75 − 6]/[2 × 8.75] = 1 + 3.5/17.5 = 1.20 = 6/5. j = 3/2: g_J = 1 + [3.75 + 0.75 − 6]/[2 × 3.75] = 1 − 1.5/7.5 = 0.80 = 4/5. 3D_5/2 splits wider, spacing ratio 1.5.
2. m_J = ±1/2, g_J = 2. Shifts ±5.788 × 10⁻⁵ × 2 × 0.5 × 0.20 = ±1.16 × 10⁻⁵ eV. In frequency: ±1.16 × 10⁻⁵/4.136 × 10⁻¹⁵ = ±2.80 GHz. Separation 5.6 GHz.
3. Frequency = g × 13.996 GHz/T × 0.34 T = 2 × 4.76 = 9.5 GHz. X-band microwaves, the standard ESR band. The magnet and microwave source are matched by this arithmetic.
4. At 1.5 T: 63.9 MHz. At 3.0 T: 127.7 MHz. MRI radiofrequency coils are tuned to these frequencies; the image encodes position as frequency through applied gradients, Zeeman physics as engineering.
5. B ≈ 1.8 × 10⁻⁵ eV / 5.788 × 10⁻⁵ eV/T = 0.31 T. Higher n, smaller fine splitting, lower crossover field. Rydberg states enter Paschen-Back in millitesla fields.
6. m_l + 2 m_s = 1 − 1 = 0. Shift zero at this order. Orbital and spin contributions cancel. Such states are field-insensitive to first order, valuable for clocks and qubits. Cancellation is a design resource.
7. μ_B B = 5.788 × 10⁻⁵ × 5 × 10⁻⁵ = 2.9 × 10⁻⁹ eV. Frequency: 2.9 × 10⁻⁹/4.136 × 10⁻¹⁵ = 7.0 × 10⁵ Hz. Sub-megahertz shifts ruin clocks aiming at hertz or better. Shielding, or m = 0 states with no first-order shift, is mandatory.
8. Normal triplet: Δm = 0 central π component, polarized parallel to B, absent along B because that polarization cannot propagate along the field direction; Δm = ±1 σ components, circularly polarized along B, linearly polarized perpendicular when viewed across. Polarization labels the components.

## Summary

H' = (μ_B B/(h/(2π)))(L_z + 2 S_z), μ_B = 5.788 × 10⁻⁵ eV/T. Weak field: E¹ = μ_B g_J m_J B, Landé g_J from l and j, patterns identify levels. Strong field: Paschen-Back, E¹ = μ_B B (m_l + 2 m_s). Crossover when μ_B B rivals fine splitting, near 0.8 T for n = 2. Perturbation theory ends where ratios approach one: strong fields, ionization, continuum coupling, nonperturbative physics. Check the ratio first, always.

**What you can now do:** compute Zeeman patterns and g-factors, decide weak versus strong field regimes, connect splittings to ESR, MRI, and solar magnetometry, and state when to abandon perturbation theory for diagonalization.

Forward link: the evaluation tests the whole sprint. Beyond it, time-dependent perturbation theory handles transitions and radiation, the next node, where H' varies with time and levels become lines with widths and rates.
