# Topic 6 — Critical Exponents

Measure the magnetisation of a real ferromagnet just below T_c, plot log m against log |t|, and you get a straight line. Its slope is a number like 0.326 — not 1/2 as mean-field promised, not 1/3, not anything obviously rational. Measure a fluid's density difference below its critical point the same way and you get the same 0.326. These slopes are the **critical exponents**: pure numbers describing how quantities vanish or diverge as power laws at a continuous transition. They are among the most precisely measured and most theoretically revealing numbers in physics, because they depend on almost nothing about the material — Topic 7 — yet they are not the naive mean-field values. This topic defines the standard six, tabulates them, and shows the relations that reduce six numbers to two independent ones.

Definitions first, all at zero field unless stated, with t = (T − T_c)/T_c. The order parameter below T_c: m proportional to |t|^β. Susceptibility above (and below) T_c: χ proportional to |t|^(−γ). Heat capacity: C proportional to |t|^(−α); if α is negative this means a finite cusp rather than a divergence, and α = 0 can mean a jump (mean-field) or a logarithm (2D Ising), so α = 0 always needs a footnote. At T_c exactly, field response: m proportional to h^(1/δ). Correlation length: ξ proportional to |t|^(−ν), from Topic 5. Correlation function at T_c: correlations between spins distance r apart decay as 1/r^(d−2+η), where d is spatial dimension and η (eta) measures the deviation from the simplest decay. Greek letters are historical; learn the pairing by the quantity, not the letter: β for order parameter, γ for susceptibility, α for heat capacity, δ for critical isotherm, ν for correlation length, η for correlation decay.

| Exponent | Quantity | Mean-field | 2D Ising (exact) | 3D Ising (approx.) |
|---|---|---|---|---|
| α | heat capacity | 0 (jump) | 0 (log) | 0.110 |
| β | order parameter | 0.5 | 0.125 | 0.326 |
| γ | susceptibility | 1 | 1.75 | 1.237 |
| δ | m vs h at T_c | 3 | 15 | 4.79 |
| ν | correlation length | 0.5 | 1 | 0.630 |
| η | correlation decay | 0 | 0.25 | 0.036 |

Read the table by columns. Mean-field is one self-consistent set. The 2D Ising column is exact, from Onsager and later work: beautifully simple fractions, β = 1/8, γ = 7/4, δ = 15, ν = 1, η = 1/4. The 3D column comes from experiments, simulations, and renormalisation calculations agreeing to several digits; no exact solution exists. Notice the trend with dimension: as d increases toward 4, exponents approach mean-field values, and at d = 4 and above mean-field exponents are correct (with logarithmic corrections at exactly 4). Four is the **upper critical dimension** for Ising-like systems: above it, fluctuations are too weak to change the exponents. Below it, fluctuations renormalise every exponent away from mean-field. This dimensional trend is a clue Topic 8 explains.

## Scaling relations: six numbers, two independent

The exponents are not independent. Assuming the singular part of the free energy is a generalised homogeneous function — one scaling assumption — gives relations among them. The ones to know:

$$α + 2β + γ = 2 \qquad γ = β(δ − 1) \qquad γ = ν(2 − η) \qquad 2 − α = dν$$

The last is hyperscaling; it contains the dimension d explicitly and fails above the upper critical dimension, which is diagnostic. Check with 3D values: α + 2β + γ = 0.110 + 0.652 + 1.237 = 1.999. γ versus ν(2 − η) = 0.630 × 1.964 = 1.237. 2 − α = 1.890 and dν = 3 × 0.630 = 1.890. β(δ − 1) = 0.326 × 3.79 = 1.236. All consistent to the digits given. Mean-field also satisfies the first three relations (0 + 1 + 1 = 2; 0.5 × 2 = 1; 0.5 × 2 = 1) but hyperscaling gives 2 − 0 = 2 against dν = 0.5d, equal only at d = 4 — the upper critical dimension announcing itself algebraically. Practically, scaling relations let you measure two exponents well and predict the rest, and they provide a consistency audit: a data set violating them has a systematic error, usually a wrong T_c, because every exponent extraction is sensitive to the assumed T_c. Fitting T_c and exponents together, honestly, is the craft of this field.

