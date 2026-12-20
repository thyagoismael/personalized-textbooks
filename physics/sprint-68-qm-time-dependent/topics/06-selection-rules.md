# Topic 6 — Selection Rules: The Transitions That Cannot Happen

Hydrogen's spectrum has thousands of lines, but not every pair of levels is connected by one. The 2s state cannot decay to 1s by emitting one photon, so it lives about a tenth of a second — an eternity beside the 1.6 ns of 2p. Nothing blocks the energy; the matrix element is zero. **Selection rules** catalog these zeros. They decide which spectral lines exist, which laser transitions work, and which qubit states are protected.

## Where zeros come from

The dipole matrix element is an integral over all space: d_fi = ∫ ψ_f* (e r) ψ_i d³r. If the integrand is an odd function under some symmetry while the integration region is symmetric, positive and negative contributions cancel exactly and the integral is zero. Selection rules are symmetry bookkeeping applied to this integral. Three symmetries do most of the work: parity, angular momentum, and spin.

**Parity** is behaviour under spatial inversion, r → −r. States of definite orbital angular momentum l have parity (−1)^l: s and d states even, p and f states odd. The position operator r is odd under inversion. The integrand's parity is parity_f × (−1) × parity_i. For the integral to survive it must be even, so parity_f must differ from parity_i. **Laporte's rule**: electric-dipole transitions change parity. s → p allowed; s → s and p → p forbidden. Hydrogen 2s → 1s is s → s, hence forbidden as a one-photon dipole transition; it decays instead by emitting two photons, a second-order process, hence the long life.

## Angular momentum rules

The photon carries one unit of angular momentum in a dipole transition. Conservation then requires the atom's orbital angular momentum to change by exactly one unit: **Δl = ±1**. Combined with parity this is consistent, since changing l by one flips parity. For total angular momentum J (orbital plus spin), the rules are **ΔJ = 0, ±1**, with J = 0 → J = 0 strictly forbidden because a single photon cannot carry away zero angular momentum. The magnetic quantum number obeys **Δm = 0, ±1**, depending on light polarization: linearly polarized light along the quantization axis drives Δm = 0; circularly polarized light drives Δm = ±1. Polarization-selective excitation is a working tool in atomic clocks and optical pumping.

For many-electron atoms, the dipole operator does not act on spin, so in the approximation where spin and orbit are weakly coupled, **ΔS = 0**: singlet-to-triplet transitions are forbidden. They occur weakly when spin-orbit coupling mixes the states — which is precisely how phosphorescence works, with its long-lived triplet emission. Weakly forbidden is not absolutely forbidden; it means slow, and slow emission from a stored population can still be bright if pumping is strong.

There is no selection rule on the principal quantum number n. Δn can be anything; the matrix element merely tends to shrink when radial wavefunctions oscillate very differently. Allowed but weak is different from forbidden: the first is a small number, the second an exact zero protected by symmetry.

## Beyond dipole: weaker channels

When dipole transitions are forbidden, higher multipoles take over at much smaller rates: magnetic dipole (M1) and electric quadrupole (E2), typically suppressed by factors near (a/λ)², with a the atomic size — about 10⁻⁵ to 10⁻⁶ in rate for visible light. Forbidden lines dominate some of the most important spectra in astronomy: the green auroral line, nebular emission lines used to measure interstellar densities, and clock transitions in trapped ions chosen exactly because their extreme forbiddenness means extreme narrowness and stability. Engineering lesson: forbidden means long-lived and narrow, which is a defect for a lamp and a feature for a clock.

Selection rules also govern non-optical transitions. Beta decay, neutron capture, and molecular rotational spectra each have their rules from the relevant operator's symmetry. The method transfers: write the matrix element, find the operator's parity and angular momentum, demand the integral not cancel.

## Breaking rules on purpose

Apply an external field and symmetry breaks. A static electric field mixes opposite-parity states (Stark mixing), lending dipole strength to a forbidden line proportional to field squared. Collisions do the same transiently. In solids, crystal fields mix parities at impurity sites, which is why ruby and rare-earth phosphors emit at all: their transitions are parity-forbidden in the free ion and partially allowed in the crystal. Rule-breaking by environment is a design variable, not a nuisance.

> **Misconception:** Forbidden means the transition never occurs. No. It means the electric-dipole matrix element is zero. Weaker multipoles, two-photon decay, collisions, or symmetry-breaking fields still allow it, usually much more slowly.

## Molecular and solid-state rules

Molecules add rotation and vibration to the electronic states, and each motion brings rules. Pure rotational transitions of a diatomic molecule obey ΔJ = ±1 and require a permanent electric dipole: carbon monoxide radiates rotationally and is astronomy's workhorse tracer of cold gas, while molecular hydrogen, lacking a dipole, is nearly invisible rotationally and must be traced indirectly. Vibrational transitions in the harmonic approximation obey Δv = ±1. In solids, crystal momentum conservation adds a rule with no atomic analogue: optical transitions are vertical in momentum space because the photon carries negligible momentum, which is why direct-bandgap semiconductors absorb and emit strongly while indirect-gap silicon needs phonon assistance. Selection rules thus decide which materials glow, which gases astronomers can see, and which molecules greenhouse physics must track — carbon dioxide's infrared bands are allowed vibrational transitions, nitrogen's are not.

