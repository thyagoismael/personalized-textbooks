# Topic 1 — The Coulomb Problem in Spherical Coordinates

A hydrogen discharge tube glows pink-red. Through a cheap diffraction grating you see a few sharp lines, not a rainbow. One bright red line sits near 656 nm. That discreteness is the fact to explain. A classical electron spiralling into a proton would emit a continuous smear and collapse in about 10^-11 s. Real hydrogen does neither. The Schrödinger equation, solved for one electron attracted to one proton, predicts the line positions, the size of the atom, and the shapes chemists call orbitals. This sprint does that solution at the level an engineer needs: use the results, know where they come from, and know their limits.

## The system and its approximations

**Hydrogen atom**, in this sprint, means one electron of mass m_e and charge −e bound to one proton of charge +e. The proton is about 1836 times heavier than the electron, so we first treat the proton as a fixed centre of force. We also ignore relativity, spin, and the magnetic interaction between electron and proton. Those corrections are real and measurable, but they shift energies by parts in 10^4 or less. The main structure comes from non-relativistic quantum mechanics alone.

The **Coulomb potential energy** of the electron at distance r from the proton is

$$ V(r) = − (1/(4π ε₀)) (e^2/r) $$

Here ε₀ = 8.85 × 10^-12 C^2/(N m^2). The minus sign matters. Zero energy is defined for electron and proton infinitely far apart and at rest. Bound states have E < 0. You must supply energy to ionize the atom. At r = 0.053 nm, roughly the atomic size, V is about −27.2 eV. Kinetic energy will be positive and about half that magnitude in the ground state, giving total energy near −13.6 eV. Keep those numbers. They set the chemical energy scale: bonds are a few electronvolts, visible photons are 1.7 eV to 3.1 eV, and thermal energy kT at room temperature is only about 0.025 eV. That is why atoms do not fall apart on a hot day in an equatorial town, and why visible light can drive chemistry but room-temperature heat usually cannot ionize hydrogen.

The **time-independent Schrödinger equation** for a stationary state of energy E is

$$ − ((h/(2π))^2/(2 m_e)) ∇^2 ψ + V(r) ψ = E ψ $$

The symbol ψ is the **wavefunction**. |ψ|^2 is probability per unit volume of finding the electron at that point, if you measure position. ∇^2 is the Laplacian, the sum of second derivatives. It encodes kinetic energy. The equation is an eigenvalue problem: only certain E values admit solutions that stay finite everywhere and can be normalized so total probability is one. Those allowed E values are the energy levels. Quantization is not added by hand. It falls out of boundary conditions, exactly as only certain standing waves fit on a guitar string.

## Why spherical coordinates

Cartesian coordinates x, y, z suit boxes. The Coulomb potential depends only on distance from the proton, not direction. That **spherical symmetry** demands coordinates matched to it. **Spherical coordinates** are r, the distance from the proton; θ, the polar angle from the +z axis, running 0 to π; and φ, the azimuthal angle around the z axis, running 0 to 2π. Conversion is x = r sin θ cos φ, y = r sin θ sin φ, z = r cos θ. A point is fixed by how far out it is and which direction it lies in.

The volume element, the small volume corresponding to dr, dθ, dφ, is

$$ dV = r^2 sin θ dr dθ dφ $$

The r^2 factor will matter constantly. Even if |ψ|^2 is largest at the nucleus, the volume of a thin spherical shell grows as r^2, so the probability of finding the electron in that shell is zero at r = 0 and peaks at some finite radius. Confusing probability density with shell probability is the most common error in this sprint. Topic 5 is built on it.

In spherical coordinates the Laplacian splits into a radial part and an angular part:

$$ ∇^2 ψ = (1/r^2) ∂/∂r (r^2 ∂ψ/∂r) + (1/(r^2 sin θ)) ∂/∂θ (sin θ ∂ψ/∂θ) + (1/(r^2 sin^2 θ)) ∂^2ψ/∂φ^2 $$

