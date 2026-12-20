# Topic 6 — The Ideal Gas from the Partition Function

A tyre pressure gauge, a weather balloon, a vacuum chamber: all rely on pV = NkT, a law found empirically long before atoms were accepted. This topic derives it — plus internal energy, entropy, and chemical potential — from one partition function. The derivation also forces the 1/N! factor for identical particles and produces the Sackur–Tetrode entropy, the first absolute entropy ever computed from microscopic theory and confirmed by experiment. If the machinery of this sprint works anywhere, it must work here, with numbers that match a gas cylinder.

## Single particle: z = V/λ³

One classical particle of mass m in a box of volume V, energy p²/(2m) with momentum p. The classical partition sum is an integral over position and momentum, divided by h³ to make it dimensionless (one quantum state per cell of volume h³ in phase space):

z = (1/h³) ∫d³x ∫d³p exp(−βp²/2m) = V (2πmkT)^(3/2)/h³ = V/λ³,

where the **thermal de Broglie wavelength** is λ = h/√(2πmkT). The position integral gives V: the particle can be anywhere. The momentum integral is Gaussian and gives the temperature factor. λ is the quantum length scale of the particle at temperature T: roughly, the size of the wavepacket a thermal particle occupies. For N₂ at 300 K, λ = 1.9 × 10⁻¹¹ m = 0.019 nm, far smaller than the mean spacing between molecules at atmospheric pressure, n^(−1/3) ≈ 3.4 nm with n = 2.5 × 10²⁵ m⁻³. The dimensionless ratio nλ³ ≈ 1.7 × 10⁻⁷ measures how classical the gas is: when nλ³ is far below 1, wavepackets do not overlap and classical statistics works; when it approaches 1 — cold, dense, or light particles, such as electrons in a metal or helium near condensation — quantum statistics takes over (next sprint). Check nλ³ before trusting any classical gas formula.

## N particles and the 1/N! factor

N non-interacting identical particles: Z_N = z^N/N! = (1/N!)(V/λ³)^N. The N! is not a fudge. Permuting identical particles does not produce a new microstate, and the phase-space integral counts each arrangement N! times; dividing removes the overcount. Without it, entropy gains a spurious N ln N term, fails to be extensive, and predicts entropy creation when two identical gases mix at the same T and p — the Gibbs paradox. With it, using Stirling's approximation ln N! ≈ N ln N − N,

ln Z_N = N ln(V/(Nλ³)) + N.

Everything follows. Free energy F = −NkT[ln(V/(Nλ³)) + 1]. Pressure p = kT ∂ln Z/∂V = NkT/V: the ideal-gas law, with no reference to collisions. Internal energy U = kT²∂ln Z/∂T: λ ∝ T^(−1/2), so −3N ln λ contributes (3/2)N ln T, giving U = (3/2)NkT and C_V = (3/2)Nk — equipartition for three translational quadratic terms, now derived. Entropy S = (U − F)/T gives the **Sackur–Tetrode equation**,

S = Nk[ln(V/(Nλ³)) + 5/2].

Chemical potential μ = (∂F/∂N)_{T,V} = kT ln(nλ³), where n = N/V. Since nλ³ is far below 1 classically, μ is negative and large in magnitude: for N₂ at 300 K and 1 atm, μ = kT ln(1.7 × 10⁻⁷) = −15.6kT = −0.40 eV per molecule. Adding a molecule to the gas lowers F because the new particle gains access to a large volume of mostly empty phase space. Topic 8 builds on μ.

Note what the model omits: interactions (real gases deviate at high pressure, van der Waals corrections), internal structure (rotation and vibration add to z and to C_V, Topic 5), and quantum statistics. The partition-function route shows exactly where each correction enters: modify z or the counting, redifferentiate. That modularity is the engineering value of the method.

## Checking against reality