## Check yourself

State Laporte's rule and derive it from integrand parity. Give Δl, ΔJ, Δm, and ΔS rules with the J = 0 exception. Explain why 2s hydrogen is metastable and how it eventually decays.

## Worked examples

**Example 1 — Classifying hydrogen transitions.** 3d → 2p: Δl = −1, parity flips: allowed, this is part of the Balmer series. 3s → 2s: Δl = 0, parity unchanged: dipole-forbidden. 4f → 3d: Δl = −1: allowed. 2p → 1s: allowed, lifetime 1.6 ns. 2s → 1s: forbidden, two-photon lifetime near 0.12 s. Ratio of lifetimes near 10⁸ from one symmetry zero.

**Example 2 — Polarization selection.** Atoms quantized along z absorb circularly polarized light propagating along z, Δm = +1. From m = 0 they reach only m = +1 upper sublevels. Repeated absorption and emission pumps population toward the stretched state m = +J, where no further Δm = +1 absorption is possible and the gas becomes transparent: optical pumping, the basis of magnetometers.

**Example 3 — Rate suppression estimate.** Atomic size a ≈ 0.05 nm, λ = 500 nm. (a/λ)² = (10⁻⁴)² = 10⁻⁸ in amplitude-squared terms order-of-magnitude; typical M1/E2 rates land 10⁵–10⁸ times below allowed E1 rates. A 10 ns allowed lifetime becomes milliseconds to seconds when forbidden — the observed range.

## Calculation exercises

1. Classify as dipole-allowed or forbidden: 4p → 3s; 4d → 3s; 5g → 4f; 3p → 2p.
2. A transition has ΔJ = 2. Dipole allowed? What multipole might carry it?
3. Estimate the rate ratio between an E1 line and an E2 line at λ = 600 nm with a = 0.1 nm, using (a/λ)² scaling for the E2 suppression.
4. Singlet ground state to triplet excited state: why is absorption weak, and what interaction lends it strength?
5. A forbidden line has A = 10 /s; an allowed line A = 10⁸ /s. Compare lifetimes and natural linewidths qualitatively.
6. Linearly polarized light along z drives Δm = 0. From m = −1, which upper m values are reachable?
7. A crystal field mixes 1 percent (in amplitude) of opposite parity into a state. Roughly what fraction of allowed dipole strength does the forbidden line borrow?
8. Why is there no selection rule on Δn, yet very large Δn transitions are usually weak?

## Essay prompts

1. Derive Laporte's rule from the matrix-element integral and explain hydrogen 2s metastability as its consequence.
2. Forbidden transitions as feature, not bug: discuss atomic clocks and nebular diagnostics.
3. How do external fields and crystal environments lend strength to forbidden lines, and where is that used?

## Solutions

1. 4p → 3s allowed (Δl = −1); 4d → 3s forbidden (Δl = −2); 5g → 4f allowed; 3p → 2p forbidden (Δl = 0).
2. Not dipole allowed; electric quadrupole (E2) can carry ΔJ = 2.
3. (0.1/600)² ≈ 2.8×10⁻⁸. E2 rate roughly 10⁷–10⁸ times smaller.
4. Dipole operator does not act on spin, ΔS = 0 rule; spin-orbit coupling mixes singlet and triplet character.
5. Lifetimes 0.1 s versus 10 ns; linewidth inversely related, forbidden line far narrower.
6. Only m = −1.
7. Strength scales as amplitude squared: (0.01)² = 10⁻⁴ of allowed strength.
8. No symmetry forces the radial integral to zero for Δn; it shrinks because rapidly oscillating radial functions overlap poorly.

Essay guidance: (1) Integrand parity must be even; r is odd, so states must differ in parity; 2s → 1s fails, two-photon decay remains. (2) Narrow, long-lived lines make stable frequency references and density-sensitive diagnostics. (3) Stark and crystal-field mixing of opposite parity; ruby laser and phosphors.

## Numbers to remember

Allowed E1 lifetimes: nanoseconds. M1 and E2 lifetimes: milliseconds to seconds, suppression typically 10⁵–10⁸ in rate. Two-photon decay of hydrogen 2s: about 0.12 s. Phosphorescence: milliseconds to seconds. The pattern to retain is the hierarchy and its cause — each step away from allowed dipole costs orders of magnitude — because that hierarchy is what makes metastable storage, narrow clock lines, and bright lamps different design choices rather than accidents of particular atoms.

## Summary

Selection rules are exact zeros of the dipole matrix element imposed by symmetry: parity must change, Δl = ±1, ΔJ = 0 or ±1 (not 0 → 0), Δm = 0 or ±1 by polarization, ΔS = 0 without spin-orbit mixing. Forbidden transitions proceed by weaker channels and live far longer — a liability for lamps, an asset for clocks.

**What you can now do:** classify transitions as allowed or forbidden and estimate the lifetime consequences. Next, Topic 7 gives every line a width: lifetimes, collisions, and motion broaden the ideal sharp resonance.
