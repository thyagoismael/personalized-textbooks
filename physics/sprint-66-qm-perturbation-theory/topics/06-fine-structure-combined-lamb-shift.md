# Topic 6 — Fine Structure of Hydrogen II: The Combined Formula and the Lamb Shift

Add the three corrections of Topic 5 for every n = 2 state. A pattern jumps out that nobody put in by hand: 2s with j = 1/2 and 2p with j = 1/2 land at exactly the same energy, while 2p with j = 3/2 sits higher. The total depends only on n and j, not on l separately. That degeneracy was a prediction. Its tiny experimental failure, the **Lamb shift**, opened quantum electrodynamics. This topic totals the ledger and reads what the totals mean.

## The combined fine-structure formula

Summing relativistic, spin-orbit, and Darwin terms, the l dependence cancels into a j-only result:

$$ E_fs¹ = [E_n α²/n] × [1/(j + 1/2) − 3/(4n)] $$

Check it against Topic 5. n = 1, j = 1/2: E_1 α² × [1 − 3/4] = −13.6 × 5.33 × 10⁻⁵ × 0.25 = −1.81 × 10⁻⁴ eV. Matches the term-by-term total. n = 2, j = 1/2: (−3.4 × 5.33 × 10⁻⁵/2) × [1 − 3/8] = −9.06 × 10⁻⁵ × 0.625 = −5.66 × 10⁻⁵ eV. n = 2, j = 3/2: −9.06 × 10⁻⁵ × [1/2 − 3/8] = −9.06 × 10⁻⁵ × 0.125 = −1.13 × 10⁻⁵ eV. Splitting between j levels: 4.53 × 10⁻⁵ eV, the 11 GHz of Topic 5.

So the n = 2 manifold, four orbital states times spin, reorganizes into two energy levels: 2S_1/2 and 2P_1/2 degenerate, 2P_3/2 higher by 4.53 × 10⁻⁵ eV. Notation: capital letter for l, subscript j. The m_j degeneracy remains: each level holds 2j + 1 states, protected by rotational symmetry, since no direction in space has been singled out. Apply a field and that degeneracy goes, Topics 7 and 8.

Why should l cancel? Because all three corrections descend from one equation, Dirac's, whose hydrogen spectrum depends on n and j only. Perturbation theory rediscovering that structure term by term is a consistency check on both. When separate corrections conspire into a simpler total, suspect a deeper symmetry or a single parent theory. That suspicion is a research tool, not aesthetics.

## Reading a fine-structure spectrum

Spectral lines connect levels, with selection rules Δl = ±1, Δj = 0, ±1 (not 0 to 0). The Balmer-alpha line, n = 3 to n = 2 at 656.3 nm, becomes a cluster: n = 3 splits into j levels, n = 2 splits into two, allowed transitions give several close components spanning about 0.016 nm. Early spectroscopists saw broadening and doubling before theory explained the components. The lesson generalizes: an unresolved line is often several lines, and resolution is a physical instrument, not a luxury. Modern laser spectroscopy resolves hydrogen transitions to parts in 10¹⁵, turning the atom into a frequency standard and a test bed for fundamental constants.

## The Lamb shift: where this order of theory ends

In 1947 Lamb and Retherford measured 2S_1/2 sitting above 2P_1/2 by about 1058 MHz, an energy of 4.37 × 10⁻⁶ eV. Dirac theory, and our perturbation sum, said degenerate. The discrepancy is roughly a tenth of the fine splitting, relative order α³-ish beyond the gross structure, and it is real. Its cause: the electron interacts with the quantized electromagnetic field itself. Vacuum fluctuations jitter the electron, shifting s states, which sample the nucleus, more than p states. A second contribution, vacuum polarization, partly offsets it. Computing the shift required **quantum electrodynamics**, QED, a quantum field theory, developed in direct response to this measurement.

Place the scales in a row. Gross structure: 13.6 eV. Fine structure: 10⁻⁴ eV, factor α². Lamb shift: 10⁻⁶ eV, roughly another factor α. Hyperfine structure, from the proton's magnetic moment: 5.9 × 10⁻⁶ eV for the ground state, the 1420 MHz line of radio astronomy, wavelength 21 cm. Each layer is a perturbation on the previous, with its own small parameter and its own physics. The hierarchy is the organization of atomic physics. Knowing which layer a phenomenon lives in tells you which theory you need and what accuracy to expect. An engineer sizing a spectrometer, a clock, or a maser works inside this hierarchy whether naming it or not.