Sackur–Tetrode for one mole of N₂ at 300 K, 1 atm: V/N = 1/n = 4.0 × 10⁻²⁶ m³, λ³ = 6.9 × 10⁻³³ m³, ratio V/(Nλ³) = 5.8 × 10⁶, ln = 15.6. S = R(15.6 + 2.5) = 8.314 × 18.1 = 150 J/(mol·K). Measured standard molar entropy of N₂ gas is about 192 J/(mol·K) at 298 K; the difference is rotation, which this translational calculation omits and which adds roughly R ln(T/θ_rot) with θ_rot ≈ 2.9 K, about 42 J/(mol·K). 150 + 42 = 192. The agreement, from h, m, and counting alone, was historic evidence that atoms and quantum cells h³ are real. Absolute entropy is not measurable by calorimetry alone without the third law; here theory supplies it directly.

Extensivity check: double N and V at fixed T. ln Z = N ln(V/(Nλ³)) + N doubles because V/N is unchanged. F, S, U double; p, T, μ unchanged. Without 1/N!, ln Z would gain an extra 2N ln 2 on doubling and S would not scale — a macroscopic absurdity from a microscopic counting error. Whenever a formula for S contains ln V without ln(V/N) beside it, suspect a missing N!.

> **Misconception:** "The 1/N! is an ad hoc patch to fix the Gibbs paradox." It is correct counting of identical-particle microstates, forced by quantum mechanics even in the classical limit. The paradox was the symptom; overcounting was the disease.

> **Misconception:** "Ideal-gas formulas fail only at high pressure." They also fail at low T or for light particles when nλ³ approaches 1, even at low pressure: cold helium, conduction electrons, neutron stars. The control parameter is nλ³, not pressure alone.

## Worked checks

**Check 1 — pressure and energy.** One mole at 300 K in 24.6 L: p = RT/V = 8.314 × 300/0.0246 = 1.01 × 10⁵ Pa, one atmosphere. U = (3/2)RT = 3740 J. Heating at constant V by 100 K needs ΔU = (3/2)R × 100 = 1250 J. Units and magnitudes match every gas table.

**Check 2 — λ and classicality for hydrogen.** H₂ mass 3.34 × 10⁻²⁷ kg at 300 K: λ = 7.1 × 10⁻¹¹ m. At 1 atm nλ³ = 2.5 × 10²⁵ × 3.6 × 10⁻³¹ = 9 × 10⁻⁶, still far below 1. Even the lightest molecule is classical at room conditions; quantum degeneracy needs far colder or denser matter. Electrons in copper, by contrast, have n ≈ 8.5 × 10²⁸ m⁻³ and λ at 300 K about 4 × 10⁻⁹ m, giving nλ³ of order 10³: deeply quantum, which is why electron heat capacity in metals is tiny (next sprint).

**Check 3 — entropy of expansion.** One mole expands isothermally from V to 2V. Sackur–Tetrode: ΔS = R ln 2 = 5.76 J/K, matching the classical ΔS = ∫dQ_rev/T = R ln 2 from earlier sprints. Free expansion into vacuum produces the same ΔS with Q = 0: entropy is a state function, and Z knows the end states, not the path. The microscopic reading: each molecule's accessible volume doubled, microstates multiplied by 2^N, ΔS = k ln 2^N = Nk ln 2. Counting and calorimetry agree.

## Calculation exercises

1. Compute λ for helium (m = 6.65 × 10⁻²⁷ kg) at 300 K and at 4 K. At 4 K and n = 10²⁷ m⁻³, compute nλ³ and judge classicality.
2. Using Z_N, derive p and U by differentiation, stating each step. Where does the factor 3/2 come from?
3. One mole of ideal gas at 300 K: compute μ in eV per molecule and in kJ per mole, given nλ³ = 1.7 × 10⁻⁷. (1 eV per particle = 96.5 kJ/mol.)
4. Two identical gas samples, each N, V, T, are combined into 2N, 2V at the same T. Using Sackur–Tetrode, show ΔS = 0. What would omitting 1/N! predict?
5. Argon (m = 6.63 × 10⁻²⁶ kg) at 300 K, 1 atm. Estimate λ, then S per mole from Sackur–Tetrode. Measured value is about 155 J/(mol·K); comment.
6. A gas is compressed isothermally to 1/10 its volume, one mole at 300 K. Compute ΔF, ΔS, and the minimum work input.
7. At what temperature does nλ³ = 1 for N₂ at n = 2.5 × 10²⁵ m⁻³, given λ = 1.9 × 10⁻¹¹ m at 300 K and λ ∝ T^(−1/2)? Comment on whether the gas would still be a gas there.
8. Internal rotation adds a factor z_rot = T/θ_rot to the single-particle z. How do U, C_V, and S change per mole? Evaluate the C_V addition.

