# Topic 6 — The Helium Atom: Screening and the Variational Method

Helium is the simplest atom where electrons interact with each other, and it already defeats exact pencil-and-paper solution. Hydrogen, one electron, solves exactly: ground energy −13.6 eV. Helium, two electrons repelling each other while both orbit a nucleus of charge +2e, has no closed-form solution. Yet its ground-state energy is measured precisely: −79.0 eV relative to a bare nucleus plus two free electrons. The gap between simple estimates and that number teaches screening, the variational method, and honest approximation. Those skills, not exact solutions, are what engineering calculations actually use.

## Setting up the problem

The helium Hamiltonian contains five terms: kinetic energy of electron 1, kinetic energy of electron 2, attraction of each electron to the nucleus, and repulsion between the electrons:

$$ H = p₁^2/(2m) + p₂^2/(2m) − 2ke^2/r₁ − 2ke^2/r₂ + ke^2/r₁₂ $$

where k = 1/(4πε₀), r₁ and r₂ are distances from the nucleus, and r₁₂ is the electron-electron separation. The last term couples the electrons. Without it, the problem separates into two hydrogen-like atoms with nuclear charge Z = 2. Each electron would have energy −Z^2 × 13.6 eV = −54.4 eV. Total: −108.8 eV. The measured value is −79.0 eV. Electron repulsion raises the energy by about 29.8 eV. Ignoring repulsion is a 38 percent error. Not acceptable, and not fixable by wishful thinking.

First ionisation energy, removing one electron, is measured at 24.6 eV. The remaining He+ ion has ground energy −54.4 eV. So helium ground energy = −54.4 − 24.6 = −79.0 eV, consistent. Second ionisation, He+ to He++, costs 54.4 eV, exactly the hydrogen-like value, because one electron remains and repulsion vanishes. The numbers hang together. Any theory of helium must reproduce 24.6 eV for first ionisation. That is the test.

## Perturbation estimate

Treat repulsion as a perturbation on the two independent Z = 2 hydrogenic states. First-order correction is the average of ke^2/r₁₂ over both 1s orbitals. The integral evaluates to (5/8)Z × 27.2 eV, where 27.2 eV is the Hartree energy, twice 13.6 eV. For Z = 2: correction = (5/8) × 2 × 27.2 = 34.0 eV. Total energy: −108.8 + 34.0 = −74.8 eV. Better than −108.8, but still 4.2 eV above the measured −79.0 eV. Predicted first ionisation: 74.8 − 54.4 = 20.4 eV, against measured 24.6 eV. Perturbation theory with unperturbed orbitals overestimates repulsion, because real electrons adjust: they move outward and avoid each other, reducing repulsion below the naive average.

## Variational method and screening

The **variational principle** states: for any trial wavefunction, the average energy ⟨H⟩ is greater than or equal to the true ground-state energy. The best trial function, lowest ⟨H⟩, is closest to truth, and the error is always on the high side. This gives a rigorous bound, rare and valuable in approximation.

Choose a trial function: both electrons in 1s orbitals with an **effective nuclear charge** Z_eff, a free parameter, instead of the true Z = 2:

$$ Ψ(r₁, r₂) = (Z_eff^3/(π a₀^3)) exp[−Z_eff(r₁ + r₂)/a₀] $$

with a₀ = 0.529 Å, the Bohr radius. Spatial part symmetric, so spin must be singlet, exactly as Topic 5 requires for the ground state. Computing ⟨H⟩ as a function of Z_eff gives:

$$ E(Z_eff) = [Z_eff^2 − 2Z Z_eff + (5/8)Z_eff] × 27.2 eV $$

Minimise with respect to Z_eff: derivative 2Z_eff − 2Z + 5/8 = 0, so Z_eff = Z − 5/16 = 2 − 0.3125 = 1.6875. Each electron sees an effective charge of about 1.69, not 2. The other electron **screens** the nucleus, cancelling about 0.31 of a proton charge on average. **Screening** is this partial cancellation of nuclear charge by other electrons. It becomes the organising idea for all multi-electron atoms in Topic 7.

