# Topic 3 — Total Energy and Relativistic Kinetic Energy

Topic 1 replaced momentum p = mv with p = γmv. Energy needs the same treatment. Newtonian kinetic energy, (1/2)mv², grows without bound as v grows, but it says nothing about a speed limit, and like Newtonian momentum it fails to be conserved in all frames when velocities transform relativistically. The relativistic replacement is one of the most elegant results in physics: total energy E = γmc², of which mc² is the rest energy of Topic 2 and the remainder is kinetic energy. This topic derives the kinetic energy from the work-energy theorem, checks the low-speed limit, and builds intuition for how energy and speed relate when β is close to 1.

## Deriving kinetic energy from work

The work-energy theorem says kinetic energy gained equals work done: K = ∫ F dx along the path, with the integral taken over the displacement. With F = dp/dt and p = γmv, and dx = v dt, the integrand becomes v dp. So K is the integral of v with respect to p, from rest to the final momentum. Substituting p = γmv and changing variable to v, the algebra simplifies remarkably: the integral evaluates to

$$ K = (γ − 1) m c² $$

The full calculation is a good exercise in integration by parts or substitution with γ as a function of v; the key step is that d(γv) type terms collapse using γ²(1 − β²) = 1. The result deserves trust because of its two limits. At rest, γ = 1 and K = 0, as required. At low speed it must reproduce (1/2)mv², and it does, as shown next.

Total energy is then defined as rest plus kinetic:

$$ E = m c² + K = γ m c² $$

This is the quantity conserved in collisions, together with total momentum. Note the parallel structure: p = γmv and E = γmc² differ only by replacing v with c²/v in a sense; precisely, E/p = c²/v, a relation used repeatedly later. For a particle moving slowly, E is dominated by the rest term and barely changes; for an ultra-relativistic particle, γ is huge and rest energy is a negligible part of the total.

## The low-speed limit

Expand γ for small β: γ = (1 − β²)^(−1/2) ≈ 1 + β²/2 + 3β⁴/8 + .... Then

$$ K = (γ − 1) m c² ≈ (1/2) m v² + (3/8) m v⁴/c² + ... $$

The first term is Newton's kinetic energy. The correction term is smaller by a factor of order β². At β = 0.1, γ − 1 = 0.00504 while β²/2 = 0.00500, a difference under 1 percent. At β = 0.5, γ − 1 = 0.155 while β²/2 = 0.125, so Newton underestimates kinetic energy by about 19 percent relative to the true value (0.125 versus 0.155). At β = 0.9, γ − 1 = 1.294 while β²/2 = 0.405: Newton is wrong by more than a factor of three. The pattern matches momentum: corrections are negligible below 0.1c, noticeable at 0.5c, dominant near c.

There is a useful rule of thumb: kinetic energy equals rest energy when γ = 2, i.e. β = 0.866. Below that speed rest energy dominates the total; above it kinetic energy dominates. For an electron, K = 0.511 MeV at β = 0.866; for a proton, K = 938 MeV at the same β. Speed depends only on γ, while energy scales with mass.

## Energy grows, speed saturates

Because γ diverges as β → 1, reaching c requires infinite kinetic energy. Doubling the energy of an already ultra-relativistic particle barely changes its speed. An electron with K = 10 MeV has γ = 1 + 10/0.511 = 20.6 and β = 0.9988. Give it ten times more kinetic energy, K = 100 MeV, and γ = 197, β = 0.99999. The speed increased by about 0.0012c while the energy increased tenfold. Accelerators therefore do not mainly make particles faster once β is near 1; they make them more energetic and give them more momentum, which is what matters for probing small distances and creating new particles.

This saturation also resolves an apparent paradox. A constant force applied forever delivers unlimited impulse and unlimited work, yet the particle never reaches c. There is no contradiction: momentum and energy grow without bound, speed asymptotes to c. Newton tied all three together; relativity decouples speed from the other two.

## Accelerating voltage and the electron-volt

A charged particle falling through a potential difference V gains kinetic energy K = qV. For a singly charged particle, K in electron-volts numerically equals V in volts. To give an electron K = 0.511 MeV, equal to its rest energy, requires a 511 kV accelerating voltage, easily achieved in a laboratory tube; such an electron already moves at 0.866c. To give a proton the same speed requires K = 938 MeV, i.e. a 938 MV potential, which no single gap can sustain, hence the staged acceleration of Topic 7. The electron-volt is thus both an energy unit and a direct record of the voltage that produced the particle.

Relativistic kinetic energy also governs everyday technology at modest γ. In a cathode-ray tube or electron microscope at 100 kV, electrons have K = 100 keV, γ = 1.196, β = 0.548. The Newtonian formula would predict β from (1/2)mv² = 100 keV as β = √(2 × 100/511) = 0.626, a 14 percent error in speed and a corresponding error in magnetic focusing. Electron optics is relativistic engineering whether it advertises itself as such or not.

## Kinetic energy and momentum together