Check the Lamb number: 1058 MHz × h = 1.058 × 10⁹ × 4.136 × 10⁻¹⁵ eV = 4.37 × 10⁻⁶ eV. Against the fine splitting 4.53 × 10⁻⁵ eV, ratio 0.097, about α × 13, order α with a largish coefficient from logarithms. Coefficients matter; order-of-magnitude is a guide, not a guarantee.

> **Misconception:** "The Lamb shift shows perturbation theory failed, so the method is unreliable." Backwards. Perturbation theory within Dirac theory gave a sharp, exact degeneracy prediction. Experiment violated it at the next order of smallness, revealing new physics, QED, which is itself computed perturbatively, in powers of α, to the most accurate predictions in science. The method did not fail. It located its own boundary precisely, which is what good approximations do.

## Worked examples

**Example 1 — n = 3 levels.** E_3 = −1.511 eV. Prefactor E_n α²/n = −1.511 × 5.33 × 10⁻⁵/3 = −2.68 × 10⁻⁵ eV. j = 1/2: bracket 1 − 3/12 = 0.75, shift −2.01 × 10⁻⁵ eV. j = 3/2: bracket 0.5 − 0.25 = 0.25, shift −6.7 × 10⁻⁶ eV. j = 5/2: bracket 1/3 − 0.25 = 0.0833, shift −2.2 × 10⁻⁶ eV. Three levels, total spread 1.8 × 10⁻⁵ eV. Check ordering: smaller j, more negative shift, deeper binding. Same pattern as n = 2.

**Example 2 — term-by-term audit of 2S_1/2.** Relativistic: −1.47 × 10⁻⁴ eV, Topic 5. Darwin: +9.1 × 10⁻⁵ eV. Spin-orbit: 0. Total: −5.6 × 10⁻⁵ eV, matching the combined formula −5.66 × 10⁻⁵ eV. Audit 2P_1/2: relativistic −2.64 × 10⁻⁵, spin-orbit −3.02 × 10⁻⁵, Darwin 0. Total −5.66 × 10⁻⁵ eV. Different ingredients, same total. If your two routes disagree, the error is yours, not nature's. Auditing a combined formula against term-by-term sums is cheap insurance.

**Example 3 — hierarchy arithmetic.** A measurement resolves 1 MHz at optical frequencies near 5 × 10¹⁴ Hz. Relative resolution 2 × 10⁻⁹. Which layers can it see? Gross and fine, easily. Lamb shift 1058 MHz in a microwave transition, easily. Hyperfine 1420 MHz, easily. But a Lamb-scale shift riding on an optical line, 10⁹ Hz out of 5 × 10¹⁴, needs the full resolution and careful systematics. Stating resolution in Hz, not adjectives, decides what physics is visible.

## Calculation exercises

1. Use the combined formula for n = 4, j = 1/2, 3/2, 5/2, 7/2. List shifts in eV and the total spread.
2. Verify the combined formula for 3P_3/2 by summing relativistic and spin-orbit terms from Topic 5 formulas.
3. The 2P_3/2 to 2P_1/2 splitting is 4.53 × 10⁻⁵ eV. Express it in GHz and in nm at 656.3 nm.
4. Lamb shift 1058 MHz. Express in eV and as a fraction of the n = 2 fine splitting. Compare the fraction with α.
5. Hyperfine ground-state splitting is 1420 MHz. Express in eV and wavelength. Why is it called the 21 cm line?
6. How many m_j states does each n = 3 fine level hold? Sum them and compare with 2n² = 18 total states including spin.
7. A spectrometer has resolving power 20,000 at 656 nm. Can it separate components 0.016 nm apart? What resolving power is needed?
8. Order these by size and name the small parameter for each step: gross 13.6 eV, fine shift n = 2, Lamb shift, hyperfine splitting.

## Essay prompts