Amplitudes are the non-universal partners of exponents. m = B |t|^β has an amplitude B that depends on material and units; ratios of amplitudes above and below T_c, however, are universal. Keep the distinction: exponents and amplitude ratios are universal; T_c, amplitudes themselves, and ξ_0 are material properties. Confusing the two categories is the standard beginner error, and Topic 7 builds on separating them.

Extracting an exponent from data is a log–log slope. If m doubles when |t| increases by factor 8, then 2 = 8^β, β = log 2/log 8 = 1/3. Real analysis must also handle corrections to scaling: farther from T_c, subleading terms bend the log–log line, so the fitted slope drifts with fitting window. Honest work reports the window. A claimed exponent without a stated |t| range is incomplete, the same way a claimed efficiency without stated temperatures is incomplete.

> **Misconception:** "Exponents like 0.326 are just curve-fitting numbers with no theory behind them." They are computed from renormalisation theory and simulation to high precision, satisfy scaling relations, and match experiment. A fit parameter that three independent methods agree on, and that predicts other quantities through scaling, is a physical constant of the universality class.

> **Misconception:** "β = 0.326 means magnetisation is small or weak." β controls only the shape of approach to zero near T_c. Deep below T_c, m approaches saturation regardless of β. A smaller β means m rises more steeply just below T_c, not that the magnet is weaker.

## Worked checks

**Check 1 — predicting an exponent.** A 3D Ising-like system has measured β = 0.326 and γ = 1.237. Predict α from α = 2 − 2β − γ = 2 − 0.652 − 1.237 = 0.111, matching the tabulated 0.110. Predict δ from δ = 1 + γ/β = 1 + 1.237/0.326 = 1 + 3.795 = 4.79. Two measurements, two predictions, both checkable.

**Check 2 — order parameter size.** m = 1.0 × |t|^0.326. At |t| = 0.001, m = 10^(−3 × 0.326) = 10^(−0.978) = 0.105. Mean-field β = 0.5 would give 10^(−1.5) = 0.0316. The real order parameter at the same reduced temperature is more than three times larger: it rises faster below T_c. At |t| = 0.1, real: 10^(−0.326) = 0.472; mean-field: 0.316. The discrepancy shrinks farther from T_c, where neither pure power law should be trusted anyway.

**Check 3 — slope from two points.** Measurements: m = 0.20 at |t| = 0.002 and m = 0.30 at |t| = 0.008. β = log(0.30/0.20)/log(0.008/0.002) = log(1.5)/log(4) = 0.405/1.386 = 0.292. Somewhat below 0.326; possible causes are corrections to scaling (window not close enough to T_c), amplitude drift, or a slightly wrong T_c. The method is right; the number carries the caveats.

Where exponents earn money: any design operating near a critical point — supercritical extraction, near-critical sensors, magnetic refrigeration using the magnetocaloric effect near T_c — needs response functions at the actual |t| of operation, and power laws with correct exponents extrapolate measurements reliably over decades in |t|. Using mean-field exponents for a 3D fluid misestimates susceptibility growth by the factor computed in Topic 5. Exponents are engineering data, not decoration.

## Calculation exercises

1. Using α + 2β + γ = 2, find α for the 2D Ising model (β = 0.125, γ = 1.75) and state what α = 0 means there.
2. Verify γ = ν(2 − η) for mean-field, 2D Ising, and 3D Ising values from the table.
3. Check hyperscaling 2 − α = dν for 2D Ising (d = 2) and for mean-field at d = 3 and d = 4. What do you conclude?
4. A system has m = 0.15 at |t| = 0.001 and m = 0.32 at |t| = 0.01. Estimate β from the slope. Is it closer to mean-field, 2D, or 3D Ising?
5. At T_c, m proportional to h^(1/δ) with δ = 4.79. By what factor does m grow when h increases by factor 100? Compare with mean-field δ = 3.
6. Susceptibility amplitude aside, χ proportional to |t|^(−γ). For a 2D Ising system (γ = 1.75), by what factor does χ grow as |t| goes from 0.01 to 0.0001? Compare with 3D (γ = 1.237).
7. Given ν = 0.630 and η = 0.036 for a 3D system, predict γ. Given also β = 0.326, predict δ. Compare with the table.
8. Heat capacity C proportional to |t|^(−α), α = 0.110. A measurement at |t| = 0.01 gives C = 5.0 units (singular part). Predict the singular part at |t| = 10⁻⁵.

