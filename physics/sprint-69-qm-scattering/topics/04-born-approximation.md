# Topic 4 — The Born Approximation

An electron flies past an atom. The atom's field bends its path slightly. Most electrons deflect by a small angle.

Solving this exactly is hard. But if the deflection is small, approximate: pretend the electron travels almost straight, and compute the small scattered wave produced by the potential acting on the undisturbed incoming wave. That is the Born approximation, named after Max Born.

It is the first term of a systematic expansion. Weak potential or fast particle: good. Strong potential or slow particle: it fails. Knowing when it works is as important as the formula.

## The scattering problem as an integral equation

A particle of mass m and energy E scatters from a localized potential V(**r**), appreciable only near the target. The time-independent Schrödinger equation is

$$ -(h/(2\pi))^2/(2m) ∇^2 \psi + V(**r**)\psi = E\psi $$

Here \psi is the wavefunction, ∇^2 the Laplacian (wave curvature), and h/(2\pi) the reduced Planck constant. Define the wave number k by E = (h/(2\pi))^2 k^2/(2m). Rearranging gives

$$ (∇^2 + k^2)\psi = (2m/(h/(2\pi))^2) V(**r**)\psi $$

The left side describes a free wave. The right side is the disturbance caused by the potential. If V were zero, the solution would be the incident plane wave \psi_0 = e^{i**k**·**r**}, travelling in the direction of the vector **k**.

