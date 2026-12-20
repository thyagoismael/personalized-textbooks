# Topic 7 — Total Angular Momentum, Term Symbols, and Selection Rules

Sodium vapour lamps glow yellow because one transition dominates: 3p to 3s, near 589 nm. Look closely and the yellow line is a doublet, two lines at 589.0 nm and 589.6 nm. That small split is spin-orbit coupling separating j = 3/2 from j = 1/2. This topic gives the labelling system for atomic states and the rules deciding which transitions shine.

## Coupling schemes

An atom has orbital angular momenta of electrons combining to total L, spins combining to total S, then L and S combining to total J. This is **LS coupling**, also called Russell-Saunders coupling, good for light atoms where electrostatic interactions dominate spin-orbit. Heavy atoms shift toward jj coupling, each electron's l and s combining first. The total J and its component M_J remain good quantum numbers in both schemes for an isolated atom, because rotational symmetry conserves total angular momentum.

Quantum numbers summary:
- L: total orbital, integer, magnitude √(L(L+1)) h/(2π)
- S: total spin, integer or half-integer depending on electron count
- J: total, from |L−S| to L+S
- M_J: component, −J to +J, 2J+1 values

In zero magnetic field, states differing only in M_J have same energy: **degeneracy** 2J+1. A magnetic field lifts it, Zeeman splitting into 2J+1 sublevels, generalising Topic 5. Rotational symmetry guarantees degeneracy; field breaks symmetry by choosing a direction.

## Term symbols

A **term symbol** compresses L, S, J into notation:

$$ ^{2S+1}L_J $$

written in plain text as, for example, 3P_1 or 2S_1/2. The letter encodes L: S for 0, P for 1, D for 2, F for 3, then G, H. Superscript 2S+1 is **multiplicity**: 1 singlet, 2 doublet, 3 triplet. Subscript is J.

Examples. Hydrogen ground state: one electron, l = 0, s = 1/2, so L = 0, S = 1/2, J = 1/2. Term: 2S_1/2. Sodium ground state, valence 3s electron outside closed shells: also 2S_1/2. Sodium 3p: L = 1, S = 1/2, J = 1/2 or 3/2: terms 2P_1/2 and 2P_3/2. Their energy difference gives the 0.6 nm doublet split. Helium ground state: L = 0, S = 0, J = 0: 1S_0. Helium triplet excited: 3S_1 or 3P_J family, orthohelium from Topic 6.

Carbon ground term from Topic 6 exercise: L = 1, S = 1, J = 0, 1, 2 possible, ground J = 0 by Hund's third rule for less-than-half-filled shell. Term 3P_0. Degeneracy 2J+1 = 1. Fine-structure partners 3P_1 and 3P_2 lie slightly higher.

**Hund's rules** predict ground term: maximise S first, then maximise L consistent with that, then J = |L−S| for shell less than half full, J = L+S for more than half full. Physical basis: exchange symmetry, Topic 6, favours high S; orbital arrangements reducing repulsion favour high L. Rules are empirical summaries of electrostatic physics, reliable for ground terms of light atoms, not laws of nature.

Closed shells contribute L = 0, S = 0, J = 0. Only valence electrons matter for term symbol. That simplification is why sodium behaves like hydrogen with different energies: one valence electron outside closed core.

## Selection rules

Not every pair of levels connects by emitting a photon. **Selection rules** for electric dipole transitions, the dominant kind:
- ΔL = ±1, parity changes
- ΔS = 0, spin multiplicity unchanged
- ΔJ = 0, ±1, but not J = 0 to J = 0
- ΔM_J = 0, ±1, depending on polarisation

Parity: state parity is (−1) raised to sum of electron l values. Electric dipole photon carries odd parity and one unit angular momentum, so atom parity flips and J changes by at most one. Conservation laws, not bureaucratic rules: photon carries angular momentum, total must balance.

Sodium yellow: 2P_3/2 → 2S_1/2 and 2P_1/2 → 2S_1/2. Check: ΔL = −1, ΔS = 0, ΔJ = −1 or 0. Allowed, bright. Helium triplet to singlet ground: ΔS ≠ 0, forbidden for electric dipole, hence metastable. Forbidden does not mean impossible; magnetic dipole or two-photon routes occur slowly. Metastable states store energy, used in lasers: helium-neon laser relies on long-lived helium triplet states transferring energy to neon.