## Essay prompts

1. Explain what a critical exponent is to a shopkeeper, using the log–log straight line and the idea of a slope that is the same for a magnet and a fluid. Why is a slope more universal than a temperature?
2. Scaling relations reduce six exponents to two independent ones. Why is that a strong test of the whole framework rather than a bookkeeping trick? What would a violation in clean data mean?
3. Mean-field exponents become correct at d = 4 and above. Reason qualitatively: why do fluctuations lose their power to change exponents in high dimension? Connect to neighbour count and self-averaging.

## Solutions

1. α = 2 − 2(0.125) − 1.75 = 2 − 0.25 − 1.75 = 0. In 2D Ising, α = 0 means heat capacity diverges logarithmically, C proportional to log(1/|t|), not a finite jump as in mean-field. Same exponent value, different behaviour; the footnote matters.
2. Mean-field: ν(2 − η) = 0.5 × 2 = 1 = γ. 2D: 1 × (2 − 0.25) = 1.75 = γ. 3D: 0.630 × 1.964 = 1.237 = γ. All satisfy the relation.
3. 2D Ising: 2 − 0 = 2 and dν = 2 × 1 = 2. Satisfied. Mean-field d = 3: 2 − 0 = 2 against 3 × 0.5 = 1.5. Violated. Mean-field d = 4: 2 against 4 × 0.5 = 2. Satisfied. Hyperscaling with mean-field exponents holds only at d = 4, marking the upper critical dimension where mean-field becomes correct.
4. β = log(0.32/0.15)/log(10) = log(2.133) = 0.329. Essentially the 3D Ising value 0.326, far from mean-field 0.5 and 2D 0.125.
5. Factor = 100^(1/4.79) = 10^(2/4.79) = 10^0.418 = 2.62. Mean-field: 100^(1/3) = 4.64. Real m responds less to field at T_c than mean-field predicts, because fluctuations already partially align patches and the incremental effect saturates sooner.
6. 2D: factor = (100)^1.75 = 10^3.5 = 3162. 3D: 100^1.237 = 10^2.474 = 298. Susceptibility diverges far more violently in 2D, again reflecting stronger fluctuations in lower dimension.
7. γ = 0.630 × (2 − 0.036) = 0.630 × 1.964 = 1.237. δ = 1 + γ/β = 1 + 1.237/0.326 = 4.79. Both match the table, as they must if the table is internally consistent.
8. Ratio = (10⁻⁵/0.01)^(−0.110) = (10⁻³)^(−0.110) = 10^0.33 = 2.14. Singular part at |t| = 10⁻⁵ is about 10.7 units. A thousandfold closer to T_c, barely double the singular heat capacity: α is small.

## Summary

Critical exponents describe power-law vanishing and divergence at a continuous transition: m ~ |t|^β, χ ~ |t|^(−γ), C ~ |t|^(−α), m ~ h^(1/δ) at T_c, ξ ~ |t|^(−ν), correlations ~ 1/r^(d−2+η) at T_c. Mean-field values (0, 1/2, 1, 3, 1/2, 0) differ from exact 2D Ising values and from 3D Ising values (α ≈ 0.110, β ≈ 0.326, γ ≈ 1.237, δ ≈ 4.79, ν ≈ 0.630, η ≈ 0.036); mean-field becomes correct at dimension 4 and above. Scaling relations α + 2β + γ = 2, γ = β(δ − 1), γ = ν(2 − η), and 2 − α = dν leave only two independent exponents. You can now define, extract, and cross-check exponents. Forward: Topic 7 explains why unrelated materials share these numbers — universality classes.