Insert Z_eff = 1.6875: E = −(Z − 5/16)^2 × 27.2 eV = −(1.6875)^2 × 27.2 = −2.848 × 27.2 = −77.5 eV. Compare: perturbation gave −74.8 eV, variational gives −77.5 eV, experiment −79.0 eV. The variational bound is respected, −77.5 above −79.0, and the error shrinks to 1.5 eV, under 2 percent. Predicted first ionisation: 77.5 − 54.4 = 23.1 eV against 24.6 eV measured. Better trial functions, allowing the electrons to correlate their positions explicitly, reach −79.0 eV to many decimal places. The physics missing from the simple trial function is **correlation**: real electrons avoid each other beyond average screening, staying preferentially on opposite sides of the nucleus.

## Excited states and ionisation ladder

Excited helium has one electron in 1s and one promoted to 2s, 2p, and higher. Singlet-triplet splitting from Topic 5 applies: 1s2s triplet at 19.82 eV, singlet at 20.61 eV above ground. The promoted electron sees a nucleus screened by the inner 1s electron, effective charge near 1, so excited levels resemble hydrogen levels shifted by screening differences between s and p orbitals. Ionisation limit is 24.6 eV. Above it, He+ plus a free electron. The whole spectrum is screening plus exchange, two ideas from this sprint, applied with care.

Helium's chemical inertness follows directly. Ground state is a filled 1s shell, two electrons, singlet, tightly bound with ionisation energy 24.6 eV, the highest of any element. No low-energy empty orbital invites bonding, and removing or adding an electron is expensive. Helium does not form stable compounds under ordinary conditions. The noble-gas pattern starts here and repeats at neon, argon, and beyond, each time a shell closes.

> **Misconception:** "The variational energy −77.5 eV is wrong because it disagrees with experiment, so the method failed." Wrong. The method guarantees an upper bound and delivers one, with 2 percent error from a one-parameter guess. Knowing the direction of your error is engineering-grade information. A method with unknown error sign and similar magnitude would be far less useful.

## Worked examples

**Example 1 — no-repulsion estimate.** Ignoring electron repulsion, compute helium ground energy and first ionisation energy. Each electron: −Z^2 × 13.6 = −54.4 eV. Total −108.8 eV. First ionisation predicted: 108.8 − 54.4 = 54.4 eV. Measured: 24.6 eV. Error factor 2.2. Conclusion: repulsion is not a small correction in helium. Any model omitting it is qualitatively wrong about chemistry, since 54 eV ionisation would make helium absurdly inert even by noble-gas standards.

**Example 2 — variational optimum.** For a helium-like ion with Z = 3, Li+, find Z_eff and variational ground energy. Z_eff = 3 − 5/16 = 2.6875. E = −(2.6875)^2 × 27.2 = −7.223 × 27.2 = −196.5 eV. Measured Li+ ground energy is about −198.1 eV. Error 1.6 eV, under 1 percent. Screening fraction shrinks as Z grows, because nuclear attraction dominates repulsion more strongly. Check trend: Z = 2 error was 1.5 eV on 79 eV, about 1.9 percent. Higher Z, better relative accuracy. Consistent.

**Example 3 — orbital size.** Mean radius of a 1s electron is (3/2)a₀/Z_eff. For helium ground state, Z_eff = 1.6875: mean radius = 1.5 × 0.529/1.6875 = 0.470 Å. For He+, Z = 2 exactly: 1.5 × 0.529/2 = 0.397 Å. Removing one electron lets the other contract by about 16 percent, because screening disappears. Atomic sizes are not fixed properties of nuclei. They depend on electron occupancy through screening. Ionic radii tables in chemistry record exactly this effect.

## Calculation exercises

