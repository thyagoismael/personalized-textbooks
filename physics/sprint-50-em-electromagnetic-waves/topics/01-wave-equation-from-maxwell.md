# Topic 1 — The Wave Equation from Maxwell's Equations

Shake one end of a rope and a disturbance travels along it, although no piece of rope travels to the far end. Now remove the rope. Can a disturbance in the electric and magnetic fields travel through empty space, carrying energy, with no material medium at all? A phone signal crossing a room, sunlight crossing 150 million kilometres of near-vacuum, and a radar pulse bouncing off an aircraft all say yes. This topic shows that Maxwell's equations, written for charges, currents, and induction, already contain that wave. Nothing extra is added. The wave is a consequence, not a new postulate.

In the previous sprint you met the four Maxwell equations. Here we use them in the simplest region: vacuum, no charges, no currents. That restriction is not a toy. It is the region between a transmitting antenna and your phone, between the Sun and Earth, and inside a good optical fibre to a first approximation.

## Maxwell's equations in vacuum, no sources

In a region with charge density ρ = 0 and current density J = 0, the differential form is:

$$ ∇·E = 0,        ∇·B = 0 $$

$$ ∇×E = −∂B/∂t,        ∇×B = μ₀ε₀ ∂E/∂t $$

Definitions, fixed once for the whole sprint. **E** is the electric field, unit volt per metre, V/m, equivalently newton per coulomb. **B** is the magnetic field, unit tesla, T. **ε₀** = 8.854 × 10⁻¹² C²/(N·m²) is the permittivity of free space. **μ₀** = 4π × 10⁻⁷ T·m/A, approximately, is the permeability of free space. The symbol ∇· means divergence, net outflow per volume. ∇× means curl, circulation per area. ∂/∂t is a partial derivative: rate of change with time at a fixed point in space.

Read the two curl equations as a coupled machine. A changing B produces a curled E: that is Faraday's law. A changing E produces a curled B: that is the Ampère–Maxwell law, with the displacement-current term μ₀ε₀ ∂E/∂t doing the work when no real current flows. Each field, by changing, regenerates the other. That mutual regeneration is the engine of the wave. If the displacement term were missing, a changing E in empty space would produce no B, the chain would break, and there would be no light. Maxwell added that term for consistency with charge conservation; it predicted waves travelling at a speed that turned out to be the measured speed of light.

> **Misconception:** "An electromagnetic wave needs charges moving at every point along its path, like electrons travelling from transmitter to receiver." No. Charges in the antenna launch the wave and charges in the receiver respond to it, but in between, in vacuum, only E and B are present. The fields sustain each other. No electron makes the trip.

## Taking the curl of Faraday's law

We want one equation for E alone, with B eliminated. Take the curl of both sides of Faraday's law, ∇×E = −∂B/∂t:

$$ ∇×(∇×E) = −∂(∇×B)/∂t $$

Now substitute the Ampère–Maxwell law for ∇×B on the right:

$$ ∇×(∇×E) = −μ₀ε₀ ∂²E/∂t² $$

Use the vector identity, true for any smooth field:

$$ ∇×(∇×E) = ∇(∇·E) − ∇²E $$

In source-free vacuum ∇·E = 0, so the first term vanishes. What remains is:

$$ ∇²E = μ₀ε₀ ∂²E/∂t² $$

That is a **wave equation**. Compare it with the standard form from the wave-equation sprint, ∇²f = (1/v²) ∂²f/∂t², where v is the wave speed. Matching coefficients, 1/v² = μ₀ε₀, so:

$$ v = 1/√(μ₀ε₀) $$

Repeating the same steps starting from the curl of the Ampère–Maxwell law, and using ∇·B = 0, gives the identical equation for B:

$$ ∇²B = μ₀ε₀ ∂²B/∂t² $$

