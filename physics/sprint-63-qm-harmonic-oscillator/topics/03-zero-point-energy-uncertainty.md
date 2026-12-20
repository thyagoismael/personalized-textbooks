# Topic 3 — Zero-Point Energy and the Uncertainty Principle

Cool a crystal toward absolute zero and its atoms do not stop. X-ray measurements show they still spread over a small region around their lattice sites, even when thermal motion is gone. Liquid helium refuses to freeze at atmospheric pressure even at the lowest temperatures, because its atoms' residual motion is too large for a solid lattice to hold. That residual motion is **zero-point motion**, and its energy, E₀ = (1/2) h f per oscillator, is not a bookkeeping artifact. It has measurable consequences.

## Why the ground state cannot be still

Classically, the lowest energy is zero: sit exactly at x = 0 with p = 0 forever. Quantum mechanics forbids that state. The **uncertainty principle** states that position spread σ_x and momentum spread σ_p, standard deviations over many identical measurements, obey:

$$ σ_x σ_p ≥ h/(4π) $$

A particle exactly at x = 0 has σ_x = 0, forcing σ_p to be infinite. A particle exactly at rest has σ_p = 0, forcing σ_x infinite, spread over all space. Neither is a bound oscillator. Confinement in the parabola costs kinetic energy, and spreading out costs potential energy. The ground state is the compromise that minimises the sum.

Make that quantitative. For a state centred at x = 0 with ⟨p⟩ = 0, mean potential energy is (1/2) m ω² σ_x². Mean kinetic energy is σ_p²/(2m), and uncertainty gives σ_p ≥ h/(4π σ_x). So:

$$ ⟨E⟩ ≥ (h/(2π))²/(8 m σ_x²) + (1/2) m ω² σ_x² $$

First term: squeeze σ_x smaller and kinetic energy rises as 1/σ_x². Second term: spread wider and potential energy rises as σ_x². Minimise over σ_x by setting the derivative to zero. The two terms come out equal, each (1/4)(h/(2π)) ω, and:

$$ E_min = (1/2) (h/(2π)) ω = (1/2) h f $$

Exactly the ground-state energy from solving the Schrödinger equation. The uncertainty principle is not an extra rule pasted onto quantum mechanics. It is a consequence of the wave nature of ψ, and here it predicts the zero-point energy in three lines.

The minimising width is:

$$ σ_x = √((h/(2π))/(2 m ω)) $$

This is often called the **zero-point amplitude** or zero-point spread. The matching momentum spread is σ_p = √(m ω (h/(2π))/2), and their product is exactly h/(4π): the ground state saturates the uncertainty bound. It is as localised as quantum mechanics allows, given the parabola.

Unit check: (h/(2π))/(m ω) has units (J·s)/(kg/s) = (kg·m²/s)/(kg/s) = m². Square root gives metres. Limiting checks: heavier mass or higher frequency gives smaller spread. A stiff, heavy oscillator is well localised. A light, soft one is not. Hydrogen, the lightest atom, has the largest zero-point motion, which is why isotope effects, below, are biggest for hydrogen.

## Numbers: molecule, crystal, spring

For HCl, m here is the reduced mass μ = 1.63 × 10⁻²⁷ kg and ω = 5.43 × 10¹⁴ rad/s. Then σ_x = √(1.055 × 10⁻³⁴/(2 × 1.63 × 10⁻²⁷ × 5.43 × 10¹⁴)) = √(5.96 × 10⁻²³) ≈ 7.7 × 10⁻¹² m. That is 0.077 ångström, against a bond length of 1.27 ångström. The atoms' separation fluctuates by about 6% even in the ground state, at zero temperature. Chemistry done at this precision, bond lengths from spectroscopy, must include it.

For an atom in a crystal, take m = 5.0 × 10⁻²⁶ kg, about 30 atomic mass units, vibrating at f = 5.0 × 10¹² Hz, so ω ≈ 3.14 × 10¹³ rad/s. σ_x = √(1.055 × 10⁻³⁴/(2 × 5.0 × 10⁻²⁶ × 3.14 × 10¹³)) ≈ 5.8 × 10⁻¹² m. Small against a lattice spacing near 3 × 10⁻¹⁰ m, about 2%. Solids are well-defined objects because zero-point spread is a small fraction of atomic spacing. Helium is the exception: light mass, weak forces, low ω, large spread, no freezing at normal pressure.

For the bench spring, m = 0.50 kg, ω = 20 rad/s: σ_x = √(1.055 × 10⁻³⁴/20) ≈ 2.3 × 10⁻¹⁸ m. That is a billion times smaller than an atom. Zero-point motion of macroscopic springs is unmeasurable directly, which is why classical engineering never meets it. Precision instruments are another matter: gravitational-wave detectors and atomic-force microscopes fight quantum noise at exactly this scale, scaled up by sensitivity.

## Zero-point energy is not extractable

