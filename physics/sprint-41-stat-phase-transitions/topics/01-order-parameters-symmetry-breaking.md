# Topic 1 — Order Parameters and Symmetry Breaking

Take a bar of iron and heat it until it glows. Above about 1043 K (770 °C) it stops being a permanent magnet: a compass needle near it feels no steady pull from the bar itself. Cool it back down in the Earth's weak field and magnetisation returns, pointing one way rather than the opposite way. Nothing in the atoms changed species. The iron atoms were there all along, each with a magnetic moment. What changed is whether those moments point together. This sprint is about how a crowd of simple parts can, at a sharp temperature, switch from no collective direction to a definite one — and why the same mathematics describes boiling water, superconductors, and alloys.

We need one number that says "how ordered". That number is the **order parameter**. For a magnet it is the magnetisation per atom, or its dimensionless version. Suppose N atomic moments each point either up (+1) or down (−1) along one axis — a simplification we make exact in Topic 3. Define

$$m = (N_up − N_down)/N$$

If all point up, m = +1. All down, m = −1. Half and half, m = 0. The order parameter is zero in the disordered phase and nonzero in the ordered phase. That is the whole definition, and it is deliberately minimal: an order parameter is a measurable quantity that is zero (by symmetry) in one phase and nonzero in the other, so its behaviour locates and classifies the transition.

Other systems need other order parameters. For liquid–gas, use the density difference: m proportional to (ρ_liquid − ρ_gas), or for a single fluid near its critical point, ρ − ρ_c, the deviation of density from the critical density. For a crystal freezing from a liquid, the order parameter measures the strength of the periodic density pattern — how strongly atoms sit on a regular lattice rather than anywhere. For a superconductor it is a complex number whose magnitude measures the density of the superconducting condensate and whose phase controls electric current. For a binary alloy of copper and zinc, it is the difference in occupancy between two sublattices. The physics differs; the bookkeeping is the same. First question in any phase-transition problem: what is the order parameter, and what symmetry does it break?

## Symmetry, and how a phase breaks it

A **symmetry** of a system is a change you can make that leaves the rules — the energy, the equations — unchanged. For our up/down magnet with no external field, flipping every moment, up to down and down to up, changes nothing in the energy: neighbours that agreed still agree. The rules are symmetric under m to −m. Above the **critical temperature** T_c (also called the Curie temperature for a magnet), the state respects that symmetry: on average m = 0, and a snapshot with m = +0.02 is as likely as one with m = −0.02. Below T_c the state does not respect it. The magnet picks m = +0.6 or m = −0.6 (say), and stays there. The equations never preferred a sign; the realised state does. That is **spontaneous symmetry breaking**: the laws keep the symmetry, the lowest-free-energy state does not.

"Spontaneous" does not mean uncaused or magical. Cool a real bar and stray fields, stresses, and the first random fluctuation that grows will select the sign. The point is that the selection is not written into the microscopic rules. Two identical bars cooled identically can end with opposite magnetisation, and both are equally correct ground states. There are two (or more) ordered states related by the symmetry, and the system must choose one. A pencil balanced exactly on its tip is the mechanical picture: the setup is rotationally symmetric, the fallen pencil points somewhere definite. The picture is imperfect — a pencil falls because of instability, a magnet orders because free energy is minimised — but the symmetry logic is identical.

Note the distinction between the symmetry of the rules and the symmetry of the state, because confusing them produces most beginner errors here. Also note that an external field destroys the phenomenon in a specific way: apply a field favouring up, and m is never exactly zero at any temperature, there is no sharp choice, and the transition is smeared into a smooth crossover. Symmetry breaking requires the symmetric situation: no field, or field exactly zero. This is why experiments near a critical point fight to shield stray fields, and why the theory always states "at zero field" when it claims a sharp transition.

## Free energy as a landscape in m

