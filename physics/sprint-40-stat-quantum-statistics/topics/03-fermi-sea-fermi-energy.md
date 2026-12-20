# Topic 3 — The Fermi Sea and Fermi Energy

Squeeze a gas and it pushes back because molecules hit the walls faster. Squeeze the electrons in a metal and they push back even at absolute zero, with no thermal motion at all, because squeezing forces them into higher-energy states. That zero-temperature push, **degeneracy pressure**, is what stops a white dwarf star collapsing under its own gravity, and it sets the energy scale of every metal on your bench. This topic computes that scale: given the electron density, how deep is the Fermi sea?

The setup is the **free electron model**: conduction electrons move freely in the volume V of the metal, ignoring the detailed attraction of the ion cores except that the ions supply the electrons and keep the whole thing neutral. It is an approximation — established fact is that it predicts Fermi energies, heat capacities, and conductivities to useful accuracy for simple metals like sodium, copper, silver, aluminium — and it fails where band structure matters, in semiconductors and transition metals. Know which regime you are in. Within the model, single-particle states are plane waves with momentum p, energy ε = p²/2m, two spin states per momentum.

At T = 0, N electrons fill the lowest N states. In momentum space that is a filled sphere, the **Fermi sphere**, of radius p_F, the **Fermi momentum**. Counting states in the sphere, including spin, gives N = V p_F³/(3π² ħ³), where ħ = h/(2π) = 1.055 × 10⁻³⁴ J·s. Solve for p_F in terms of the electron number density n = N/V:

$$ p_F = ħ (3π² n)^(1/3) $$

The **Fermi energy** is the kinetic energy at the sphere's surface:

$$ E_F = p_F²/2m = (ħ²/2m) (3π² n)^(2/3) $$

Note what E_F depends on: density and mass only. Not temperature, not sample size. Double the density and E_F rises by 2^(2/3) ≈ 1.59. Use a lighter particle at the same density and E_F rises as 1/m. Every number in this topic is this formula with a density inserted.

## Numbers for real metals

Copper: one conduction electron per atom, density of atoms 8.47 × 10²⁸ m⁻³, so n = 8.47 × 10²⁸ m⁻³. Then (3π² n)^(1/3) = (29.6 × 8.47 × 10²⁸)^(1/3) = (2.51 × 10³⁰)^(1/3) = 1.36 × 10¹⁰ m⁻¹. p_F = 1.055 × 10⁻³⁴ × 1.36 × 10¹⁰ = 1.43 × 10⁻²⁴ kg·m/s. E_F = p_F²/(2m) = (2.06 × 10⁻⁴⁸)/(1.82 × 10⁻³⁰) = 1.13 × 10⁻¹⁸ J = 7.0 eV. The **Fermi velocity** v_F = p_F/m = 1.57 × 10⁶ m/s, about 0.5% of the speed of light. Electrons at the Fermi surface move fast even in a cold, current-free wire; their velocities point in all directions and cancel. An electric field shifts the whole sphere slightly, and that small imbalance is the current. Drift velocities in household wiring are millimetres per second; Fermi velocity is the underlying microscopic speed, a factor of a billion larger. Confusing the two is a standard error.

The **Fermi temperature** T_F = E_F/k_B converts the energy to a temperature scale: for copper, 7.0 eV / (8.617 × 10⁻⁵ eV/K) = 81,000 K. T_F is not a temperature the metal has; it is the temperature at which thermal energy would rival the sea depth. Room temperature is T/T_F = 0.0037. That tiny ratio is the precise meaning of "the electron gas in a metal is strongly degenerate" and it controls every low-temperature correction in Topic 4. Sodium: n = 2.65 × 10²⁸ m⁻³, E_F = 3.24 eV, T_F = 37,600 K. Aluminium, three electrons per atom: n = 1.81 × 10²⁹ m⁻³, E_F = 11.7 eV. Silver: E_F = 5.50 eV. All the same order, a few eV, because atomic densities are all similar. That robustness is why the free electron model is useful: no metal is classical at room temperature, ever.

Average electron energy at T = 0 is not E_F but (3/5)E_F, because most electrons sit below the surface; integrating ε g(ε) with g ∝ √ε up to E_F gives ⟨ε⟩ = (3/5)E_F exactly. For copper that is 4.2 eV per electron at absolute zero. Total electronic kinetic energy per unit volume is (3/5)nE_F. If you could switch off exclusion, the electrons would collapse to near-zero energy and release that much; exclusion is storing real energy in the metal. This is also why compressing a metal costs work even at T = 0.

## Degeneracy pressure