A recurring temptation: if everything has (1/2) h f sitting in it, why not harvest it? Because it is the ground state, the lowest energy the system can have. Extracting energy means ending in a lower state. There is none. You can extract the difference E₁ − E₀ by letting an excited oscillator decay. You cannot extract E₀ itself without changing the system, for example by changing ω, and changing ω costs or yields work exactly accounted by ordinary thermodynamics. Moving Casimir plates, below, does extract work, but the plates must be reset, and the cycle nets zero or worse. No perpetual motion hides here.

What zero-point energy does do is shift equilibria and reaction rates. A chemical bond's effective dissociation energy, measured from the ground vibrational state, is the depth of the potential well minus (1/2) h f. Replace hydrogen with deuterium, twice the mass: ω falls by √2, zero-point energy falls, the bond is effectively stronger, and reactions breaking that bond run slower. This **kinetic isotope effect** can change rates by factors of several at room temperature and is used to probe reaction mechanisms. It is zero-point energy doing chemistry.

## Vacuum fluctuations and the Casimir effect

Topic 8 treats each electromagnetic field mode as an oscillator. Then even empty space, all modes in n = 0, carries zero-point energy (1/2) h f per mode. Summed over all modes it diverges, a famous problem handled by renormalisation in quantum field theory. Differences in zero-point energy, however, are finite and measurable. Two uncharged metal plates close together restrict which field modes fit between them, lowering the zero-point energy inside relative to outside. The plates attract. This **Casimir effect**, predicted in 1948 and measured precisely since the 1990s, gives a pressure near 1.3 × 10⁻³ Pa at 1 μm separation, rising as 1/d⁴ to about 13 Pa at 0.1 μm. At nanometre gaps in micro-electromechanical devices, Casimir forces cause stiction, parts sticking permanently. Zero-point energy is a design constraint in nanotechnology, not philosophy.

> **Misconception:** "Zero-point energy is energy we could mine from the vacuum, free power waiting for the right machine." Wrong. The ground state is by definition the lowest available state; there is no lower state to fall into while releasing energy. Casimir work is real but cyclic: separating the plates again costs at least what attraction gave. Claims of vacuum-energy generators violate energy conservation, however they are dressed.

## Worked examples

**Example 1 — deuterium substitution.** HCl has f = 8.64 × 10¹³ Hz, E₀ = 0.179 eV. In DCl the reduced mass roughly doubles, so f falls by √2 to 6.11 × 10¹³ Hz and E₀ falls to 0.126 eV. Difference: 0.053 eV, about twice k_B T at 300 K (0.026 eV). A reaction whose rate depends on breaking this bond can differ by a factor near exp(0.053/0.026) ≈ 7.7 between isotopes, order of magnitude. Real factors vary, but the scale is right: isotope effects are large for hydrogen precisely because its zero-point energy is large.

**Example 2 — uncertainty audit.** A ground-state oscillator has σ_x = 1.0 × 10⁻¹¹ m. Minimum σ_p = h/(4π σ_x) = 6.626 × 10⁻³⁴/(4π × 10⁻¹¹) ≈ 5.3 × 10⁻²⁴ kg·m/s. For a hydrogen atom mass 1.67 × 10⁻²⁷ kg, that is a velocity spread σ_v = σ_p/m ≈ 3,200 m/s. Large by workshop standards, ordinary by atomic ones: electrons in hydrogen move near 2 × 10⁶ m/s. Confinement to atomic scales implies fast motion. That is why atoms do not collapse.

**Example 3 — when is zero-point spread visible?** Compare σ_x with system size. HCl: 0.077 Å against 1.27 Å, 6%, visible in spectroscopy. Crystal atom above: 2% of spacing, visible in X-ray Debye-Waller factors. Bench spring: 10⁻¹⁸ m against 0.05 m amplitude, fraction 10⁻¹⁷, invisible. Rule of thumb: zero-point effects matter when σ_x is at least about 1% of the relevant length, which happens for light masses and stiff bonds.

## Calculation exercises

1. An oscillator has f = 2.0 × 10¹³ Hz. Find E₀ in joules and eV.
2. A particle of mass 9.11 × 10⁻³¹ kg (electron) in a parabolic trap with ω = 1.0 × 10¹⁵ rad/s. Find σ_x.
3. Show from σ_x = √((h/(2π))/(2mω)) that doubling m at fixed k changes σ_x by a factor 2^(−1/4). Compute the factor numerically.
4. A ground-state oscillator has σ_x = 5.0 × 10⁻¹² m and m = 1.67 × 10⁻²⁷ kg. Find σ_p, σ_v, and mean kinetic energy. Compare with (1/4) h f if f = 8.6 × 10¹³ Hz.
5. Estimate E₀ for a crystal mode at f = 5.0 × 10¹² Hz in eV, and compare with k_B T at 300 K and at 10 K.
6. Casimir pressure scales as 1/d⁴ and is 1.3 × 10⁻³ Pa at 1.0 μm. Find it at 50 nm. Compare with atmospheric pressure, 1.0 × 10⁵ Pa.
7. A bond has well depth 4.50 eV and f = 9.0 × 10¹³ Hz. Find the effective dissociation energy from the ground state.
8. An ion trap has ω = 2π × 1.0 MHz, ion mass 6.6 × 10⁻²⁶ kg. Find σ_x. Why do quantum-computing groups care about this length?

