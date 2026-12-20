# Topic 3 — Second-Order Corrections and Level Repulsion

Two guitar strings tuned almost alike, coupled through the bridge, refuse to keep their separate pitches. They split into two combined modes, one higher, one lower than either original. Quantum levels do the same. When a perturbation couples two levels, they push apart. Second-order perturbation theory is the formula for that push, and it explains a fact with no classical analogue at first glance: a ground state coupled to anything at all always shifts down in energy.

## The second-order formula

Collect terms of order λ² in H |n⟩ = E_n |n⟩, take the inner product with ⟨n⁰|, and insert the first-order state from Topic 2. The result:

$$ E_n² = Σ_{m≠n} |⟨m⁰|H'|n⁰⟩|² / (E_n⁰ − E_m⁰) $$

Every term is a squared coupling divided by an energy difference. Read it as a sum over **virtual transitions**: the perturbation throws the system from n into m, then back to n, and each round trip contributes coupling squared over gap. "Virtual" means m is never occupied as a real, energy-conserving state. It is an intermediate in the expansion. Do not picture the particle literally visiting m and returning; picture the state as a fixed superposition, Topic 2, whose energy accounts for all components at once.

The sign structure is the physics. For the ground state, every denominator E_0⁰ − E_m⁰ is negative, every numerator positive. So E_0² is always negative, whatever H' is. Coupling to excited states always lowers the ground-state energy. This is **level repulsion** from below: the ground state is pushed down by everything above it. An excited state is pushed down by levels above and up by levels below. Two coupled levels always move apart, never together, as long as the coupling is real physics and not a relabelling. Avoided crossings in molecular and solid-state spectra are this formula drawn as a graph.

## When first order vanishes, second order is the effect

Many important effects live entirely at second order. Parity kills E¹, and E² carries the whole phenomenon. The quadratic Stark effect, Topic 7, is one: energy shift proportional to E². The oscillator in a constant force, Topic 2 Exercise 4, is another: shift −c²/(2 m ω_0²). Van der Waals attraction between neutral atoms is a second-order effect of dipole coupling: each atom's fluctuations induce a dipole in the other, and the ground state of the pair shifts down. If you only ever computed first order, you would miss half of atomic physics.

Second-order sums run over all m ≠ n, including, in general, continuum states. That sounds uncomputable, and sometimes it is hard. Three practical escapes exist. First, selection rules: H' usually couples n to only a few m. Second, dominance: the nearest level with a large matrix element often contributes most of the sum, because denominators grow. Third, exact comparison: when an exact solution exists, expand it and read off E², as in Example 3 below. Estimating a sum by its largest term, with a stated error guess, is legitimate engineering. Pretending the sum has one term without checking is not.

## Convergence, and how to smell failure

The ratio |E_n²/E_n¹|, when E_n¹ ≠ 0, estimates the expansion parameter. Values like 0.01 mean first order was already good and second order is polish. Values near 1 mean the split is bad or the levels are near-degenerate, and adding more orders will not rescue you quickly. The cure is a better H_0, Topic 1, or degenerate treatment, Topic 4, or outright numerical diagonalization, the Practical Project. Perturbation series can also be **asymptotic**: terms shrink, reach a minimum, then grow. The best answer comes from stopping near the smallest term, not from summing forever. Fine-structure calculations live comfortably before that limit. Strong-field problems do not.

Check the two-level system exactly, because it calibrates everything. Levels at 0 and Δ, coupling V. Exact eigenvalues: Δ/2 ± √[(Δ/2)² + V²]. Expand for V much smaller than Δ: lower level ≈ −V²/Δ, upper ≈ Δ + V²/Δ. That is precisely E² with one term in the sum, for each level, opposite signs. Level repulsion, quantified. For V = 0.1 Δ, exact lower shift is −0.00990 Δ against the perturbative −0.0100 Δ: one percent error. For V = 0.5 Δ, exact −0.207 Δ against −0.25 Δ: twenty percent error. You now have a ruler. Coupling-to-gap ratio 0.1, trust second order to about a percent. Ratio 0.5, do not trust it for design numbers.

> **Misconception:** "Second order is a small correction to first order, so it matters less." Not always. When symmetry forces E¹ = 0, second order is the leading effect, the whole phenomenon: quadratic Stark shift, polarizability, van der Waals forces. "Order" counts powers of the perturbation, not importance. Ask what the first nonvanishing order is. That is the physics.

## Worked examples

**Example 1 — oscillator with H' = c x, by sum.** Matrix elements: ⟨n+1|x|n⟩ = √[(n+1)(h/(2π))/(2 m ω_0)], ⟨n−1|x|n⟩ = √[n (h/(2π))/(2 m ω_0)], all others zero. For state n, E_n² = c² (h/(2π))/(2 m ω_0) × [ (n+1)/(−(h/(2π)) ω_0) + n/((h/(2π)) ω_0) ] = −c²/(2 m ω_0²). Independent of n, matching the exact completing-the-square result from Topic 2. Check: two terms nearly cancel, leaving the small difference. Near-cancellation in sums is common; keep both terms before approximating.

**Example 2 — estimating a sum by dominance.** Ground state coupled to levels at gaps 10.2, 12.1, 12.8 eV (hydrogen-like) with matrix elements 0.30, 0.10, 0.05 eV. Contributions: −0.09/10.2 = −8.8 × 10⁻³ eV; −0.01/12.1 = −8.3 × 10⁻⁴ eV; −0.0025/12.8 = −2.0 × 10⁻⁴ eV. Total ≈ −9.8 × 10⁻³ eV. First term is 90 percent. Reporting −9 × 10⁻³ eV with a ten-percent uncertainty from neglected terms is honest and usually sufficient.

