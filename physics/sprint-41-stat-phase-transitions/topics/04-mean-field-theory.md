# Topic 4 — Mean-Field Theory

Predicting a traffic jam from the average speed of all cars ignores the one slow truck that causes it. Mean-field theory makes the analogous move deliberately: replace the fluctuating neighbours of each spin by their average, solve the resulting simpler problem exactly, and accept the error in exchange for a theory you can compute with pencil and paper. It is the first approximation that produces a phase transition at all, it gives the Landau landscape of Topic 1 a microscopic justification, and its failures are so systematic that they teach where fluctuations matter. Every engineer should know this pattern: a mean-field estimate is a starting bid, graded by how strongly the parts actually fluctuate.

Take the Ising model of Topic 3. A given spin has z neighbours; the field it feels from them is J times the sum of neighbour spins. Mean-field replaces each neighbour spin by the average magnetisation m, so the spin feels an effective field energy h_eff = z J m + h, where h is any external field energy. A single spin in a fixed field energy h_eff has average value, from the Boltzmann weights of its two states,

$$m = tanh(h_eff/(k_B T)) = tanh((z J m + h)/(k_B T))$$

This is a **self-consistency equation**: m appears on both sides, because the average field depends on the average magnetisation it produces. We solve it graphically or by iteration: guess m, compute the right side, repeat until input equals output. The hyperbolic tangent tanh(x) = (exp(x) − exp(−x))/(exp(x) + exp(−x)) rises from −1 to +1, passing through 0 with slope 1 at the origin. At h = 0, m = 0 is always a solution. The question is whether nonzero solutions exist and whether they are stable.

Look at slopes at m = 0. The right side, as a function of m, has slope zJ/(k_B T) at the origin. If that slope is less than 1, the curve crosses the diagonal line (output = input) only at m = 0: disordered, and stable. If the slope exceeds 1, the curve crosses three times: m = 0 (now unstable — a small fluctuation grows) and two nonzero solutions ±m_0, the ordered states. The boundary is zJ/(k_B T_c) = 1, that is

$$k_B T_c = z J$$

the prediction already graded in Topic 3: 76% too high on the square lattice, 33% too high on the cubic, and qualitatively wrong in 1D. The direction of error is no accident. Mean-field replaces neighbours by their average, so it never sees a neighbourhood that has locally disordered; it overestimates how well the crowd holds each spin in line, hence overestimates T_c. The more neighbours (higher dimension), the better the average represents reality, and the smaller the error. In infinite dimensions mean-field is exact.

## Behaviour near T_c: exponents from an expansion

Near T_c, m is small, and we can expand tanh(x) ≈ x − x³/3. With h = 0 and T_c defined by k_B T_c = zJ, the self-consistency equation becomes m ≈ (T_c/T) m − (1/3)(T_c/T)³ m³. For a nonzero solution, divide by m and rearrange; keeping leading terms for T just below T_c gives

$$m² ≈ 3 (1 − T/T_c) = 3 |t|$$

so m is proportional to |t|^(1/2). The exponent β = 1/2 is the mean-field prediction. Real 3D systems have β ≈ 0.326; the 2D Ising model has β = 1/8. Mean-field makes m grow too slowly just below T_c in the sense of exponent — a smaller β means steeper initial rise. Similarly, above T_c a small field h induces m ≈ h/(k_B (T − T_c)) times a constant, so the **susceptibility** χ = ∂m/∂h diverges as 1/(T − T_c): exponent γ = 1, against the real 3D value 1.237. At T = T_c exactly, the equation gives m proportional to h^(1/3), exponent δ = 3 against real 4.79. The heat capacity shows a finite jump at T_c, no divergence: exponent α = 0 (jump), against real 0.11 (weak divergence). These four numbers — α = 0, β = 1/2, γ = 1, δ = 3 — are the mean-field (Landau) exponents. They are what you get from any theory that expands a free energy in powers of m and minimises, which is why Topic 1's polynomial and this topic agree: Landau theory is mean-field theory in thermodynamic clothing.