## Essay prompts

1. Derive E₀ = (1/2) h f from the uncertainty principle in your own words, explaining why squeezing and spreading both cost energy. What does the equality of mean kinetic and potential energy in the ground state suggest?
2. Liquid helium does not freeze at atmospheric pressure; solid helium needs about 25 atmospheres. Explain using zero-point spread, mass, and weak interatomic forces. Why does the same argument not stop neon, mass 20 u, from freezing?
3. A salesman offers a vacuum-energy generator based on zero-point energy. Write the technical refutation: ground state, no lower state, Casimir cycle accounting. Keep it quantitative where possible.

## Solutions

1. E₀ = (1/2) h f = 0.5 × 6.626 × 10⁻³⁴ × 2.0 × 10¹³ ≈ 6.6 × 10⁻²¹ J ≈ 0.041 eV.
2. σ_x = √(1.055 × 10⁻³⁴/(2 × 9.11 × 10⁻³¹ × 1.0 × 10¹⁵)) = √(5.79 × 10⁻²⁰) ≈ 2.4 × 10⁻¹⁰ m, atomic scale, as expected.
3. ω = √(k/m) falls as m^(−1/2); σ_x depends on (mω)^(−1/2) = (m^(1/2))^(−1/2) at fixed k, so σ_x scales as m^(−1/4). Doubling m: factor 2^(−0.25) ≈ 0.84. Weak dependence; mass must change a lot to matter, except hydrogen to deuterium in rates through E₀.
4. σ_p = h/(4π σ_x) ≈ 6.626 × 10⁻³⁴/(6.28 × 10⁻¹¹) ≈ 1.05 × 10⁻²³ kg·m/s. σ_v ≈ 6,300 m/s. Mean kinetic σ_p²/(2m) ≈ (1.11 × 10⁻⁴⁶)/(3.34 × 10⁻²⁷) ≈ 3.3 × 10⁻²⁰ J. (1/4) h f = 0.25 × 5.7 × 10⁻²⁰ ≈ 1.4 × 10⁻²⁰ J. Same order; the chosen σ_x is smaller than the true HCl ground width 7.7 × 10⁻¹² m, so kinetic energy is larger. Consistent.
5. E₀ = (1/2) h f ≈ 1.66 × 10⁻²¹ J ≈ 0.010 eV. k_B T at 300 K is 0.026 eV, larger: mode thermally active. At 10 K, k_B T ≈ 0.00086 eV, much smaller than h f = 0.021 eV: frozen, zero-point only.
6. Ratio (1000/50)⁴ = 20⁴ = 160,000. Pressure ≈ 1.3 × 10⁻³ × 1.6 × 10⁵ ≈ 210 Pa, about 0.2% of atmospheric. At 10 nm it would reach about 1.3 × 10⁵ Pa, exceeding atmospheric pressure. Nanogaps are dominated by Casimir forces.
7. h f = 6.626 × 10⁻³⁴ × 9.0 × 10¹³ ≈ 5.96 × 10⁻²⁰ J ≈ 0.372 eV. E₀ = 0.186 eV. Effective dissociation: 4.50 − 0.19 ≈ 4.31 eV.
8. ω = 6.28 × 10⁶ rad/s. σ_x = √(1.055 × 10⁻³⁴/(2 × 6.6 × 10⁻²⁶ × 6.28 × 10⁶)) = √(1.27 × 10⁻¹⁶) ≈ 1.1 × 10⁻⁸ m, about 11 nm. Laser wavelengths and beam waists are hundreds of nanometres, so motional state changes measurably alter coupling to light; ground-state cooling to σ_x near this value is required for high-fidelity gates.

## Summary

The ground state has E₀ = (1/2) h f because uncertainty forbids sitting still at the bottom of the parabola: confinement costs kinetic energy, spreading costs potential energy, and the optimum balances them. Zero-point spread σ_x = √((h/(2π))/(2mω)) is percent-level for molecules and crystals, utterly negligible for macroscopic springs. Zero-point energy shifts bond strengths, drives isotope effects, prevents helium freezing, and produces Casimir forces, but it cannot be mined, because no lower state exists.

**What you can now do:** derive E₀ from uncertainty, compute σ_x and σ_p for molecular and trapped systems, and estimate isotope and Casimir effects with numbers.

Forward link: Topic 4 builds the algebraic machine, ladder operators, that generates every level and wavefunction from the ground state without solving differential equations each time.