1. The l-cancellation in the combined formula signals a parent theory. Explain the logic: why is a simpler total evidence of deeper structure rather than coincidence?
2. Tell the Lamb shift story as a case study in how precise disagreement drives theory. What made 1058 MHz impossible to dismiss?
3. Atomic physics is organized as layers of perturbation. Describe the hierarchy and one engineering device that lives at each layer.

## Solutions

1. E_4 = −13.6/16 = −0.85 eV. Prefactor: −0.85 × 5.33 × 10⁻⁵/4 = −1.13 × 10⁻⁵ eV. Brackets: j = 1/2: 1 − 3/16 = 0.8125, shift −9.2 × 10⁻⁶ eV. j = 3/2: 0.5 − 0.1875 = 0.3125, shift −3.5 × 10⁻⁶ eV. j = 5/2: 1/3 − 0.1875 = 0.1458, shift −1.65 × 10⁻⁶ eV. j = 7/2: 0.25 − 0.1875 = 0.0625, shift −7.1 × 10⁻⁷ eV. Spread about 8.5 × 10⁻⁶ eV.
2. n = 3, l = 1: relativistic prefactor E_n²/(2 m c²) = 2.284/1,022,000 = 2.23 × 10⁻⁶ eV, bracket 12/1.5 − 3 = 5, term −1.12 × 10⁻⁵ eV. Spin-orbit: prefactor E_n²/(m c²) = 4.47 × 10⁻⁶ eV, bracket j(j+1) − l(l+1) − 3/4 = 3.75 − 2 − 0.75 = 1, factor n/[l(l+1/2)(l+1)] = 3/3 = 1, term +4.47 × 10⁻⁶ eV. Sum −6.7 × 10⁻⁶ eV, matching Example 1's j = 3/2 shift. Audit passed.
3. Frequency: 4.53 × 10⁻⁵/4.136 × 10⁻¹⁵ = 1.095 × 10¹⁰ Hz = 10.95 GHz. Wavelength: Δλ = λ² ΔE/(h c) = 656.3² × 4.53 × 10⁻⁵/1240 = 0.0157 nm.
4. 4.37 × 10⁻⁶ eV. Fraction of 4.53 × 10⁻⁵: 0.096. α = 0.0073, so the fraction is about 13α. Order α with a coefficient, as the text warned.
5. Energy: 1.420 × 10⁹ × 4.136 × 10⁻¹⁵ = 5.87 × 10⁻⁶ eV. Wavelength: c/f = 3.00 × 10⁸/1.420 × 10⁹ = 0.211 m = 21.1 cm. Hence the name. Radio telescopes map galactic hydrogen with it.
6. 2j + 1: j = 1/2 gives 2, j = 3/2 gives 4, j = 5/2 gives 6. But n = 3 has l = 0, 1, 2, giving j = 1/2 (from l = 0 and l = 1: two levels, 2 + 2 states), j = 3/2 (l = 1 and l = 2: 4 + 4), j = 5/2 (l = 2: 6). Total 4 + 8 + 6 = 18 = 2n². Counting states is a free consistency check; use it.
7. Resolvable Δλ = 656/20,000 = 0.033 nm. Components 0.016 nm apart blur together. Needed resolving power: 656/0.016 ≈ 41,000.
8. Gross 13.6 eV. Fine: 5.7 × 10⁻⁵ eV scale, down by α². Lamb: 4.4 × 10⁻⁶ eV, down by roughly α more, QED. Hyperfine: 5.9 × 10⁻⁶ eV, set by proton magnetic moment, ratio m_e/m_p ≈ 1/1836 entering. Each layer, its own parameter.

## Summary

Combined fine structure: E_fs¹ = (E_n α²/n)[1/(j + 1/2) − 3/(4n)], depending on n and j only. 2S_1/2 and 2P_1/2 degenerate, 2P_3/2 higher by 4.53 × 10⁻⁵ eV, 10.95 GHz. The Lamb shift, 1058 MHz, breaks that degeneracy and required QED. Gross, fine, Lamb, hyperfine form a hierarchy of perturbations, each with its small parameter.

**What you can now do:** compute fine levels for any n and j, audit them term by term, convert splittings between eV, GHz, and nm, and place any atomic effect in the hierarchy.

Forward link: Topic 7 turns on an electric field. Hydrogen's degeneracy makes its response linear in the field, unlike almost every other atom: the Stark effect.