So E and B each obey the same wave equation, with the same speed. They are not independent waves that happen to travel together; the first-order curl equations link their directions and magnitudes at every point, as Topic 3 makes precise. The second-order wave equation alone would allow solutions the full Maxwell system forbids, for example a purely longitudinal E wave in vacuum. Always check a candidate solution against all four equations, not only the wave equation.

## What the wave equation says, in one dimension

For a wave depending only on position x and time t, with E pointing in a fixed transverse direction, the equation reduces to:

$$ ∂²E/∂x² = μ₀ε₀ ∂²E/∂t² $$

Solutions are functions of the combination (x − vt) for a wave travelling in the +x direction, or (x + vt) for −x, where v = 1/√(μ₀ε₀). Any shape works mathematically: a pulse, a sine wave, a step. Physics and the source decide the shape; the equation decides the speed and that the shape is preserved in vacuum. A sinusoidal solution, E = E₀ cos(kx − ωt), is the building block because real signals are sums of sinusoids, the Fourier idea from earlier sprints. Here **k** = 2π/λ is the wave number, unit rad/m, **ω** = 2πf is the angular frequency, unit rad/s, λ is wavelength, and f is frequency. Substituting the sinusoid into the wave equation gives −k²E = −μ₀ε₀ω²E, hence ω/k = 1/√(μ₀ε₀) = v. The ratio ω/k is the phase speed.

> **Misconception:** "The wave equation is an extra law added to Maxwell's equations to describe light." It is derived from them by algebra: curl, substitution, identity, and the source-free condition. If Maxwell's equations hold in vacuum, the wave equation must hold. That is why the prediction of light-speed waves was such strong evidence for the displacement current.

## Conditions and limits of the derivation

Three assumptions were used, and each marks a boundary of validity. First, ρ = 0 and J = 0. Inside a conductor or a plasma, charges and currents respond to the wave, and propagation changes: absorption, reflection, dispersion. Second, vacuum constants ε₀ and μ₀. In a simple dielectric, replace them by ε = κε₀ and μ = κ_m μ₀, giving v = 1/√(εμ), slower than in vacuum; Topic 8 uses this through the refractive index. Third, linearity: Maxwell's equations in vacuum are linear, so superposition holds and two waves cross without interacting. In very strong fields or in nonlinear optical materials, that fails, but not at everyday intensities.

## Worked checks

**Check 1 — speed from the constants.** μ₀ε₀ = (4π × 10⁻⁷)(8.854 × 10⁻¹²) = 1.113 × 10⁻¹⁷ s²/m². Its square root is 3.336 × 10⁻⁹ s/m. The reciprocal is 2.998 × 10⁸ m/s. Units: ε₀μ₀ has units s²/m², so 1/√(μ₀ε₀) has units m/s, as a speed must. This is c, the speed of light in vacuum, obtained with no optics at all.

**Check 2 — verifying a sinusoid.** Take E = E₀ cos(kx − ωt) with λ = 0.30 m and f = 1.0 × 10⁹ Hz. Then k = 2π/0.30 = 20.9 rad/m and ω = 2π × 10⁹ = 6.28 × 10⁹ rad/s. ω/k = 3.0 × 10⁸ m/s. It satisfies the vacuum wave equation. If instead f were doubled at the same λ, ω/k would double and the function would not be a solution in vacuum; such a wave cannot exist there, however hard you drive an antenna. The antenna would radiate at the doubled frequency with half the wavelength.

**Check 3 — limiting case, static fields.** If nothing changes with time, ∂²E/∂t² = 0 and the wave equation becomes ∇²E = 0, Laplace's equation, exactly the equation for electrostatic potential problems from earlier sprints. The wave equation contains electrostatics as its zero-frequency limit. A good equation should reduce correctly at its edges; this one does.

## Calculation exercises