To solve with V present, use a Green function. A Green function G is the response of the free-wave operator to a point source. It satisfies (∇^2 + k^2)G = \delta(**r** - **r**'), where \delta is the Dirac delta, a spike at one point. The outgoing solution is

$$ G(**r**, **r**') = -e^{ik|**r**-**r**'|}/(4\pi|**r**-**r**'|) $$

"Outgoing" means waves travel away from the source point **r**', which is what scattering produces. Using G, the differential equation becomes an integral equation:

$$ \psi(**r**) = e^{i**k**·**r**} - (m/(2\pi (h/(2\pi))^2)) ∫ e^{ik|**r**-**r**'|}/|**r**-**r**'| V(**r**')\psi(**r**') d^3r' $$

In words: the total wave equals the incident wave plus waves radiated from every point **r**' in the target, each with strength proportional to V(**r**')\psi(**r**'). The equation is exact but implicit: \psi appears on both sides.

## The Born approximation: one iteration

The Born approximation cuts this knot. Inside the integral, replace the unknown \psi(**r**') by the incident plane wave e^{i**k**·**r**'}. Physically: the potential is weak enough that the wave inside the target is barely changed. The scattered wave is then computed from the undisturbed wave.

This is the first Born approximation. Iterating again gives the second, and so on: the Born series. Each term adds one more interaction with the potential. It is useful only if the terms shrink.

Now extract the scattering amplitude. Far from the target, r is much larger than the target size. Then |**r** - **r**'| ≈ r - **n̂**·**r**', where **n̂** is the unit vector pointing from target to detector. The scattered wave takes the standard form f(\theta) e^{ikr}/r, with amplitude

$$ f(\theta) = -(m/(2\pi (h/(2\pi))^2)) ∫ e^{-i**q**·**r**'} V(**r**') d^3r' $$

This is the central formula. The scattering amplitude is, up to a constant factor, the Fourier transform of the potential. A Fourier transform decomposes a function into wave components of different spatial frequencies. Here it tells us how much of the potential has the spatial variation needed to deflect the particle by angle \theta.

## Momentum transfer

The vector **q** is the momentum transfer divided by h/(2\pi). Precisely, if **k** is the incoming wave vector and **k**' = k**n̂** is the outgoing wave vector, then

$$ **q** = **k**' - **k** $$

For elastic scattering, the particle keeps its energy, so |**k**'| = |**k**| = k. Only the direction changes, by the scattering angle \theta. Geometry then gives

$$ q = 2k sin(\theta/2) $$

Check the extremes. Forward scattering, \theta = 0, gives q = 0: no momentum change. Backscattering, \theta = 180 degrees, gives q = 2k: the momentum reverses, the largest possible change. Small angle means small q. Large angle means large q.

The physical momentum change is (h/(2\pi))**q**. Large q means a hard kick, and probing small distances: the Fourier transform at large q is sensitive to fine structure in V. Shorter wavelength, finer detail, as in microscopy.

## Spherically symmetric potentials

Many potentials depend only on distance from the centre: V(**r**') = V(r'). Then the angular part of the Fourier integral can be done once and for all. The result is

$$ f(q) = -(2m/((h/(2\pi))^2 q)) ∫_0^∞ V(r) sin(qr) r dr $$

Note that f depends on the angle only through q. The integral over r is explicit: the potential at radius r, weighted by sin(qr) and by r, integrated over all radii.

A standard example is the Yukawa potential, V(r) = g e^{-\mu r}/r. Here g sets the strength and 1/\mu sets the range: the potential dies off beyond distance 1/\mu. It models a force carried by a massive particle, and also a screened electric field. The integral is elementary, giving

$$ f(q) = -(2mg/(h/(2\pi))^2) / (q^2 + \mu^2) $$

The amplitude is largest at q = 0 and falls as q grows, with width set by \mu: longer range, narrower forward peak. In the limit \mu → 0 this becomes the Coulomb potential, and f diverges in the forward direction. That divergence is real physics: a long-range force deflects even distant particles slightly, so the total cross section is infinite.

## Form factors: seeing inside the target

Often the target is not a point but an extended distribution, for example electric charge spread over a nucleus or an atom. Scattering then measures its shape through a form factor. The form factor F(q) is the Fourier transform of the normalized density of the target:

$$ F(q) = ∫ e^{-i**q**·**r**'} \rho(**r**') d^3r' $$

where \rho is the density, normalized so its integral over all space is 1. At q = 0, the exponential is 1, so F(0) = 1. The particle's wavelength is too long to see any structure; the target looks like a point. As q grows, contributions from different parts of the target acquire different phases and partly cancel. So |F(q)| falls. The rate of fall measures the size: a bigger target loses coherence at smaller q.

The measured cross section is the point-target cross section multiplied by |F(q)|^2. This is how electron scattering mapped charge inside nuclei and later revealed point-like quarks inside protons: at very large q, |F(q)| stopped falling as fast as an extended object requires. Something small and hard was inside.

For a Gaussian density, \rho proportional to e^{-r^2/a^2} with size a, F(q) = e^{-q^2a^2/4}, falling smoothly. A uniform sphere gives zeros, like a diffraction pattern. The shape of |F(q)|^2 fingerprints the shape of the target.

## When is the Born approximation valid?

The approximation assumed the scattered wave inside the target is small. For depth V_0 and range a, two regimes matter.

Fast particle: if the kinetic energy is much larger than the potential depth, E much greater than |V_0|, the particle rushes through and is barely disturbed. Born works well, especially at small and moderate angles.

Weak potential: even at low energy, if m|V_0|a^2/(h/(2\pi))^2 much less than 1, the potential is too feeble to distort the wave much. The dimensionless combination m|V_0|a^2/(h/(2\pi))^2 compares the potential energy with the kinetic energy of a particle confined to size a. If it is small, Born works.

It fails when the potential supports bound states or resonances. A resonance is a sharp enhancement at a particular energy, when the particle lingers inside the target. First Born knows nothing of lingering. It also fails at low energy for typical atomic and nuclear potentials, and can fail at large angles even when it works forward: a hard kick from one weak interaction is rare.

There is a clean internal check. For a real potential, the first Born amplitude at q = 0 is real: the exponential is 1 and V is real, so the integral is real. Then Im f(0) = 0. But the optical theorem says \sigma_{tot} = (4\pi/k) Im f(0), and the Born cross section is not zero. Contradiction. The resolution: first Born violates unitarity slightly. The imaginary part of f(0) appears only in second Born order. This tells us the size of the error. If second-order effects are small, the violation is small and the approximation is consistent. If they are not, trust nothing.

> **Misconception:** The Born approximation means the particle does not interact. It does interact, exactly once. The potential acts on the incident wave and produces the scattered wave. What is neglected is the back-action: the scattered wave re-scattering inside the target, and the distortion of the wave while inside.

## Worked examples

**Example 1.** An electron has wave number k = 10 nm^{-1}. Find q for scattering angles 60 degrees and 180 degrees.

$$ q = 2ksin(\theta/2) = 2(10)sin(30°) = 10 nm^{-1} $$

For backscattering, q = 2(10)sin(90°) = 20 nm^{-1}. The corresponding length scale probed is roughly 1/q: about 0.10 nm at 60 degrees, 0.050 nm at 180 degrees.

**Example 2.** A neutron scatters from a Yukawa potential with g = 10 MeV fm and \mu = 0.50 fm^{-1}. For a neutron, (h/(2\pi))^2/(2m) ≈ 20.7 MeV fm^2. Find f at q = 0 and at q = 1.0 fm^{-1}.

Rewrite the Yukawa result as f(q) = -(g/20.7  MeV fm^2)/(q^2 + \mu^2), with q and \mu in fm^{-1}. At q = 0:

$$ f(0) = -(10/20.7)/(0.25) fm ≈ -1.9 fm $$

At q = 1.0 fm^{-1}: f = -(10/20.7)/(1.0 + 0.25) ≈ -0.39 fm. The differential cross section there is |f|^2 ≈ 0.15 fm^2 per steradian. The amplitude fell by a factor of about 5, so the cross section fell by about 25.

**Example 3.** A target has Gaussian density with size a = 0.10 nm. Find the form factor at q = 10 nm^{-1} and q = 30 nm^{-1}, and the factor by which the cross section is reduced.

F(q) = e^{-q^2a^2/4}. At q = 10 nm^{-1}: q^2a^2/4 = (100)(0.010)/4 = 0.25, so F = e^{-0.25} ≈ 0.78. Cross section factor |F|^2 ≈ 0.61. At q = 30 nm^{-1}: q^2a^2/4 = (900)(0.010)/4 = 2.25, so F = e^{-2.25} ≈ 0.11, and |F|^2 ≈ 0.011. Tripling q cut the cross section by a factor of about 55 relative to a point target. The target's size is being resolved.

## Exercises

1. A particle has k = 4.0 nm^{-1} and scatters at \theta = 90 degrees. Find q.
2. The momentum transfer is q = 10 nm^{-1}. Using h/(2\pi) = 1.055 × 10^{-34} J s, find the magnitude of the momentum change in kg m/s.
3. For a Yukawa potential with \mu = 0.50 fm^{-1}, find the ratio f(q)/f(0) at q = 1.5 fm^{-1}.
4. A Gaussian target has a = 0.050 nm. Find F(q) at q = 20 nm^{-1}.
5. Two potentials have m|V_0|a^2/(h/(2\pi))^2 equal to 0.050 and 3.0. For which is first Born trustworthy at low energy? Why?
6. A Born calculation gives f = 0.50 fm at some angle. Find d\sigma/d\Omega in fm^2 per steradian and in millibarn per steradian. Use 1 fm^2 = 10 millibarn.

### Solutions

1. q = 2(4.0)sin(45°) = 8.0 × 0.707 ≈ 5.7 nm^{-1}.
2. Momentum change = (h/(2\pi))q = (1.055 × 10^{-34})(10 × 10^{9}) ≈ 1.1 × 10^{-24} kg m/s.
3. f(q)/f(0) = \mu^2/(q^2 + \mu^2) = 0.25/(2.25 + 0.25) = 0.10. The amplitude is one tenth of its forward value.
4. q^2a^2/4 = (400)(0.0025)/4 = 0.25. So F = e^{-0.25} ≈ 0.78.
5. The value 0.050 is much less than 1, so that potential barely distorts the wave and Born is trustworthy. The value 3.0 is not small; the wave inside is strongly changed, bound states or resonances may exist, and first Born is not reliable.
6. d\sigma/d\Omega = |f|^2 = 0.25 fm^2 per steradian = 2.5 millibarn per steradian.

## Essay prompts

1. The Born amplitude is a Fourier transform of the potential. Explain why large-angle scattering probes small distances inside the target, using the relation between q, angle, and length scale.
2. First Born gives Im f(0) = 0 for a real potential, yet a nonzero cross section. Explain the conflict with the optical theorem, and what it reveals about the order at which probability conservation is restored.
