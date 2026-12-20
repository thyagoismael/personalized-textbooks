# Topic 5 — The Wavefunction and Probability

A weather forecast says 70 percent chance of rain in an equatorial town tomorrow. It does not say rain will fall at 70 percent strength. Quantum mechanics makes the same kind of statement about a single electron, with one crucial difference: the probability is computed from an amplitude that can interfere with itself. The **wavefunction**, written ψ (psi), is that amplitude. Everything measurable in this sprint is extracted from ψ by rules that experiments confirm to extraordinary precision.

## What ψ is

For a particle moving in one dimension, ψ(x, t) is a complex-valued function of position and time. Complex means it has magnitude and phase, like a phasor in AC circuit analysis from earlier sprints. The phase is not decoration: relative phase between contributions decides interference, Topic 6. ψ itself is not directly observable. No instrument reads out ψ at a point. What instruments record are detection events, energies, momenta, whose statistics ψ predicts.

The **Born rule**, proposed by Max Born in 1926 and confirmed by every counting experiment since, states that the **probability density** for finding the particle near position x is:

$$ P(x) = |ψ(x)|² $$

Probability of finding it between x₁ and x₂ is the integral of |ψ|² over that interval. |ψ|² has units of probability per metre in one dimension, so ψ has units of 1/√m. In three dimensions, |ψ|² is probability per cubic metre. Units are a working check: if your ψ has the wrong units, your normalisation is wrong.

**Normalisation** requires total probability one:

$$ ∫ |ψ|² dx = 1 $$

over all space. The particle is somewhere. Any proposed ψ that cannot be normalised is not a physical state; a pure plane wave of constant amplitude over infinite space is the standard example, useful as an idealisation, never a literal state (Topic 7 fixes this with wave packets).

## Probability is not ignorance, in the standard account

Classical probability often reflects ignorance: the coin is already heads or tails, you merely do not know. Quantum probability in the standard formalism is different in a testable way. In the double slit, the probability at a dark fringe is zero, although each slit alone gives nonzero probability there. Ignorance of which slit was taken would give the sum, not zero. The amplitude account, add ψ from both paths then square, gives zero. The data follow the amplitude account. Whether some deeper deterministic account underlies this is interpretation; the predictive rule is settled, and no experiment has found a deviation from the Born rule.

Repeated identical preparations give different individual outcomes with stable frequencies. That is the operational meaning of ψ: it encodes the statistics of an ensemble of identically prepared systems, and, in the standard view, the complete state of each one. A single detection does not reveal ψ. Ten thousand detections map |ψ|², exactly as the double-slit dots map the fringe pattern.

## A concrete ψ: particle in a box

An electron confined between impenetrable walls at x = 0 and x = L, a crude model of an electron in a nanostructure or a conjugated molecule, has standing-wave states:

$$ ψₙ(x) = √(2/L) sin(n π x / L),  n = 1, 2, 3, ... $$

Inside the box; zero outside. The ground state n = 1 peaks at the centre. |ψ₁|² peaks there too, so the electron is most likely found near the middle, never at the walls. The probability of finding it in the middle half of the box, from L/4 to 3L/4, is 0.818, computed in the worked examples. A classical particle bouncing at constant speed would give 0.50. The difference is measurable in principle and is the kind of prediction ψ exists to make.

Energies are quantised: Eₙ = n² h²/(8 m L²). For an electron in L = 1.0 nm, E₁ = 0.38 eV, and the n = 1 to n = 2 gap is 3 × 0.38 = 1.13 eV, near-infrared. Shrink L to 0.10 nm, atomic size, and E₁ = 38 eV. Confinement costs energy, steeply, as 1/L². Quantum dots change colour with size for exactly this reason: smaller dot, larger gaps, bluer emission. A display engineer tuning dot diameter is tuning Eₙ through L.

## Expectation values: averages the formalism predicts

The **expectation value** of position, written ⟨x⟩, is the average of many position measurements on identically prepared systems:

$$ ⟨x⟩ = ∫ x |ψ(x)|² dx $$

Similarly ⟨x²⟩ = ∫ x² |ψ|² dx, and the spread Δx = √(⟨x²⟩ − ⟨x⟩²) is the standard deviation of outcomes. For the box ground state, symmetry gives ⟨x⟩ = L/2, and Δx = 0.181 L. These are not properties of one measurement. They are predictions for the statistics, testable by repetition. Confusing ⟨x⟩ with "where the particle is" is a category error the notation invites and you must refuse.

Momentum has its own distribution, obtained from ψ by Fourier transform (Topic 7). A state with narrow position spread has wide momentum spread. That trade-off, quantified in Topic 8, is already implicit in the Fourier mathematics connecting the two distributions.

> **Misconception:** "ψ is a physical wave smeared through space, like water, and the electron is spread out with it." Wrong in the standard account. Detection always finds the whole electron at one place, never a fraction of its charge spread over the wave. ψ is an amplitude for outcomes. Some interpretations do treat ψ as physically real in a deeper sense, but none predict fractional electrons, and the smeared-charge picture fails on detection facts alone.

## Worked examples

**Example 1 — normalisation.** A state ψ = A sin(π x/L) on 0 to L. Normalisation: |A|² ∫ sin²(π x/L) dx = |A|² × L/2 = 1, so A = √(2/L). For L = 1.0 nm, A = √(2.0 × 10⁹) = 4.47 × 10⁴ m^(−1/2). Peak probability density |ψ|² at centre = 2/L = 2.0 × 10⁹ per metre. Multiply by a detector bin of width 0.01 nm = 1.0 × 10⁻¹¹ m: probability in that central bin ≈ 0.020. Two percent per central hundredth of the box. Sensible.