You are not required to derive this. You are required to read its structure. The first term involves only r derivatives. The other two involve only angles, scaled by 1/r^2. That structure is what makes separation of variables possible in Topic 2. The 1/r^2 angular term will reappear as a centrifugal barrier that keeps electrons with angular momentum away from the nucleus.

## Boundary conditions that create quantization

Three conditions select the physical solutions. First, ψ must be finite everywhere, including r = 0 and θ = 0 or π. Second, ψ must be single-valued: φ and φ + 2π are the same point, so ψ must return to itself after a full turn. Third, ψ must be normalizable:

$$ ∫_{0}^{∞} ∫_{0}^{π} ∫_{0}^{2π} |ψ|^2 r^2 sin θ dφ dθ dr = 1 $$

For bound states E < 0, ψ must decay fast enough as r → ∞ that this integral converges. Try an arbitrary negative E and the radial solution generally blows up at large r or at the origin. Only discrete E values avoid both failures. For E ≥ 0 the electron is unbound, the spectrum is continuous, and any energy is allowed. A free electron passing a proton can have 0.1 eV or 0.137 eV. A bound electron cannot have just any energy. That contrast, discrete below zero and continuous above zero, is the whole spectroscopic story.

Scale check: confining the electron to size a gives kinetic energy near (h/(2π))^2/(2 m_e a^2), growing as 1/a^2, while potential energy grows in magnitude only as 1/a. Their competition gives a minimum near 0.053 nm and −13.6 eV. Squeezing costs kinetic energy. That is why the atom is stable and finite.

> **Misconception:** "The electron orbits the proton like a planet, and quantum mechanics just restricts the allowed orbits." Wrong. The ground state has zero orbital angular momentum, which no orbit can have, and |ψ|^2 is spherically symmetric, spread over all directions at once. There is no trajectory, no definite position between measurements, and no plane of orbit. Bohr's orbit model got hydrogen energies right by accident of mathematics. Its picture of the atom is false, and it fails for every atom with more than one electron.

## Worked examples

**Example 1 — potential energy at atomic size.** Compute V at r = 5.29 × 10^-11 m. Use e^2/(4π ε₀) = 1.44 eV nm, a constant worth memorizing. Then V = −1.44 eV nm / 0.0529 nm = −27.2 eV. Check: ground-state total energy is −13.6 eV, so kinetic energy must be +13.6 eV. Potential is twice total, kinetic is minus total. That ratio holds for any Coulomb bound state and is called the virial result.

**Example 2 — thermal energy versus ionization.** At T = 310 K, kT = (8.62 × 10^-5 eV/K)(310 K) = 0.0267 eV. Ionization needs 13.6 eV, about 510 times larger. The Boltzmann factor exp(−510) is effectively zero. Conclusion: hot air does not ionize hydrogen. A flame or an electric discharge does it by other means, collisions with fast electrons, not by average thermal energy.

**Example 3 — shell volume.** Compare volumes of shells of thickness dr = 0.001 nm at r = 0.01 nm and r = 0.05 nm. Shell volume is 4π r^2 dr. Ratio = (0.05/0.01)^2 = 25. Even if probability density at the smaller radius is several times larger, the larger shell can still contain more total probability. Density and shell probability are different quantities. State which one you mean, every time.

## Calculation exercises