Pressure follows from how total energy changes with volume. Since E_F ∝ n^(2/3) ∝ V^(−2/3), total energy U = (3/5)N E_F ∝ V^(−2/3), and P = −dU/dV = (2/3)U/V = (2/5)nE_F. For copper: (2/5) × 8.47 × 10²⁸ × 1.13 × 10⁻¹⁸ = 3.8 × 10¹⁰ Pa, about 380,000 atmospheres. That enormous pressure is balanced inside the metal by the electrostatic attraction to the ion cores; the net external pressure is atmospheric. Do not quote 3.8 × 10¹⁰ Pa as "the pressure inside copper" without that qualification: it is the kinetic part only, cancelled by the attractive part. The observable consequence is stiffness: bulk moduli of metals are of order 10¹¹ Pa, the same scale, because compressing means pushing against degeneracy. In a white dwarf there is no lattice to cancel it; electron degeneracy pressure, with the same formula and relativistic corrections at high density, holds the star up against gravity. Established fact: white dwarfs exist with masses near the Sun's in volumes near Earth's, and degeneracy pressure is the quantitatively successful explanation. Interpretation to avoid: that this is a new force. It is kinetic energy of exclusion-stacked electrons, nothing else.

At nonzero T, μ drops slightly below E_F: μ(T) ≈ E_F [1 − (π²/12)(k_B T/E_F)²]. For copper at 300 K the bracket correction is (0.822)(0.0037)² ≈ 1.1 × 10⁻⁵. Ignore it in engineering; remember it exists so that "Fermi level" and "Fermi energy" are not confused in precise work. The electrons thermally excited above E_F number roughly N × (k_B T/E_F), a fraction of a percent, and they carry the electronic heat capacity and most transport.

> **Misconception:** "Electrons in a cold metal are nearly at rest, and current makes them move." Electrons at the Fermi surface move at about 10⁶ m/s at any temperature below melting. Current is a tiny collective shift of the Fermi sphere, not electrons starting from rest. Resistance comes from scattering that relaxes that shift, and only electrons near the Fermi surface can scatter into empty states — which is why conductivity depends on states at E_F, not on all electrons.

> **Misconception:** "E_F is the energy needed to remove an electron from the metal." That is the work function, typically 4–5 eV for copper, measured from E_F up to vacuum. E_F is measured from the bottom of the conduction band. The two numbers are similar in size for copper by coincidence of scales, which causes endless confusion. Photoelectric effect thresholds measure the work function, not E_F.

## Worked checks

**Check 1 — sodium from density.** n = 2.65 × 10²⁸ m⁻³. (3π²n)^(2/3): 3π²n = 7.85 × 10²⁹; cube root 9.23 × 10⁹; squared 8.52 × 10¹⁹ m⁻². ħ²/2m = (1.055 × 10⁻³⁴)²/(2 × 9.11 × 10⁻³¹) = 6.11 × 10⁻³⁹ J·m². E_F = 6.11 × 10⁻³⁹ × 8.52 × 10¹⁹ = 5.20 × 10⁻¹⁹ J = 3.24 eV. Units: J·m² × m⁻² = J. Magnitude: a few eV, as expected for a metal.

**Check 2 — scaling.** Compress copper to half its volume (density doubled, hypothetically): E_F multiplies by 2^(2/3) = 1.59, to 11.1 eV; degeneracy pressure (2/5)nE_F multiplies by 2 × 1.59 = 3.17. Pressure rising faster than density is what makes degeneracy a stiff spring. Limiting case: as n → 0, E_F → 0 and the classical gas is recovered, consistent with Topic 8.

**Check 3 — mean energy and total.** Copper, ⟨ε⟩ = (3/5)(7.0) = 4.2 eV. Per mole of electrons: 4.2 eV × 96,485 J/(mol·eV) ≈ 4.05 × 10⁵ J/mol of kinetic energy at T = 0. Compare thermal energy scale RT = 2494 J/mol at 300 K. The zero-temperature kinetic store is about 160 times larger. Heating barely dents it, which previews the heat capacity puzzle.

**Check 4 — Fermi wavelength.** λ_F = h/p_F = 6.626 × 10⁻³⁴ / 1.43 × 10⁻²⁴ = 4.6 × 10⁻¹⁰ m = 0.46 nm, comparable to the spacing between copper atoms (about 0.36 nm). Electron waves in a metal overlap many atoms; a picture of electrons as tiny balls orbiting single atoms is quantitatively wrong for conduction electrons. When λ_F is comparable to interparticle spacing, quantum statistics is unavoidable — Topic 8's criterion in another form.

For your own bench work: contact potentials between different metals, thermocouple voltages, and the voltage scale of batteries all live at the eV-per-electron scale set here. A 1.5 V battery moves electrons through 1.5 eV, a substantial fraction of E_F, not a perturbation on thermal energy. That is why electrochemistry energies are quoted in eV and why k_B T = 0.026 eV is the small number in the room.

## Calculation exercises