1. Compute 1/√(μ₀ε₀) using μ₀ = 4π × 10⁻⁷ T·m/A and ε₀ = 8.854 × 10⁻¹² C²/(N·m²). Give the result to four significant figures and state the units at each step.
2. A sinusoidal wave in vacuum has wavelength 600 nm. Find f, ω, and k.
3. A wave in vacuum has frequency 2.45 GHz, the microwave-oven band. Find λ and k. Compare λ with the size of the oven cavity, roughly 0.30 m.
4. Show by substitution that E = E₀ cos(kx − ωt) satisfies ∂²E/∂x² = (1/c²) ∂²E/∂t² only if ω = ck. Write both second derivatives explicitly.
5. In a dielectric with κε = 4.0 and κ_m = 1.0, find the wave speed. By what factor is it slower than c?
6. A pulse travels 3.0 km through vacuum. How long does it take? How long would sound at 343 m/s take over the same distance?
7. If ε₀ were twice its actual value, with μ₀ unchanged, what would the wave speed be? What does this tell you about which experiments could, in principle, have measured c?
8. A candidate field in vacuum is E = E₀ cos(kx − ωt) pointing along x, the direction of travel, with ω = ck. It satisfies the wave equation. Use ∇·E = 0 to show it is still not an allowed Maxwell solution.

## Essay prompts

1. Explain to a shopkeeper, without equations, how a changing electric field and a changing magnetic field keep each other going across empty space. Where does the energy come from, and where does it go?
2. "Maxwell predicted light." State precisely what was predicted, from which ingredients, and why agreement with the measured speed of light was evidence for the displacement current specifically.
3. The derivation assumed ρ = 0 and J = 0. Pick a real situation where that fails — inside copper, inside seawater, inside the ionosphere — and explain qualitatively what changes for a wave trying to propagate there.

## Solutions

1. μ₀ε₀ = (1.2566 × 10⁻⁶)(8.854 × 10⁻¹²) = 1.113 × 10⁻¹⁷ s²/m². Square root: 3.336 × 10⁻⁹ s/m. Reciprocal: 2.998 × 10⁸ m/s.
2. f = c/λ = 2.998 × 10⁸/(6.00 × 10⁻⁷) = 5.00 × 10¹⁴ Hz. ω = 2πf = 3.14 × 10¹⁵ rad/s. k = 2π/λ = 1.05 × 10⁷ rad/m. Check ω/k = 2.99 × 10⁸ m/s.
3. λ = c/f = 2.998 × 10⁸/(2.45 × 10⁹) = 0.122 m, about 12 cm. k = 2π/0.122 = 51 rad/m. The cavity is about 2.5 wavelengths across, so standing-wave patterns fit inside it; that is why food heats unevenly and the plate rotates.
4. ∂²E/∂x² = −k²E₀ cos(kx − ωt). ∂²E/∂t² = −ω²E₀ cos(kx − ωt). Substituting: −k² = (1/c²)(−ω²), so ω² = c²k² and ω = ck for positive ω, k.
5. v = c/√(κεκ_m) = c/√4.0 = c/2 = 1.50 × 10⁸ m/s. Slower by a factor of 2.
6. t = 3000/(2.998 × 10⁸) = 1.0 × 10⁻⁵ s, ten microseconds. Sound: 3000/343 = 8.7 s. Ratio about 870,000.
7. v would fall by √2, to 2.12 × 10⁸ m/s. Static electric measurements fixing ε₀, and magnetic measurements fixing μ₀, jointly determine c; no light experiment is logically required.
8. ∇·E = ∂E_x/∂x = −kE₀ sin(kx − ωt), which is not zero except at isolated points. Source-free vacuum requires ∇·E = 0 everywhere, so a longitudinal wave of this form is forbidden. Allowed vacuum waves are transverse, Topic 3.

## Summary

In source-free vacuum, Maxwell's curl equations couple a changing E to a curled B and a changing B to a curled E. Taking another curl and using ∇·E = 0 gives the wave equation ∇²E = μ₀ε₀ ∂²E/∂t², and the same for B, with speed v = 1/√(μ₀ε₀). You can now derive that equation, state its assumptions, test a sinusoid against it, and explain why the displacement current is essential. Forward: Topic 2 examines that speed, c, and what happens in materials where the wave slows down.
