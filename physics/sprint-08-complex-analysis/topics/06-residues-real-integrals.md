# 6. Residues (Introduction) and Real Integrals

The integral ∫ from −∞ to ∞ of dx/(x² + 1) equals π. You can get that from arctangent, since Calculus II covered it. But ∫ cos x/(x² + 1) dx over the whole line has no elementary antiderivative, and real methods stall. Complex methods do not: close the contour in the upper half-plane, find one pole, read off one number called the residue, and the answer π/e falls out. This topic introduces residues at the level needed for such calculations — simple poles, the residue theorem, and the standard semicircle contour — without the full Laurent-series machinery.

## Laurent expansion and the residue

Near an isolated singularity z₀, an analytic-except-there function can be expanded in powers of (z − z₀), including negative powers:

f(z) = … + a₋₂/(z − z₀)² + a₋₁/(z − z₀) + a₀ + a₁(z − z₀) + …

This is a **Laurent series**. Integrate term by term around a small circle around z₀. From Topic 5, ∫_C (z − z₀)ⁿ dz = 0 for every integer n except n = −1, where it is 2πi. So the whole integral collapses to 2πi · a₋₁. The coefficient a₋₁ is called the **residue** of f at z₀, written Res(f, z₀). The residue is, by definition, the one coefficient that a loop integral can see.

The **residue theorem** generalizes Cauchy: if f is analytic inside and on a closed contour except for isolated singularities z₁, …, zₙ inside, then

∫_C f(z) dz = 2πi × (sum of residues at the enclosed singularities).

Cauchy's theorem is the case with no singularities. Cauchy's integral formula is the case f(z)/(z − z₀), whose residue at z₀ is f(z₀). One theorem now covers all of Topic 5.

## Computing residues at simple poles

Most practical singularities are **simple poles**: near z₀, f behaves like c/(z − z₀) with c ≠ 0, i.e. only the a₋₁ negative term is present. Then

Res(f, z₀) = limit of (z − z₀) f(z) as z → z₀.

If f(z) = p(z)/q(z) with q(z₀) = 0 and q′(z₀) ≠ 0, this becomes Res = p(z₀)/q′(z₀). Examples. f(z) = 1/(z² + 1) = 1/((z − i)(z + i)). At z = i: Res = 1/(2i) = −i/2, using q′ = 2z at z = i. At z = −i: Res = 1/(−2i) = i/2. Check with the limit method at z = i: (z − i)/((z − i)(z + i)) = 1/(z + i) → 1/(2i). Same. f(z) = e^z/(z − 1): Res at z = 1 is e¹ = e, matching Topic 5's integral 2πi e. f(z) = 1/z: Res at 0 is 1, matching ∫_C dz/z = 2πi.

Higher-order poles exist — 1/z² has a double pole at 0 with residue 0 (no 1/z term), consistent with ∫_C dz/z² = 0. For a double pole, Res = limit of d/dz[(z − z₀)² f(z)]. We will use simple poles almost exclusively; know that the general method exists.

> **Misconception:** "The residue is the value of the function at the pole." There is no value at a pole; the function blows up. The residue is a coefficient in the Laurent expansion — roughly, the strength of the 1/(z − z₀) part of the blow-up. Two functions can both blow up at z₀ with different residues, and the loop integral distinguishes them. Confusing residue with value leads to trying to evaluate 1/(z² + 1) at z = i and getting nonsense.

## Real integrals by closing the contour

Standard problem: ∫ from −∞ to ∞ of a rational function that decays fast enough. Strategy: integrate f(z) around a large semicircle in the upper half-plane — along the real axis from −R to R, then back along the arc. As R → ∞, the arc contribution vanishes if |f| decays faster than 1/R (ML estimate, Topic 5). The closed integral equals 2πi times residues in the upper half-plane. The real-axis part tends to the desired integral. Solve.

Worked example 1: ∫ from −∞ to ∞ of dx/(x² + 1). Poles at z = ±i; only z = i is in the upper half-plane. Res there is 1/(2i). Arc: |f| ≤ 1/(R² − 1) on |z| = R, length πR, bound πR/(R² − 1) → 0. So the integral = 2πi · 1/(2i) = π. Matches arctangent: [arctan x] from −∞ to ∞ = π/2 − (−π/2) = π. The method reproduces a known answer; now trust it where arctangent cannot go.

