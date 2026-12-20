# Topic 8 — Radiation from Accelerated Charges

A charge in uniform motion carries its field with it and radiates nothing. A charge that accelerates shakes its field, and the shake propagates away at c carrying energy: radiation. This topic introduces the Larmor formula for radiated power, its relativistic generalization, the beaming of radiation from fast charges, and the main mechanisms — bremsstrahlung, synchrotron radiation, and antenna emission — at the level of scaling laws and estimates.

## Velocity fields and acceleration fields

The field of a moving charge separates into two parts with different distance dependence. The velocity field, Topic 5's pancake, falls as 1/r² and stays attached to the charge. The acceleration field falls as 1/r, is transverse to the line of sight, and carries energy to infinity: its Poynting flux falls as 1/r², so total power through a large sphere is constant. Only the 1/r part is radiation. For a non-relativistic charge with acceleration a, the radiation field at distance r and angle θ to a has magnitude E(rad) = qa sinθ/(4πε₀c²r), zero along the acceleration axis and maximum perpendicular to it, with B(rad) = E(rad)/c perpendicular to both. Integrating the Poynting flux over a sphere gives the Larmor formula:

$$ P = q²a²/(6πε₀c³) $$

For an electron, P = 5.7×10⁻⁵⁴ a² watts with a in m/s². The a² dependence and the 1/c³ suppression explain both why radiation is usually negligible in mechanics and why it dominates when accelerations are extreme. An electron in an electric field of 1.0×10⁶ V/m accelerates at a = eE/mₑ = 1.76×10¹⁷ m/s² and radiates P = 5.7×10⁻⁵⁴ × (1.76×10¹⁷)² = 1.8×10⁻¹⁹ W, while gaining power eEv that dwarfs this at any macroscopic speed. Radiation reaction — the back-action of the emitted field on the charge — is correspondingly tiny except in the most violent settings; the classical timescale for it, τ₀ = e²/(6πε₀mₑc³) = 6.3×10⁻²⁴ s, is shorter than any classical process, signalling where classical theory breaks down.

## The relativistic generalization

Larmor's formula generalizes covariantly: radiated power is a Lorentz invariant (energy and time transform together), and a² is replaced by the invariant square of the four-acceleration. The result, the Liénard formula, for velocity v and acceleration a, is

$$ P = (q²γ⁶/(6πε₀c³)) (a² − (v × a)²/c²) $$

Two cases matter. Acceleration parallel to velocity (linear accelerator): P = (q²/(6πε₀c³))γ⁶a²(1 − β²) = (q²/(6πε₀c³))γ⁴a² in terms of lab acceleration a; but expressed through the force, since parallel acceleration is suppressed by γ³ for a given force, linear acceleration radiates feebly. Acceleration perpendicular to velocity (circular motion in a magnet): P = (q²/(6πε₀c³))γ⁴a² with a = v²/ρ for bending radius ρ. The γ⁴ growth at fixed radius is brutal and shapes accelerator design: electrons, with small mass and hence large γ at given energy, radiate enormously in rings, while protons at the same energy radiate less by the mass ratio to the fourth power, (mₚ/mₑ)⁴ ≈ 1.1×10¹³.

Synchrotron radiation quantifies this. An electron of energy E in a bending magnet of radius ρ loses per turn U₀ ≈ 88.5 × E⁴/ρ keV, with E in GeV and ρ in metres. A 1.0 GeV electron (γ ≈ 1957) in a ρ = 10 m ring loses 88.5 × 1.0/10 = 8.9 keV per turn, easily replaced by radio-frequency cavities. At 100 GeV in the same ring the loss would be 88.5 × 10⁸/10 keV = 885 MeV per turn — nearly 1 percent of the beam energy every revolution — which is why high-energy electron machines are linear or enormous, and why proton rings reached the highest energies. The same radiation, harnessed, is the synchrotron light source: bright, tunable X-rays from electrons deliberately bent.

## Beaming and spectrum