1. Silver has n = 5.86 × 10²⁸ m⁻³. Compute E_F in eV and T_F. (Check against the value quoted in the text.)
2. Aluminium has n = 1.81 × 10²⁹ m⁻³. Compute p_F, v_F, and E_F.
3. A hypothetical metal has n = 1.0 × 10²⁸ m⁻³. Compute E_F. If density is increased eightfold, what is the new E_F? Use scaling, then verify with the formula.
4. Compute the average electron energy and total electronic kinetic energy per mole for sodium (E_F = 3.24 eV) at T = 0.
5. Compute the degeneracy pressure (2/5)nE_F for sodium. Compare with copper's 3.8 × 10¹⁰ Pa and with atmospheric pressure 1.01 × 10⁵ Pa.
6. Estimate the fraction of copper electrons thermally excited at 300 K, roughly k_B T/E_F, and the number per mole. At 1000 K?
7. Compute λ_F = h/p_F for sodium and compare with a typical atomic spacing of 0.37 nm.
8. A white dwarf core has electron density n = 10³⁶ m⁻³ (order of magnitude). Using the non-relativistic formula, estimate E_F in eV and v_F. Comment on whether the non-relativistic formula is self-consistent, given c = 3.00 × 10⁸ m/s.

## Essay prompts

1. Explain to a shopkeeper why a cold copper wire's electrons are moving at a million metres per second yet the wire carries no current, and what changes when a battery is connected.
2. Degeneracy pressure in copper is computed as 380,000 atmospheres, yet the wire on your bench is not exploding. Resolve the apparent contradiction precisely: what cancels what, and what observable does the large number actually control?
3. The free electron model ignores the ion cores' detailed potential yet predicts E_F well for sodium and copper. When would you distrust it, and what kind of material behaviour signals that band structure, not free electrons, is in charge?

## Solutions

1. 3π²n = 1.74 × 10³⁰; (3π²n)^(2/3) = 1.45 × 10²⁰ m⁻²; E_F = 6.11 × 10⁻³⁹ × 1.45 × 10²⁰ = 8.8 × 10⁻¹⁹ J = 5.5 eV. T_F = 5.5/(8.617 × 10⁻⁵) = 64,000 K. Matches the text.
2. (3π²n)^(1/3) = (5.36 × 10³⁰)^(1/3) = 1.75 × 10¹⁰ m⁻¹. p_F = 1.85 × 10⁻²⁴ kg·m/s. v_F = 2.03 × 10⁶ m/s. E_F = p_F²/2m = 1.87 × 10⁻¹⁸ J = 11.7 eV.
3. E_F ∝ n^(2/3): at n = 10²⁸, scaling from copper (8.47 × 10²⁸, 7.0 eV): E_F = 7.0 × (1/8.47)^(2/3) = 7.0 × 0.241 = 1.69 eV. Eightfold density: factor 8^(2/3) = 4, so 6.8 eV. Direct substitution gives the same within rounding.
4. ⟨ε⟩ = (3/5)(3.24) = 1.94 eV. Per mole: 1.94 × 96,485 = 1.87 × 10⁵ J/mol at T = 0.
5. P = 0.4 × 2.65 × 10²⁸ × 5.20 × 10⁻¹⁹ = 5.5 × 10⁹ Pa, about 54,000 atm. Seven times smaller than copper's kinetic pressure, because both n and E_F are smaller; still enormous compared with 1 atm, and likewise cancelled by ionic attraction.
6. Fraction ≈ 0.0259/7.0 = 0.0037, i.e. 0.37%; per mole, 0.0037 × 6.022 × 10²³ = 2.2 × 10²¹ electrons. At 1000 K, k_B T = 0.086 eV, fraction 1.2%. Even near melting, about 99% of electrons are spectators thermally.
7. p_F = ħ(3π²n)^(1/3) = 1.055 × 10⁻³⁴ × 9.23 × 10⁹ = 9.74 × 10⁻²⁵ kg·m/s. λ_F = 6.626 × 10⁻³⁴/9.74 × 10⁻²⁵ = 6.8 × 10⁻¹⁰ m = 0.68 nm, roughly twice the atomic spacing. Waves overlap neighbours; localised-ball picture fails.
8. Scaling from copper: density ratio 10³⁶/(8.47 × 10²⁸) = 1.18 × 10⁷; E_F factor (1.18 × 10⁷)^(2/3) = 5.2 × 10⁴; E_F ≈ 7.0 × 5.2 × 10⁴ = 3.6 × 10⁵ eV. v_F scales as n^(1/3): factor 228, v_F ≈ 3.6 × 10⁸ m/s, exceeding c. Not self-consistent: relativistic formulas are required, and the true E_F is lower than the non-relativistic estimate. Recognising when a formula indicts itself is part of using it.

## Summary

At T = 0 electrons fill a Fermi sphere up to p_F = ħ(3π²n)^(1/3), giving E_F = (ħ²/2m)(3π²n)^(2/3), a few eV in metals, T_F of order 10⁴–10⁵ K, v_F of order 10⁶ m/s, mean energy (3/5)E_F, and degeneracy pressure (2/5)nE_F. Room temperature is a tiny fraction of T_F, so metals are strongly degenerate. You can now compute E_F, v_F, T_F, and degeneracy pressure from density and check scaling and self-consistency. Forward: Topic 4 uses the thin thermally active shell at the Fermi surface to resolve why metals' heat capacity shows almost no electronic contribution.