Worked example 2: ∫ from −∞ to ∞ of dx/(x² + 4). Poles at z = ±2i. Res at 2i: 1/(2z) at z = 2i is 1/(4i). Integral = 2πi/(4i) = π/2. Check by scaling: substitute x = 2u, integral = ∫ 2 du/(4u² + 4) = (1/2)∫ du/(u² + 1) = π/2. Correct. Then ∫ from 0 to ∞ of dx/(x² + 4) = π/4 by evenness. Note the pattern: wider denominator, smaller area, and the residue shrinks accordingly.

Worked example 3, the one real methods cannot do: ∫ from −∞ to ∞ of cos x/(x² + 1) dx. Write cos x = Re(e^(ix)) and consider f(z) = e^(iz)/(z² + 1). On the upper semicircle, z = x + iy with y ≥ 0, |e^(iz)| = e^(−y) ≤ 1 — decay, good. (In the lower half-plane e^(iz) explodes; that is why we close upward. For e^(−iz) we would close downward.) Pole in upper half-plane: z = i, Res = e^(i·i)/(2i) = e^(−1)/(2i). Closed integral = 2πi · e^(−1)/(2i) = π/e. The arc vanishes by ML: |f| ≤ 1/(R² − 1) there since |e^(iz)| ≤ 1. So ∫ e^(ix)/(x² + 1) dx = π/e, a real number, so its real part — our integral — is π/e ≈ 1.1557, and the imaginary part ∫ sin x/(x² + 1) dx = 0, as oddness demands. Sanity check magnitude: cos x ≤ 1, so the integral is less than ∫ dx/(x²+1) = π ≈ 3.14, and oscillation of cos reduces it further; 1.156 is plausible. Half-line: ∫ from 0 to ∞ of cos x/(x² + 1) dx = π/(2e) ≈ 0.578.

## Conditions and failure modes

Three checks before applying the method. First, decay: rational f must have denominator degree at least numerator degree + 2 for the arc to vanish (degree +1 sometimes works with more care). ∫ dx/(x² + 1) qualifies; ∫ x dx/(x² + 1) over the whole line is only conditionally defined and needs symmetric limits. Second, poles on the real axis: the contour must detour around them, contributing half-residues (principal value). This occurs in physics response functions, where the detour direction encodes causality — the iε prescription. We flag it, not develop it. Third, exponential factors: e^(iz) forces closing upward, e^(−iz) downward. Closing the wrong way makes the arc explode and the argument collapse. The sign in the exponent is a decision, not a detail.

Also note what the method does not need: an antiderivative. The integral is extracted from local data at poles plus decay at infinity. That is the deep trade complex analysis offers — global integral, local information.

## Why engineers should care