Relativistic motion beams radiation forward. In the charge's rest frame the radiation pattern is the dipole sin²θ of Larmor; transforming angles to the lab concentrates emission into a cone of half-angle about 1/γ around the velocity. A γ = 1000 electron radiates into a cone of 1.0×10⁻³ rad, and an observer sees a brief flash each time the cone sweeps past, Doppler-shifted to frequencies of order γ³ times the orbital frequency. This is why synchrotron spectra extend to X-rays although the orbital frequency is megahertz: γ³ = 10⁹ lifts MHz to 10¹⁵ Hz and beyond. Bremsstrahlung — radiation when a charge is deflected by a nucleus or another charge — is the same physics with a Coulomb acceleration: it produces the continuous X-ray spectrum of an X-ray tube, with maximum photon energy equal to the electron's kinetic energy. Antenna radiation is the collective, non-relativistic limit: oscillating charges in a conductor, each radiating by Larmor, coherently summing to the broadcast field.

Radiation also sets limits. A charge cannot be accelerated without paying the Larmor tax; in strong laser fields and in astrophysical jets the tax dominates the energy budget. And the classical formulas fail when photon energies approach the particle energy, where quantum recoil matters — the boundary of this sprint's classical, relativistic treatment.

> **Misconception:** Any moving charge radiates, since its field changes at a fixed observation point. Uniform motion radiates nothing: the field pattern translates rigidly, the 1/r² velocity field carries no net flux to infinity, and in the rest frame the situation is static. Radiation requires acceleration — a change in velocity — and the invariant Liénard power is zero exactly when four-acceleration is zero. A charge moving in a circle at constant speed radiates continuously, because its velocity direction, hence its four-velocity, changes.

## Worked examples

**Example 1 — Larmor power in an atom, classically.** Model a classical hydrogen electron in a circular orbit of radius 5.3×10⁻¹¹ m at speed 2.2×10⁶ m/s. Centripetal acceleration a = v²/r = (4.84×10¹²)/(5.3×10⁻¹¹) = 9.1×10²² m/s². Larmor power P = 5.7×10⁻⁵⁴ × (9.1×10²²)² = 5.7×10⁻⁵⁴ × 8.3×10⁴⁵ = 4.7×10⁻⁸ W. Orbital energy is 13.6 eV = 2.18×10⁻¹⁸ J, so the electron would spiral in within roughly E/P ≈ 4.6×10⁻¹¹ s. Classical atoms collapse almost instantly — the crisis that quantum mechanics resolved by forbidding radiation from stationary states. The estimate's failure is one of the most productive in physics.

**Example 2 — Synchrotron loss.** An electron storage ring has E = 3.0 GeV and bending radius ρ = 25 m. Loss per turn U₀ = 88.5 × 81/25 = 287 keV. With beam current 0.30 A, the radiated power is P = U₀ × I/e in electron-volts per second: 287×10³ eV per electron per turn, and 0.30 C/s of electrons is 0.30/1.602×10⁻¹⁹ = 1.87×10¹⁸ electrons per second passing a point, each losing 287 keV = 4.6×10⁻¹⁴ J per turn. If the revolution frequency is such that each electron turns once per microsecond-scale period, the total is more directly P = (U₀ in volts) × I = 287×10³ V × 0.30 A = 86 kW. That power must be supplied by RF cavities and removed as heat from vacuum chamber walls — synchrotron radiation is an engineering load, not a footnote. γ for 3.0 GeV is 3000/0.511 = 5870, so the radiation cone is 1/γ = 1.7×10⁻⁴ rad.