Kinetic energy and momentum are not independent: eliminating γ and β between K = (γ − 1)mc² and pc = γβmc² gives the relation K = √((pc)² + (mc²)²) − mc², which Topic 4 derives as part of the energy-momentum relation. Two limits are worth seeing now. When pc is much smaller than mc², expanding the square root gives K ≈ (pc)²/(2mc²) = p²/(2m), the Newtonian result in momentum form. When pc is much larger than mc², K ≈ pc − mc² ≈ pc, so kinetic energy and momentum become nearly equal in units where c = 1, like a photon. Between the limits, neither approximation works and the full formula is mandatory; most accelerator and nuclear problems live in between. A practical check on any calculation: K must be less than pc for a massive particle, and E = K + mc² must exceed pc. If a computed answer violates either inequality, an algebra error has occurred. Similarly, β = pc/E must come out below 1; a value above 1 signals a mistake, never a discovery.

There is also a lesson about significant figures. For ultra-relativistic particles, β is extremely close to 1 and quoting it to three decimals destroys information: β = 0.999 and β = 0.9999 differ by a factor of about three in γ. Professionals therefore quote γ, momentum, or energy, never speed, once β exceeds about 0.99. The same caution applies to your own calculations in this sprint: carry γ and γβ through the working and convert to β only at the end, if at all.

> **Misconception:** Kinetic energy is (1/2)γmv², obtained by inserting relativistic mass into the Newtonian formula. That guess is wrong: the correct K = (γ − 1)mc² differs from (1/2)γmv² at every nonzero speed (at β = 0.8, the correct K = 0.667mc² while the guess gives 0.5 × 1.67 × 0.64 mc² = 0.533mc²). Formulas cannot be patched by substituting γm for m; each must be derived from F = dp/dt and the work-energy theorem.

## Worked examples

**Example 1 — Electron at 0.8c.** γ = 1.667, so K = 0.667 × 0.511 MeV = 0.341 MeV. Total energy E = 1.667 × 0.511 = 0.852 MeV. Newtonian kinetic energy would be (1/2)mv² = 0.5 × 0.64 × 0.511 = 0.164 MeV, less than half the true value. The accelerating voltage needed is 341 kV.

**Example 2 — Proton at 0.6c.** γ = 1.25, so K = 0.25 × 938 = 234.5 MeV and E = 1.25 × 938 = 1172.5 MeV. Momentum from Topic 1: pc = γβmc² = 1.25 × 0.6 × 938 = 703.5 MeV, so p = 703.5 MeV/c. Note E² − (pc)² = 1172.5² − 703.5² = 879,844 MeV², whose square root is 938 MeV, the rest energy; Topic 4 makes this a general law.

**Example 3 — Speed from kinetic energy.** An electron has K = 2.00 MeV. Then γ = 1 + K/(mc²) = 1 + 2.00/0.511 = 4.91. β = √(1 − 1/γ²) = √(1 − 0.0415) = 0.979. So a 2 MeV electron already travels at 97.9 percent of light speed. Its momentum: pc = γβmc² = 4.91 × 0.979 × 0.511 = 2.46 MeV, so p = 2.46 MeV/c.

## Exercises

1. Compute K and E for a proton at β = 0.5, in MeV. Compare K with the Newtonian value.
2. An electron is accelerated through 50 kV. Find γ, β, and the Newtonian prediction for β.
3. At what β is K = 3mc²? What is γ then?
4. A particle has total energy E = 5mc². Find β, K in units of mc², and pc in units of mc².
5. How much kinetic energy, in MeV, must a proton have to move at 0.99c? What accelerating voltage does that correspond to, and why is a single electrostatic gap impractical?
6. Show numerically for β = 0.2 that K = (γ − 1)mc² exceeds (1/2)mv² by about 3 percent. (Compute both in units of mc².)

### Solutions

1. γ = 1.155, K = 0.155 × 938 = 145 MeV, E = 1.155 × 938 = 1083 MeV. Newtonian K = 0.5 × 0.25 × 938 = 117 MeV, about 19 percent low.
2. K = 50 keV, γ = 1 + 50/511 = 1.098, β = √(1 − 1/1.098²) = √(1 − 0.829) = 0.413. Newtonian: β = √(2 × 50/511) = 0.442, about 7 percent high.
3. K = (γ − 1)mc² = 3mc² gives γ = 4, so β = √(1 − 1/16) = √0.9375 = 0.968.
4. γ = E/(mc²) = 5, β = √(1 − 1/25) = 0.980, K = 4mc², pc = γβmc² = 5 × 0.980 mc² = 4.90mc².
5. γ at β = 0.99 is 7.09, so K = 6.09 × 938 = 5712 MeV ≈ 5.7 GeV. Voltage equivalent 5.7 GV; air and insulators break down at fields of order megavolts per metre, so a single gap would need kilometres and would arc long before reaching the voltage. Staged radio-frequency acceleration is used instead.
6. β = 0.2: γ = 1/√0.96 = 1.0206, so K = 0.0206mc². Newtonian: 0.5 × 0.04 = 0.0200mc². Ratio 0.0206/0.0200 = 1.031, about 3 percent higher, as claimed.

## Essay prompts

1. Derive K = (γ − 1)mc² from K = ∫ v dp with p = γmv, showing the integration steps explicitly with the argument of each integral written out. Then explain why the result, not (1/2)γmv², is the one consistent with work and energy conservation.
2. "Accelerators make particles faster" becomes misleading above about 0.9c. Discuss what accelerators actually increase in that regime, why physicists still pay for higher energy, and give a numerical illustration with an electron or proton.