Why does the approximation fail near T_c even in 3D, where it is decent far away? Because near T_c fluctuations of m are not small corrections; correlated regions grow without bound (Topic 5), so a spin's neighbourhood genuinely differs from the global average over large patches. Mean-field assumes fluctuations away precisely where they dominate. Far from T_c — deep in the ordered phase or well above it — correlation regions are small, averages are representative, and mean-field estimates of m(T) and T_c are useful engineering approximations. The Ginzburg criterion, which we state without derivation, quantifies "near": mean-field fails inside a window |t| smaller than some material-dependent value, tiny for superconductors (which is why Landau theory works beautifully there) and large for fluids and magnets.

> **Misconception:** "Mean-field theory is wrong, so it is useless." It predicts the existence and symmetry of the transition, the shape of m(T), hysteresis loops in driven systems, and T_c to within tens of percent in 3D — often enough for design estimates. It is wrong in the critical exponents and in low dimensions. Knowing an approximation's error pattern is what makes it a tool rather than a trap.

> **Misconception:** "Iterating the self-consistency equation from m = 0 below T_c should find the ordered state." It finds m = 0 forever, because m = 0 is an exact solution; it is just unstable. Start from a nonzero guess, or add a tiny field, exactly as a real magnet needs a fluctuation or stray field to choose its direction. The mathematics mirrors the physics.

## Worked checks

**Check 1 — iteration below T_c.** Let T = 0.8 T_c, h = 0, so the equation is m = tanh(m/0.8) = tanh(1.25 m). Start m = 0.50: tanh(0.625) = 0.555. Next: tanh(1.25 × 0.555) = tanh(0.693) = 0.600. Next: tanh(0.750) = 0.635. Continuing, it converges near m = 0.71 (check: tanh(1.25 × 0.71) = tanh(0.888) = 0.710). So mean-field says 85.5% of spins up at 0.8 T_c. The expansion m² ≈ 3|t| would give m = sqrt(0.6) = 0.77, noticeably off, because |t| = 0.2 is not very small; the expansion is a near-T_c tool only. Limiting cases: T → 0 gives m → 1, T → T_c from below gives m → 0. Both correct qualitatively.

**Check 2 — susceptibility divergence.** Above T_c, small h: expand tanh for small argument, m ≈ (zJ m + h)/(k_B T). Solve: m (1 − T_c/T) = h/(k_B T), so m = h/(k_B (T − T_c)). At T = 1.01 T_c with h = 0.001 k_B T_c, m = 0.001/0.01 = 0.10. A field energy one-thousandth of k_B T_c produces 10% magnetisation. That amplification — response diverging as T approaches T_c — is real physics, measured in every ferromagnet, even though the exponent γ = 1 is only approximate. Units: h and k_B T are energies, m dimensionless. Consistent.

**Check 3 — grading T_c.** Cubic lattice, J = 3.19 × 10⁻²¹ J (the iron-flavoured value from Topic 3). Mean-field T_c = 6J/k_B = 6 × 3.19 × 10⁻²¹/1.381 × 10⁻²³ = 1386 K, against the 1043 K we started from. Overestimate by a third, exactly the pattern of Topic 3, exercise 8. If you used mean-field to choose a material that must stay magnetic at 1200 K, you would pick wrong. Use it for scoping, then correct.

Mean-field thinking extends far beyond magnets: epidemics (average contact rate), chemical kinetics in well-mixed reactors, laser threshold, traffic flow, opinion dynamics. In each case the move is identical — replace fluctuating local environment by its average, write self-consistency, find where the trivial solution loses stability. And the failure mode is identical: when correlations and clusters dominate (superspreaders, nucleation, jams), the average-field answer misleads. Recognising the pattern, and its domain, is the transferable skill.

## Calculation exercises