Hydrogen 2s to 1s: both L = 0, ΔL = 0, single-photon electric dipole forbidden. 2s decays by emitting two photons, lifetime about 0.12 s versus nanoseconds for allowed transitions. That long lifetime matters in astrophysics and precision spectroscopy. Selection rules set timescales spanning ten orders of magnitude.

## Zeeman patterns and Landé g-factor

In weak magnetic field, level with given J splits by M_J with spacing g_J μ_B B, where **Landé g-factor**:

$$ g_J = 1 + [J(J+1) + S(S+1) − L(L+1)] / [2J(J+1)] $$

for J not zero. Check pure spin, L = 0, S = J = 1/2: numerator bracket: J(J+1)=0.75, S(S+1)=0.75, L term 0, so g = 1 + 1.5/1.5 = 2. Correct. Pure orbital, S = 0, L = J: g = 1 + [J(J+1) − L(L+1)]/[2J(J+1)] = 1. Correct. Mixed states interpolate, sometimes oddly: 2P_1/2 gives g = 2/3. Compute: J(J+1)=0.75, S(S+1)=0.75, L(L+1)=2. Bracket numerator 0.75+0.75−2 = −0.5. Denominator 1.5. g = 1 − 1/3 = 2/3. Measured Zeeman patterns identify terms; astronomers infer stellar magnetic fields from line splitting, solar magnetograms mapping sunspots this way.

Strong field limit: L and S decouple, Paschen-Back effect, M_L and M_S separately useful. Regime depends on field splitting versus spin-orbit splitting. Engineering spectroscopy chooses field accordingly.

## Parity and configuration notation

Term symbol alone does not specify configuration. Full level designation adds electron configuration, such as sodium 3s 2S_1/2 ground and 3p 2P_3/2 excited, or carbon 2p² 3P_0. Superscript on configuration, as in 2p², counts electrons in that subshell, not power. Parity follows sum of l values: sodium 3s parity even, 3p odd, so transition changes parity, allowed. Carbon 2p²: sum l = 2, even parity. Ground terms of many atoms are even. Odd parity term symbols sometimes carry superscript o, as 3P°_1, in spectroscopic tables. Reading tables correctly prevents misidentifying lines: same term symbol can recur in different configurations at very different energies. Database work in astronomy and plasma physics is largely this bookkeeping done carefully. For engineering spectroscopy, calibration lines are chosen isolated, strong, allowed transitions with known term assignments; forbidden lines serve where long lifetime or low density makes them visible. Notation is compressed physics: configuration gives radial energy scale, term gives angular momentum coupling, J gives fine level, parity gives selection behaviour.

> **Misconception:** "Forbidden transition means it never happens." Forbidden means electric dipole route is blocked by conservation rules. Slower routes remain: magnetic dipole, electric quadrupole, two-photon, collisions. Lifetimes stretch from nanoseconds to milliseconds, seconds, or longer. Metastability is a resource, exploited in lasers and atomic clocks, not an absence of physics.

## Worked examples

**Example 1 — sodium doublet energy.** Lines 589.0 and 589.6 nm. Energy difference between 2P_3/2 and 2P_1/2: ΔE ≈ hc Δλ/λ². hc = 1240 eV·nm. ΔE ≈ 1240 × 0.6 / 589² eV = 744 / 346,921 ≈ 0.00214 eV. In joules: 3.43 × 10⁻²² J. Frequency equivalent: ΔE/h = 5.2 × 10¹¹ Hz. Small beside transition energy 1240/589 = 2.11 eV, ratio near 0.001. Spin-orbit is a correction, visible only with decent spectrometer, exactly why it is called fine structure.

**Example 2 — term and degeneracy.** Oxygen ground term is 3P_2. Decode: multiplicity 3 means 2S+1 = 3, S = 1. P means L = 1. J = 2, consistent with more-than-half-filled p shell, J = L+S. Degeneracy 2J+1 = 5 M_J states. Landé g: J(J+1)=6, S(S+1)=2, L(L+1)=2, g = 1 + (6+2−2)/12 = 1.5. Zeeman adjacent splitting at 1 T: g μ_B B = 1.39 × 10⁻²³ J, frequency 21 GHz.