1. Compute the no-repulsion ground energy for Li+ (Z = 3, two electrons) and compare with the variational result −196.5 eV. How large is the repulsion effect?
2. Using E(Z_eff) from the text with Z = 2, evaluate E at Z_eff = 2.0 and Z_eff = 1.5. Confirm both lie above −77.5 eV.
3. Predicted first ionisation from the variational energy is 23.1 eV. Compute the percentage error against 24.6 eV.
4. For Be++ (Z = 4), find Z_eff and variational ground energy. Estimate first ionisation of Be++ by subtracting the Be+++ ground energy, −Z^2 × 13.6 eV with Z = 4.
5. Mean 1s radius for hydrogen is 1.5a₀ = 0.794 Å. Compute mean radius for He+ and for the helium variational state, and rank H, He, He+ by size.
6. Perturbation theory gave −74.8 eV, variational −77.5 eV, experiment −79.0 eV. State which results are guaranteed bounds and which are not, and why.
7. The 1s2s triplet lies 19.82 eV above ground, ionisation at 24.6 eV. How much energy binds the outer electron in the triplet state? Compare with hydrogen's 13.6 eV and explain via screening.
8. Screening constant is 5/16 = 0.3125 for helium-like ions in this model. What fraction of nuclear charge is screened for Z = 2, 3, and 10?

## Essay prompts

1. Helium has no exact solution, yet its energy is known to many decimal places. Explain the variational principle, why its error has a known sign, and what correlation adds beyond screening.
2. First ionisation of helium is 24.6 eV, second is 54.4 eV. Explain the difference using screening and repulsion, and connect it to helium's chemical inertness.
3. A student models helium as two independent Z = 2 hydrogen atoms and predicts ionisation at 54.4 eV. Identify every physical effect omitted, estimate each size, and state which approximation fixes which error.

## Solutions

1. No repulsion: 2 × (−9 × 13.6) = −244.8 eV. Variational: −196.5 eV. Repulsion and relaxation together raise energy by about 48 eV. Still large, though relatively smaller than in helium.
2. E(Z_eff) = [Z_eff^2 − 4Z_eff + 0.625Z_eff] × 27.2. At 2.0: [4 − 8 + 1.25] × 27.2 = −2.75 × 27.2 = −74.8 eV, matching perturbation theory, as it should. At 1.5: [2.25 − 6 + 0.9375] × 27.2 = −2.8125 × 27.2 = −76.5 eV. Both above −77.5 eV. Minimum confirmed.
3. Error = (24.6 − 23.1)/24.6 = 1.5/24.6 ≈ 6.1 percent. Larger than the total-energy error because ionisation is a small difference of large numbers. Common numerical trap.
4. Z_eff = 4 − 0.3125 = 3.6875. E = −(3.6875)^2 × 27.2 = −13.60 × 27.2 = −369.9 eV. Be+++ ground: −16 × 13.6 = −217.6 eV. Ionisation estimate: 369.9 − 217.6 = 152.3 eV. Measured value is about 153.9 eV. Close.
5. He+: 1.5 × 0.529/2 = 0.397 Å. He variational: 0.470 Å. H: 0.794 Å. Ranking largest to smallest: H, He, He+. More nuclear charge and less screening, smaller atom.
6. Variational −77.5 eV is a guaranteed upper bound on the true ground energy. Perturbation −74.8 eV happens to lie above experiment here but carries no such guarantee in general. Only the variational principle bounds the error direction.
7. Binding of outer electron: 24.6 − 19.82 = 4.78 eV. Far below hydrogen's 13.6 eV, because the inner 1s electron screens one proton almost completely, and the outer electron in 2s is farther out. Effective charge near 1, larger orbit, weaker binding.
8. Fraction screened = 0.3125/Z. Z = 2: 15.6 percent. Z = 3: 10.4 percent. Z = 10: 3.1 percent. Screening matters less for highly charged ions.

## Summary

Helium's Hamiltonian includes electron repulsion ke^2/r₁₂, which prevents exact solution. Ignoring repulsion gives −108.8 eV, perturbation theory −74.8 eV, and the variational method with effective charge Z_eff = Z − 5/16 = 1.69 gives −77.5 eV, against the measured −79.0 eV. Screening, partial cancellation of nuclear charge by other electrons, is the physical content of Z_eff. Remaining error is correlation. Ground state is a filled 1s singlet shell, ionisation 24.6 eV, explaining helium's inertness. Excited states split into singlet and triplet families by exchange.

**What you can now do:** set up the helium Hamiltonian, estimate its energy three ways and judge each error, apply the variational principle with a screening parameter, and explain ionisation energies and atomic sizes through screening.

Forward link: Topic 7 generalises screening and exclusion to many electrons. Shell filling order, the Aufbau principle, and the periodic table follow.