**Example 3 — Linear versus circular.** An electron at γ = 1000 is accelerated by a force F, first parallel to v, then perpendicular. Longitudinal inertia is γ³m, so parallel lab acceleration is a = F/(γ³m); transverse inertia is γm, so perpendicular acceleration is F/(γm), a factor γ² larger. Insert into Liénard: parallel, P ∝ γ⁶a² = γ⁶F²/(γ⁶m²) = F²/m² times the Larmor coefficient; perpendicular, P ∝ γ⁴a² = γ⁴F²/(γ²m²) = γ²F²/m² times the coefficient. At equal applied force, circular acceleration radiates γ² = 10⁶ times more power than linear acceleration. That single factor explains the architecture of high-energy physics: electrons, reaching γ = 1000 at only 511 MeV, are accelerated in straight lines at the highest energies, while protons, with γ = 1000 only near 1 TeV, can afford rings.

## Exercises

1. An electron accelerates at a = 1.0×10²⁰ m/s² non-relativistically (instantaneously). Find Larmor power. How long to radiate 1.0 eV at this rate?
2. A proton and electron have the same kinetic energy 1.0 GeV and bend in the same radius. Estimate the ratio of synchrotron powers using the mass-ratio scaling at fixed energy, (mₚ/mₑ)⁴ with mₚ/mₑ = 1836. (Careful: the scaling holds at fixed energy and radius.)
3. An electron ring: E = 6.0 GeV, ρ = 50 m. Find U₀ per turn in keV and the RF power needed for 0.10 A beam current.
4. A charge at γ = 50 radiates. Estimate the beaming cone half-angle in degrees, and the Doppler factor for forward emission, about 2γ.
5. In an X-ray tube, electrons strike a target at 50 kV. What is the maximum bremsstrahlung photon energy and corresponding wavelength? Use hc = 1240 eV·nm.
6. Show that for perpendicular acceleration the Liénard formula gives P proportional to γ⁴a², and for parallel acceleration P proportional to γ⁴a² also in lab variables, then explain why linacs still radiate less for a given accelerating force.

### Solutions

1. P = 5.7×10⁻⁵⁴ × 10⁴⁰ = 5.7×10⁻¹⁴ W. One eV is 1.602×10⁻¹⁹ J, so t = 1.602×10⁻¹⁹/5.7×10⁻¹⁴ = 2.8×10⁻⁶ s.
2. Ratio P(electron)/P(proton) ≈ 1836⁴ = (1836²)² = (3.37×10⁶)² ≈ 1.1×10¹³. Electrons radiate ten trillion times more at the same energy and radius — the reason electron rings hit an energy wall.
3. U₀ = 88.5 × 6⁴/50 = 88.5 × 1296/50 = 2294 keV ≈ 2.3 MeV per turn. RF power = 2.294×10⁶ V × 0.10 A = 2.3×10⁵ W = 230 kW.
4. Cone half-angle 1/γ = 0.020 rad = 1.15 degrees. Forward Doppler factor about 2γ = 100: photons emitted forward are shifted up in frequency by roughly two orders of magnitude relative to the rest frame.
5. Maximum photon energy equals electron kinetic energy: 50 keV. Wavelength λ = 1240/50000 nm = 0.0248 nm = 24.8 pm, hard X-rays.
6. Perpendicular: |v × a| = va, so a² − (v × a)²/c² = a²(1 − β²) = a²/γ², giving P ∝ γ⁶a²/γ² = γ⁴a². Parallel: v × a = 0, giving P ∝ γ⁶a² in lab variables. At equal force, however, a(parallel) = F/(γ³m) while a(perpendicular) = F/(γm), so P(parallel) ∝ F²/m² and P(perpendicular) ∝ γ²F²/m²: circular acceleration radiates γ² times more for the same force. Linacs win because longitudinal inertia γ³m suppresses the acceleration a given force produces.

## Essay prompts

1. Classical physics predicts atoms collapse in about 10⁻¹⁰ s by Larmor radiation. Reconstruct the estimate, explain why no classical fix works, and state what quantum mechanics changes about radiation from stationary states.
2. Synchrotron radiation is both the obstacle that ended electron storage rings at high energy and the product sold by light sources. Explain the γ⁴ scaling, the beaming, and the spectrum, and why protons escape the obstacle by a factor of about 10¹³.