**Example 2 — middle-half probability.** P = ∫ from L/4 to 3L/4 of (2/L) sin²(π x/L) dx. Using sin² u = (1 − cos 2u)/2, the integral evaluates to 0.5 + 1/π = 0.818. The electron spends its probability concentrated centrally. Compare classical uniform: 0.50. The quantum distribution is not a small correction; it is a different shape.

**Example 3 — confinement energy.** Electron, L = 0.50 nm. E₁ = h²/(8 m L²) = (6.626 × 10⁻³⁴)²/(8 × 9.11 × 10⁻³¹ × 2.5 × 10⁻¹⁹) = 2.41 × 10⁻¹⁹ J = 1.50 eV. First excited state E₂ = 4 E₁ = 6.0 eV. A photon emitted in the 2 → 1 transition carries 4.5 eV, λ = 1240/4.5 = 276 nm, ultraviolet. Halving L quadrupled E₁ relative to the 1.0 nm case, the 1/L² law in action.

## Calculation exercises

1. Normalise ψ = A exp(−x²/(2 a²)) qualitatively: state why it is normalisable, what |ψ|² looks like, and where ⟨x⟩ lies. No integral evaluation required beyond symmetry.
2. For the box ground state with L = 2.0 nm, find peak |ψ|² and the probability in a central bin of width 0.020 nm.
3. Compute E₁ and the 2 → 1 photon wavelength for an electron in L = 0.20 nm.
4. A quantum dot emits at 620 nm, red, and a smaller dot at 520 nm, green. Using E ∝ 1/L², find the ratio of dot sizes.
5. For ψ₂ in the box, state where |ψ₂|² is zero inside the box, and the probability of finding the particle in the left half.
6. A state has ⟨x⟩ = 0 and ⟨x²⟩ = (0.30 nm)². Find Δx. If ⟨x⟩ shifts to 5.0 nm with the same shape, what is Δx?
7. A detector bin where |ψ|² = 1.0 × 10⁹ per metre has width 2.0 pm. Estimate the detection probability per electron in that bin.
8. Show that ψ = A sin(2π x/L) on 0 to L normalises with the same A = √(2/L), and state its energy relative to the ground state.

## Essay prompts

1. Explain the Born rule to an engineer using the rain-forecast analogy, then state two ways the analogy fails. Include interference and single-event discreteness.
2. "The electron is most likely at the centre of the box" — unpack this sentence precisely. What experiment tests it, and what would a classical bouncing particle predict instead?
3. Quantum dots are sold by emission colour. Trace the chain from dot size to colour through Eₙ, with numbers, and state one practical limit of the particle-in-a-box model for real dots.

## Solutions

1. The Gaussian decays fast enough that ∫|ψ|² dx is finite, so A can normalise it. |ψ|² is a narrower Gaussian centred at zero. By symmetry ⟨x⟩ = 0. Δx is of order a; precisely, for this ψ, Δx = a/√2.
2. Peak |ψ|² = 2/L = 2/(2.0 × 10⁻⁹) = 1.0 × 10⁹ per metre. Bin probability ≈ 1.0 × 10⁹ × 2.0 × 10⁻¹¹ = 0.020.
3. E₁ scales as 1/L²: at 1.0 nm it is 0.38 eV, at 0.20 nm it is 0.38 × 25 = 9.4 eV. Gap E₂ − E₁ = 3 E₁ = 28 eV, photon λ = 1240/28 = 44 nm, extreme ultraviolet. Atomic-scale confinement means large energies.
4. E ∝ 1/L², so L ∝ 1/√E ∝ √λ. Ratio L_red/L_green = √(620/520) = 1.09. A 9 percent size change shifts red to green in this crude model; real dots also have material band gaps, so treat as scaling guidance.
5. ψ₂ = √(2/L) sin(2π x/L) vanishes at x = L/2 inside the box, a node. By symmetry, probability in the left half is 0.50, as is the right half. The node is a point of zero density, not a wall; probability flows in the formalism without the particle "crossing" in any classical sense.
6. Δx = √((0.30 nm)² − 0) = 0.30 nm. Shifting the whole distribution does not change its spread: Δx stays 0.30 nm. Spread measures width, not location.
7. P ≈ 1.0 × 10⁹ × 2.0 × 10⁻¹² = 2.0 × 10⁻³, two electrons per thousand in that bin.
8. ∫ sin²(2π x/L) dx from 0 to L = L/2, same as n = 1, because sin² averages 1/2 over whole periods. So A = √(2/L). Energy E₂ = 4 E₁.

## Summary

ψ is a complex amplitude; |ψ|² is probability density (Born rule), normalised to one. Expectation values and spreads predict measurement statistics over repeated identical preparations. The particle in a box shows quantised energies Eₙ = n²h²/(8mL²), central probability concentration, and the 1/L² confinement cost behind quantum-dot colour.

**What you can now do:** normalise simple states, compute probabilities from |ψ|², use expectation values and spreads correctly, and estimate confinement energies and emission wavelengths.

Forward link: Topic 6 adds amplitudes from alternative paths, where phase turns probability arithmetic into interference.