At fixed temperature and volume, equilibrium minimises the Helmholtz free energy F = U − TS. Think of F as a function of the order parameter, F(m), at each temperature: a landscape, and the system sits in its lowest valley. This is the Landau picture, named for Lev Landau, and it organises the whole sprint. Above T_c, F(m) is a single bowl with minimum at m = 0. Below T_c, the bottom of the bowl rises into a hill and two valleys appear at m = ±m_0. The system rolls into one valley. The transition is the temperature at which the single valley splits into two.

Symmetry dictates the shape. With no field, F(m) must equal F(−m), so only even powers of m appear. Near T_c, where m is small, keep two terms:

$$F(m) = F_0 + A t m² + B m⁴$$

Here t = (T − T_c)/T_c is the **reduced temperature**, dimensionless, zero at the transition, negative below it. A and B are positive constants (B must be positive, or F would plunge to −infinity at large m, which is nonsense). This two-term polynomial is not derived from atoms; it is the simplest function consistent with the symmetry. Its power is that it already predicts the qualitative behaviour, and, as Topic 4 shows, quantitative exponents — some right, some wrong in an instructive way.

Minimise: dF/dm = 2A t m + 4B m³ = 0, so either m = 0 or m² = −A t/(2B). If t is positive (T above T_c), the second option gives m² negative, impossible, so only m = 0 survives: disordered. If t is negative, m = ±sqrt(−A t/(2B)) are real, and checking the second derivative shows m = 0 is now a maximum — unstable — while the two nonzero solutions are the minima. The order parameter grows continuously from zero as T drops below T_c, like the square root of the distance below T_c. No jump, no latent heat in this picture. Topic 2 contrasts this with transitions that do jump.

> **Misconception:** "Symmetry breaking means the laws of physics change below T_c." No. The microscopic rules, including the up/down symmetry at zero field, are identical above and below. What changes is which state minimises free energy. If the laws changed, the two magnetisation directions would not be exactly equivalent, and they are.

> **Misconception:** "The order parameter is just any quantity that changes at the transition." Heat capacity changes too, but it is nonzero on both sides and does not distinguish the symmetry of the phases. An order parameter must be forced to zero by symmetry in the disordered phase. That constraint is what makes it diagnostic rather than merely descriptive.

## Worked checks

**Check 1 — reading m from counts.** A sample of 1000 moments has 700 up and 300 down. m = (700 − 300)/1000 = 0.40. Check the limits: 1000 up gives m = 1, 500/500 gives 0, as required. Note m is dimensionless and bounded between −1 and +1; an answer outside that range is automatically wrong.

**Check 2 — Landau minimum.** Take A = 2, B = 1 in some energy units, and t = −0.08 (8% below T_c in reduced terms). Then m² = −(2)(−0.08)/(2 × 1) = 0.08, so m = ±0.283. At t = +0.08 the formula gives m² = −0.08, no real solution, so m = 0. Same |t|, opposite conclusions — that asymmetry between above and below is the transition. Sanity check on size: m is well under 1, consistent with the small-m expansion being used near T_c, not far below it where m saturates near 1 and the polynomial fails.

**Check 3 — reduced temperature.** Iron: T_c = 1043 K. At T = 1000 K, t = (1000 − 1043)/1043 = −0.041. At T = 1100 K, t = +0.055. Working in t instead of T strips out the material scale: t = −0.04 means the same fractional distance below the transition for iron, for water's critical point, or for a superconductor, and Topics 6 and 7 show that behaviour expressed in t is often universal even when T_c itself is not.

Practical reading: whenever a material "suddenly" acquires a direction, a pattern, or a distinction that was absent before — magnetisation, crystal lattice, two separated fluids, a superconducting phase — ask for the order parameter and the broken symmetry. That pair of answers tells you which theoretical machinery applies, before any detailed chemistry.

## Calculation exercises