1. A square-lattice Ising model has J = 1.5 × 10⁻²¹ J. Find mean-field T_c and compare with the exact Onsager value.
2. Iterate m = tanh(1.25 m) starting from m = −0.50 for three steps. Where does it converge, and what does the sign mean physically?
3. At T = 1.2 T_c, the equation is m = tanh(m/1.2). Show by slope or iteration from m = 0.5 that only m = 0 survives.
4. Using m² ≈ 3|t|, find mean-field m at t = −0.001, −0.01, and −0.04. At which of these do you distrust the expansion, and why?
5. Above T_c, m = h/(k_B (T − T_c)). With T_c = 1000 K, h = 0.002 k_B T_c, find m at T = 1020 K and T = 1100 K.
6. At T = T_c, mean-field gives m proportional to h^(1/3); specifically m ≈ (3h/(k_B T_c))^(1/3). Find m for h = 0.001 k_B T_c and h = 0.008 k_B T_c. Check the ratio against the cube-root law.
7. A material must remain ordered at 800 K. Mean-field estimates its T_c as 950 K (3D system). Applying the typical 33% overestimate correction, what is the likely true T_c, and does the material pass?
8. The slope condition for ordering is zJ/(k_B T) above 1. For a chain (z = 2) at k_B T = 1.5 J, what does mean-field predict? What is the truth?

## Essay prompts

1. Explain self-consistency to a shopkeeper: the average field depends on the magnetisation, which depends on the field. Use a non-magnet example (a crowd deciding whether a market is "busy") and say where the analogy breaks.
2. Why does mean-field overestimate T_c rather than underestimate it? Answer in terms of what fluctuations do, and why the error shrinks as dimension increases.
3. Superconductors are described well by Landau (mean-field) theory almost up to T_c, while fluids are not. What property of the fluctuations could make the mean-field window tiny in one case and wide in the other? (Reason qualitatively; no derivation needed.)

## Solutions

1. Mean-field: T_c = 4J/k_B = 4 × 1.5 × 10⁻²¹/1.381 × 10⁻²³ = 435 K. Exact: 2.269 J/k_B = 246 K. Mean-field is 76% high, as before; the ratio is lattice geometry, independent of J.
2. tanh(−0.625) = −0.555; tanh(−0.693) = −0.600; tanh(−0.750) = −0.635; converging to m ≈ −0.71. The negative ordered state: majority down. Both signs are equally valid solutions; the starting guess, like a stray field, selects one.
3. Slope at origin: 1/1.2 = 0.833, less than 1, so only m = 0. Iteration: tanh(0.5/1.2) = tanh(0.417) = 0.394; tanh(0.328) = 0.317; shrinking toward 0. No ordered solution above T_c.
4. m = sqrt(3 × 0.001) = 0.055; sqrt(0.03) = 0.173; sqrt(0.12) = 0.346. The expansion assumed m small and |t| small; at |t| = 0.04, m = 0.35 is not very small and higher terms matter (compare Check 1, where |t| = 0.2 gave 0.77 against true mean-field 0.71). Trust the first two, treat the third as rough.
5. m = 0.002 T_c/(T − T_c). At 1020 K: 0.002 × 1000/20 = 0.10. At 1100 K: 0.002 × 1000/100 = 0.020. Five times farther from T_c, five times smaller response: the 1/(T − T_c) law.
6. h = 0.001 k_B T_c: m = (0.003)^(1/3) = 0.144. h = 0.008: m = (0.024)^(1/3) = 0.288. Field up by factor 8, m up by factor 2 = 8^(1/3). Cube-root response at T_c: even tiny fields produce substantial m, the flip side of diverging susceptibility.
7. Corrected T_c ≈ 950/1.33 = 714 K, below the 800 K requirement. The material likely fails; mean-field alone would have passed it. This is the practical cost of ignoring the known error direction.
8. zJ/(k_B T) = 2/1.5 = 1.33, above 1, so mean-field predicts order (T below its T_c = 2J/k_B). Truth: a 1D Ising chain has m = 0 at every nonzero temperature. Domain-wall entropy, invisible to mean-field, destroys the order.

## Summary

Mean-field theory replaces each spin's neighbours by the average m, giving the self-consistency equation m = tanh((zJ m + h)/(k_B T)). Nonzero solutions appear when zJ/(k_B T) exceeds 1, so k_B T_c = zJ — an overestimate, by 76% in 2D, 33% in 3D, and qualitatively wrong in 1D, because fluctuations that help destroy order are averaged away. Near T_c it predicts exponents α = 0, β = 1/2, γ = 1, δ = 3, the Landau values, all measurably different from real 3D values. You can now solve the self-consistency equation by iteration, derive T_c and β, and grade mean-field estimates. Forward: Topic 5 looks at what mean-field misses — fluctuations whose correlation length diverges at T_c.