**Example 3 — allowed or not.** Transition 3D_2 → 3P_1: ΔL = −1, ΔS = 0, ΔJ = −1. Allowed. Transition 3D_2 → 1P_1: ΔS ≠ 0. Forbidden electric dipole. Transition 1S_0 → 1P_0: J = 0 to 0, forbidden despite ΔL = +1. Transition 2P_3/2 → 2S_1/2: allowed, sodium line. Check parity each time as cross-verification.

## Calculation exercises

1. Decode terms 1D_2, 2F_5/2, 4S_3/2: give S, L, J, degeneracy.
2. One electron d state, l = 2: term symbols for both j values.
3. Two electrons, S = 1, L = 2: possible J values and term symbols.
4. Compute Landé g for 2P_3/2 and 2S_1/2. Compare Zeeman splitting at 0.50 T.
5. Classify allowed or forbidden: 1P_1 → 1S_0; 3P_1 → 1S_0; 2D_5/2 → 2P_3/2; 2D_5/2 → 2S_1/2.
6. Hydrogen 3d to 2p transition: L values, ΔL, allowed? Wavelength is Balmer-alpha region near 656 nm for 3→2; estimate photon energy in eV.
7. Carbon 3P_0, 3P_1, 3P_2 degeneracies sum to what? Compare (2L+1)(2S+1) for L = 1, S = 1.
8. A level J = 2 in weak field: M_J values, number of sublevels, splitting pattern if g_J = 1.5, B = 0.20 T, adjacent ΔE.

## Essay prompts

1. Selection rules as conservation laws: explain ΔJ and parity rules using photon angular momentum and parity.
2. Hund's rules summarise exchange physics. Explain maximise S using Topic 6 symmetry argument.
3. Forbidden transitions as resource: metastable helium, hydrogen 2s, laser and clock applications.

## Solutions

1. 1D_2: S = 0, L = 2, J = 2, degeneracy 5. 2F_5/2: S = 1/2, L = 3, J = 5/2, degeneracy 6. 4S_3/2: S = 3/2, L = 0, J = 3/2, degeneracy 4.
2. l = 2, s = 1/2, j = 3/2, 5/2: 2D_3/2 and 2D_5/2.
3. J = 1, 2, 3: 3D_1, 3D_2, 3D_3.
4. 2P_3/2: J(J+1)=3.75, S(S+1)=0.75, L(L+1)=2, g = 1 + (3.75+0.75−2)/7.5 = 1 + 0.333 = 4/3. 2S_1/2: g = 2. Splittings gμ_B B: (4/3)(9.27×10⁻²⁴)(0.5) = 6.18×10⁻²⁴ J; 2×9.27×10⁻²⁴×0.5 = 9.27×10⁻²⁴ J.
5. 1P_1→1S_0 allowed. 3P_1→1S_0 forbidden, ΔS. 2D_5/2→2P_3/2 allowed, ΔL −1, ΔJ −1. 2D_5/2→2S_1/2 forbidden, ΔL = −2 and ΔJ = −2.
6. L: 2→1, ΔL = −1, allowed. Energy 1240/656 = 1.89 eV.
7. Degeneracies 1+3+5 = 9. (2L+1)(2S+1) = 3×3 = 9. Match.
8. M_J = −2,−1,0,1,2: five sublevels. Adjacent ΔE = gμ_B B = 1.5×9.27×10⁻²⁴×0.20 = 2.78×10⁻²⁴ J.

## Summary

Atoms couple L and S to total J, labelled by term symbol multiplicity, letter, J. Degeneracy 2J+1 lifts in magnetic field with Landé g-factor. Hund's rules predict ground terms. Electric dipole selection rules ΔL = ±1, ΔS = 0, ΔJ = 0,±1 excluding 0→0, follow from photon angular momentum and parity, and set lifetimes from nanoseconds to metastable.

**What you can now do:** decode and construct term symbols, apply Hund's rules and selection rules, compute Landé factors and Zeeman patterns, and estimate fine-structure energies.

Forward link: Topic 8 derives where J splitting comes from: spin-orbit coupling, magnetic interaction between spin and orbital motion, with relativistic corrections.