1. A sample has N = 5000 moments, 3250 up. Find m. How many must flip to bring m to zero?
2. A magnet has m = −0.25 with N = 2000 moments. Find N_up and N_down.
3. For iron, T_c = 1043 K. Compute t at T = 1043 K, 990 K, and 1150 K.
4. Carbon dioxide has critical temperature 304.1 K. A sample is at 301.0 K. Compute t. Is it above or below the critical point?
5. Landau free energy F = F_0 + A t m² + B m⁴ with A = 3, B = 2. Find the equilibrium m at t = −0.06 and at t = +0.06.
6. With the same A and B, how far below T_c (what t) must the system be for |m| to reach 0.30?
7. Show from dF/dm = 0 that if B were negative and no higher term existed, F would be unbounded below as |m| grows. Why does that disqualify the model rather than predict infinite magnetisation?
8. A liquid–gas system near its critical point has ρ_c = 0.47 g/cm³. Liquid density is 0.62 and gas density 0.32 g/cm³ at some temperature below T_c. Compute the density-difference order parameter ρ_liquid − ρ_gas, and each phase's deviation from ρ_c. What symmetry-like feature do you notice?

## Essay prompts

1. Explain to a shopkeeper, without equations, how a magnet can "choose" a direction when nothing in its atoms prefers that direction. Where does the choice come from, and why could an identical magnet choose the opposite?
2. A small external field is applied to a magnet near T_c. Explain why the sharp transition disappears, using the free-energy landscape: which term does the field add, and what does it do to the two valleys?
3. "The order parameter for freezing is just the density, since ice and water have different densities." Attack or defend. What does density fail to capture about what a crystal has that a liquid does not?

## Solutions

1. N_down = 1750, m = (3250 − 1750)/5000 = 0.30. To reach m = 0 need 2500 up, so 750 moments flip from up to down. Check: each flip changes N_up − N_down by 2, and 750 × 2 = 1500, exactly the initial difference.
2. N_up − N_down = −500 and N_up + N_down = 2000. Adding: 2 N_up = 1500, N_up = 750, N_down = 1250.
3. t = 0 at T_c. At 990 K: (990 − 1043)/1043 = −0.051. At 1150 K: (1150 − 1043)/1043 = +0.103.
4. t = (301.0 − 304.1)/304.1 = −0.0102. Below the critical point, so liquid and gas can coexist as distinct phases with different densities.
5. m² = −A t/(2B) = −3 × (−0.06)/4 = 0.045, m = ±0.212 at t = −0.06. At t = +0.06, m² would be negative; only m = 0 is physical.
6. m² = 0.09 = −3t/4, so t = −0.12. Twelve percent below T_c in reduced temperature. Note m = 0.30 is still small enough that the expansion is not obviously absurd, but it is being stretched.
7. With B negative, the term B m⁴ dominates at large |m| and drives F to −infinity; the model then has no equilibrium at all. Real magnets saturate at |m| = 1 because m is bounded by construction. The polynomial is a local approximation near m = 0, valid only where higher terms or the bound keep it sane. A model predicting runaway is telling you it has left its domain, not that nature runs away.
8. ρ_liquid − ρ_gas = 0.30 g/cm³. Deviations: liquid +0.15, gas −0.15 g/cm³. The two phases sit roughly symmetrically around ρ_c, like m = ±m_0 around zero — the first hint that liquid–gas and magnet belong to the same family (Topic 7 makes this precise). Real fluids are not exactly symmetric; the symmetry is approximate and emerges near the critical point.

## Summary

An order parameter is zero by symmetry in the disordered phase and nonzero in the ordered phase: magnetisation m for a magnet, density difference for liquid–gas, pattern strength for a crystal. Spontaneous symmetry breaking means the rules keep a symmetry that the equilibrium state does not; the system chooses one of several equivalent ordered states. The Landau landscape F(m) = F_0 + A t m² + B m⁴ captures this: one valley at m = 0 above T_c, two valleys at m = ±sqrt(−A t/(2B)) below. You can now identify order parameters, compute m and reduced temperature t, and minimise a Landau free energy. Forward: Topic 2 separates transitions where the order parameter grows continuously from those where it jumps, with latent heat and hysteresis.