Residues compute inverse Laplace transforms (Topic 8's signals): the time response of a system is a sum over residues at its poles, each pole contributing an exponential mode e^(sₖt). Stability is the statement that all poles lie in the left half-plane, so modes decay. Filter design, control theory, and vibration analysis all run on pole locations and residues. The semicircle integral above is the same mathematics in its simplest dress.

## Exercises

1. Find Res of 1/(z² + 9) at z = 3i, and evaluate ∫ from −∞ to ∞ of dx/(x² + 9).
2. Find both residues of z/(z² + 1) and evaluate ∫ from −∞ to ∞ of x dx/(x² + 1) as a symmetric limit. Comment on decay.
3. Evaluate ∫_C e^(2z)/(z − i) dz around |z| = 2, using residues.
4. Evaluate ∫ from −∞ to ∞ of cos(2x)/(x² + 1) dx. (Adapt example 3; the pole contribution gains e^(−2).)
5. Find Res of 1/(z − 1)² at z = 1, and ∫_C dz/(z − 1)² around |z| = 2. Explain the possibly surprising answer.
6. Evaluate ∫ from −∞ to ∞ of dx/(x² + 2x + 2) by residues (poles at −1 ± i), then ∫ from 0 to ∞ of the same integrand by substituting u = x + 1 and using arctangent. Explain why the half-line value is not half the full-line value.
7. For f(z) = e^(−iz)/(z² + 1), which half-plane must the contour close in, and what is ∫ from −∞ to ∞ of e^(−ix)/(x² + 1) dx?
8. A system has transfer function 1/(s + 2) + 3/(s + 5). Its impulse response is a sum of exponentials with coefficients given by residues. Write the response h(t) for t ≥ 0. (Use: Res of e^(st)/(s + a) at s = −a is e^(−at).)

## Solutions

1. Res at 3i: 1/(2z) at z = 3i is 1/(6i). Integral = 2πi/(6i) = π/3 ≈ 1.047. Check scaling: x = 3u gives (1/3)π. Correct.
2. Res at i: z/(2z) at z = i is 1/2. Res at −i: also 1/2. Upper half-plane contributes 2πi · 1/2 = πi. But the integrand decays only like 1/x; the arc does not vanish by ML, and the real integral is improper. As a symmetric limit the integrand is odd, so the answer is 0; the πi is canceled by the arc contribution. Lesson: decay condition is not bureaucratic.
3. Res at z = i is e^(2i) = cos 2 + i sin 2 ≈ −0.416 + 0.909i. Integral = 2πi e^(2i).
4. f(z) = e^(2iz)/(z² + 1), Res at i: e^(−2)/(2i). Integral of e^(2ix)/(x²+1) = π e^(−2). Real part: ∫ cos(2x)/(x² + 1) dx = π/e² ≈ 0.425. Faster oscillation, smaller result than π/e. Plausible.
5. Laurent expansion is just 1/(z − 1)²; no 1/(z − 1) term, so Res = 0. Integral = 0. A pole does not guarantee a nonzero integral; only the 1/(z − z₀) coefficient counts. Also, 1/(z−1)² has antiderivative −1/(z−1), so closed integrals vanish directly.
6. Full line: poles at z = −1 ± i, upper Res = 1/(2i) (q′ = 2z + 2 at z = −1 + i gives 2i). Full-line integral = 2πi/(2i) = π. Half-line from 0: substitute u = x + 1, ∫ from 1 to ∞ of du/(u² + 1) = π/2 − π/4 = π/4. (Arctangent check: arctan ∞ − arctan 1 = π/2 − π/4.) So answer π/4 ≈ 0.785.
7. |e^(−iz)| = e^(y), decays for y < 0: close in the lower half-plane, traversed clockwise, giving −2πi times residues there. Pole at z = −i, Res = e^(−i·(−i))/(−2i) = e^(−1)/(−2i). Integral = −2πi · e^(−1)/(−2i) = π/e. Same value, as substituting x → −x in example 3 confirms.
8. h(t) = e^(−2t) + 3e^(−5t) for t ≥ 0. Coefficients 1 and 3 are the residues; decay rates 2 and 5 are the pole locations. Both poles in the left half-plane: stable, response dies out.

## Essay prompts

1. The residue method trades a global integral for local data at poles plus decay at infinity. Why is that trade possible for analytic functions but not for arbitrary real functions? What is being assumed?
2. Exercise 2 shows the method failing when decay is insufficient. Explain what goes wrong geometrically with the arc, and why "the formula gave πi" is not an answer.
3. Poles in the left half-plane mean stability; poles on the imaginary axis mean sustained oscillation; right half-plane means blow-up. Explain why, using e^(st) with s = σ + iω, and connect to a physical system you know.

## Summary

The residue at a simple pole is lim (z − z₀)f(z), or p(z₀)/q′(z₀) for p/q. Closed integral = 2πi × sum of enclosed residues. Real integrals over the line follow by closing a semicircle, checking arc decay, and summing upper-half-plane residues.

**What you can now do:** compute simple-pole residues; apply the residue theorem; evaluate ∫ dx/(x² + a²) and ∫ cos(kx)/(x² + 1) dx over the line; state the decay and closing-direction conditions.

**Forward link:** Topic 7 returns to phasors for waves in space and time; Topic 8 uses poles and residues language for circuits and signals, and Fourier analysis next sprint systematizes frequency content.