1. Compute V(r) in electronvolts at r = 0.10 nm and r = 0.20 nm, using e^2/(4π ε₀) = 1.44 eV nm.
2. An electron is bound with total energy −3.4 eV. Using the virial ratio from Example 1, give its average kinetic and potential energies.
3. Compute kT in electronvolts at 300 K, 1000 K, and 5800 K, the Sun's surface temperature. Compare each with 13.6 eV.
4. A photon of wavelength 656 nm has energy hc/λ with hc = 1240 eV nm. Compute it. Which energy difference in hydrogen might it match, given levels near −13.6 eV, −3.4 eV, and −1.51 eV?
5. Write x, y, z for r = 2.0 units, θ = 90°, φ = 0°, and again for θ = 0°. State where each point sits.
6. The volume element is r^2 sin θ dr dθ dφ. Integrate it over all θ and φ at fixed r to get the shell volume element. Show the factor 4π r^2 dr appears.
7. Estimate atomic size by minimizing E(a) = (h/(2π))^2/(2 m_e a^2) − e^2/(4π ε₀ a). Set dE/da = 0 and solve for a symbolically. You may quote the numerical result 5.29 × 10^-11 m if arithmetic stalls, but show the derivative.
8. An unbound electron has E = +2.0 eV far from a proton. It later emits a photon and settles into the ground state at −13.6 eV. What photon energy results, and is the initial spectrum discrete or continuous?

## Essay prompts

1. Explain, without orbits, why hydrogen has a stable finite size. Use the competition between kinetic energy growing as 1/a^2 and potential energy as 1/a, and state what would happen to matter if kinetic energy grew only as 1/a.
2. Why are spherical coordinates not merely a convenience here but the coordinates the symmetry of the problem dictates? Name one physical consequence of spherical symmetry you expect before solving, and say how you would test it.
3. A classmate says bound-state quantization is imposed because electrons "prefer" certain energies. Correct this using boundary conditions and normalizability, with the guitar-string analogy and one place where that analogy breaks.

## Solutions

1. V(0.10 nm) = −1.44/0.10 = −14.4 eV. V(0.20 nm) = −1.44/0.20 = −7.2 eV. Doubling r halves the magnitude.
2. Average kinetic energy = +3.4 eV. Average potential energy = −6.8 eV. Sum: −3.4 eV. Correct.
3. kT at 300 K = 0.0259 eV. At 1000 K = 0.0862 eV. At 5800 K = 0.50 eV. All far below 13.6 eV, yet the Sun ionizes much hydrogen through the high-energy tail of the distribution and low density, not the average.
4. E = 1240/656 = 1.89 eV. Differences: −1.51 − (−3.4) = 1.89 eV. The red line is a drop from the −1.51 eV level to the −3.4 eV level.
5. θ = 90°, φ = 0°: x = 2.0, y = 0, z = 0, on the +x axis. θ = 0°: x = 0, y = 0, z = 2.0, on the +z axis.
6. ∫_{0}^{π} sin θ dθ = 2 and ∫_{0}^{2π} dφ = 2π. Product with r^2 dr gives 4π r^2 dr, the area of a sphere times thickness.
7. dE/da = −(h/(2π))^2/(m_e a^3) + e^2/(4π ε₀ a^2) = 0 gives a = 4π ε₀ (h/(2π))^2/(m_e e^2) = 5.29 × 10^-11 m. This length is the Bohr radius, Topic 4.
8. Photon energy = 2.0 − (−13.6) = 15.6 eV. Initial energies form a continuum, E ≥ 0, so capture photons form a continuous spectrum above 13.6 eV, not sharp lines.

## Summary

Hydrogen is one electron in a Coulomb potential V(r) = −e^2/(4π ε₀ r), zero at infinity, bound states at E < 0. Spherical symmetry dictates spherical coordinates r, θ, φ, with volume element r^2 sin θ dr dθ dφ. The Schrödinger equation plus finiteness, single-valuedness, and normalizability select discrete bound energies and a continuum above zero. Atomic size near 0.053 nm and ground energy near −13.6 eV follow from kinetic energy resisting confinement. There are no orbits.

**What you can now do:** set up the hydrogen problem, convert coordinates, compute Coulomb energies in electronvolts, compare atomic, photon, and thermal scales, and explain stability and quantization without invoking trajectories.

Forward link: Topic 2 separates the equation into radial and angular parts, which is where the quantum numbers come from.