## Essay prompts

1. Explain the Gibbs paradox to a shopkeeper: why mixing two identical gases creates no entropy, while mixing two different gases does, and what counting mistake creates the paradox.
2. "pV = NkT was derived without mentioning collisions or walls being hit." Is the pressure then explained or merely reproduced? Argue using what ∂ln Z/∂V means physically.
3. Sackur–Tetrode gives absolute entropy from h and m. Why was this a strong test of microscopic theory, and what would a mismatch have implied?

## Solutions

1. λ(300 K) = 5.0 × 10⁻¹¹ m. λ ∝ T^(−1/2), so λ(4 K) = 5.0 × 10⁻¹¹ × √(300/4) = 5.0 × 10⁻¹¹ × 8.66 = 4.4 × 10⁻¹⁰ m. nλ³ = 10²⁷ × 8.4 × 10⁻²⁹ = 0.084. Approaching quantum regime; classical formulas are becoming unreliable, as expected for liquid-helium conditions.
2. ln Z_N = N ln V − 3N ln λ − ln N!, λ ∝ T^(−1/2) so −3N ln λ = (3/2)N ln T + const. p = kT ∂ln Z/∂V = NkT/V. U = kT² ∂ln Z/∂T = kT² × (3N/2T) = (3/2)NkT. The 3/2 is three momentum dimensions each contributing (1/2)NkT.
3. μ = kT ln(1.7 × 10⁻⁷) = −15.6kT = −15.6 × 0.0259 = −0.40 eV per molecule. Per mole: −0.40 × 96.5 = −39 kJ/mol.
4. S(N, V) = Nk[ln(V/(Nλ³)) + 5/2]. S(2N, 2V) = 2Nk[ln(2V/(2Nλ³)) + 5/2] = 2S(N, V), so ΔS = 0. Without 1/N!, S would contain Nk ln V, giving ΔS = 2Nk ln 2, spurious entropy from mixing a gas with itself.
5. λ = h/√(2πmkT): scaling from N₂ by √(4.65/6.63) gives λ ≈ 1.6 × 10⁻¹¹ m. V/(Nλ³) = 4.0 × 10⁻²⁶/4.1 × 10⁻³³ ≈ 9.8 × 10⁶, ln = 16.1. S = R(16.1 + 2.5) = 155 J/(mol·K). Matches measurement; argon is monatomic, so no rotational term is missing. 
6. ΔF = −RT ln(V₂/V₁) with sign care: F = −RT[ln(V/(Nλ³)) + 1], so ΔF = −RT ln(0.1) = +RT ln 10 = 8.314 × 300 × 2.303 = 5740 J. ΔS = R ln 0.1 = −19.1 J/K. Minimum work input 5740 J, rejected as heat to the reservoir in reversible compression.
7. Need λ³ = 1/n, λ = n^(−1/3) = 3.4 × 10⁻⁹ m, a factor 179 above the 300 K value. T falls by 179² = 32,000, to about 0.009 K. Nitrogen liquefies at 77 K and freezes long before; interactions intervene first. Classical statistics fails for N₂ gas in practice through condensation, not degeneracy.
8. ln Z gains N ln(T/θ_rot). U gains kT² × N/T = NkT, so C_V gains Nk, per mole R = 8.3 J/(mol·K): two rotational quadratic terms. S gains Nk[ln(T/θ_rot) + 1]. This is the missing piece in Check-style entropy comparisons for diatomic gases.

## Summary

One particle: z = V/λ³ with λ = h/√(2πmkT); N identical particles: Z_N = z^N/N!. Differentiation gives pV = NkT, U = (3/2)NkT, Sackur–Tetrode entropy S = Nk[ln(V/(Nλ³)) + 5/2], and μ = kT ln(nλ³). The ratio nλ³ controls classical validity, and 1/N! is correct identical-particle counting that keeps entropy extensive. You can now derive the ideal gas from Z, test classicality, and compute absolute entropies. Forward: Topic 7 opens the system to particle exchange — the grand canonical ensemble — where μ becomes a control variable like T.