**Example 3 — polarizability from a known shift.** Hydrogen ground state in field E: H' = e E z, E¹ = 0 by parity, and the exact second-order sum gives E² = −(9/4)(4π ε_0) a_0³ E². Define **polarizability** α_p by E² = −(1/2) α_p E². Then α_p = (9/2)(4π ε_0) a_0³ ≈ 7.4 × 10⁻⁴¹ C m²/V. Check at E = 10⁷ V/m: shift = −(1/2)(7.4 × 10⁻⁴¹)(10¹⁴) J = −3.7 × 10⁻²⁷ J = −2.3 × 10⁻⁸ eV. Tiny, as Topic 7 develops. The atom is stiff against laboratory fields because its internal field is 5 × 10¹¹ V/m.

## Calculation exercises

1. Two levels, gap Δ = 1.0 eV, coupling V = 0.20 eV. Compute second-order shifts and exact shifts. Percentage error of perturbation theory?
2. Ground state coupled to one excited state, gap 5.0 eV, matrix element 0.25 eV. Compute E_0² and the admixture amplitude in the corrected state.
3. An excited state sits between levels 2.0 eV below and 3.0 eV above, coupled to each by 0.30 eV. Compute E². Which neighbour wins, and why?
4. Oscillator, H' = c x, ground state only. Compute E_0² from the sum, showing only one term survives. Compare with Example 1.
5. Using the ruler from the text: coupling-to-gap ratios 0.05, 0.2, 1.0. Estimate the trustworthiness of second order in each case, in words and rough percent.
6. Hydrogen ground-state polarizability α_p = 7.4 × 10⁻⁴¹ C m²/V. Compute the shift at E = 10⁵ V/m and at E = 10⁸ V/m, in eV. At what field would the shift reach 1 meV?
7. A perturbation gives E¹ = 40 meV, E² = −2 meV. Estimate the expansion parameter and E³. Is first order alone defensible for a 1 meV design tolerance?
8. Show from the formula that if H' couples state n only to higher states, E_n² is negative. What physical statement does this make about level repulsion?

## Essay prompts

1. Explain level repulsion to a musician using coupled strings, then state precisely where the analogy breaks for quantum levels.
2. "Virtual transitions" is dangerous language. Explain what the sum over m actually represents, and one wrong conclusion a literal reading would produce.
3. When is estimating a second-order sum by its largest term good engineering, and when is it self-deception? Give criteria, not slogans.

## Solutions

1. Perturbative: lower −V²/Δ = −0.040 eV, upper +0.040 eV. Exact: 0.5 ± √(0.25 + 0.04) = 0.5 ± 0.5385, so shifts −0.0385 and +0.0385 eV. Error about 4 percent. Ratio 0.2 already costs a few percent.
2. E_0² = −(0.25)²/5.0 = −0.0125 eV. Amplitude = 0.25/(−5.0) = −0.050. Probability 0.25 percent. Consistent small mixing.
3. E² = (0.30)²/(+2.0) + (0.30)²/(−3.0) = 0.045 − 0.030 = +0.015 eV. The lower neighbour wins: smaller gap, larger term, pushes the state up. Net shift is the imbalance of pushes.
4. Only m = 1 couples: ⟨1|x|0⟩ = √[(h/(2π))/(2 m ω_0)]. E_0² = c² (h/(2π))/(2 m ω_0) / (−(h/(2π)) ω_0) = −c²/(2 m ω_0²). Matches Example 1 at n = 0, where the downward term is absent.
5. Ratio 0.05: error of order ratio², well under a percent. Ratio 0.2: a few percent, usable with stated uncertainty. Ratio 1.0: expansion meaningless as a quantitative tool; diagonalize exactly or choose a better H_0. The two-level ruler: V/Δ = 0.1 gave 1 percent, 0.5 gave 20 percent.
6. Shift = −(1/2) α_p E². At 10⁵: −(1/2)(7.4 × 10⁻⁴¹)(10¹⁰) = −3.7 × 10⁻³¹ J = −2.3 × 10⁻¹² eV. At 10⁸: a thousand times the field, a million times the shift: −2.3 × 10⁻⁶ eV. For 1 meV = 1.602 × 10⁻²² J: E² = 2 × 1.602 × 10⁻²² / 7.4 × 10⁻⁴¹ = 4.3 × 10¹⁸, E ≈ 2.1 × 10⁹ V/m. Far beyond ordinary laboratory fields, still far below the atomic field.
7. Ratio 2/40 = 0.05. Expect E³ near 0.1 meV. First order alone leaves a 2 meV error, twice the tolerance. Include second order; residual error near 0.1 meV is acceptable.
8. Every denominator E_n⁰ − E_m⁰ is negative, every numerator is a square, so every term is negative. Coupling to higher states always pushes a level down. Repulsion is directional: levels flee each other.

## Summary

E_n² = Σ_{m≠n} |⟨m|H'|n⟩|²/(E_n⁰ − E_m⁰). Ground states always shift down. Coupled levels repel. When parity kills first order, second order is the leading effect: polarizability, quadratic Stark shift, van der Waals attraction. The two-level exact solution calibrates accuracy: coupling over gap 0.1 gives percent-level trust, 0.5 does not.

**What you can now do:** compute and estimate second-order shifts, predict the sign of a shift before computing, and judge from coupling-to-gap ratios whether perturbation theory deserves trust.

Forward link: Topic 4 handles the case these formulas refuse: degenerate levels, where the gap is zero and the states must be chosen correctly before anything else.
