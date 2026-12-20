# Topic 6 — The Meissner Effect and Flux Quantization

Place a small magnet above a superconductor cooled below its critical temperature and the magnet floats, held up by nothing visible, often locked in place so firmly that it can hang beneath the superconductor without falling. The phenomenon behind the levitation is the **Meissner effect**, discovered in 1933: a superconductor expels magnetic field from its interior. This is the observation that proved superconductivity is a genuine phase of matter rather than merely perfect conductivity, and it leads directly to two of the most beautiful results in condensed-matter physics: screening currents confined to a surface layer, and magnetic flux quantized in units of h/(2e).

## Perfect conductor versus superconductor

Imagine a hypothetical perfect conductor, a metal with exactly zero resistance but no other new physics. Cool it in zero field, then apply a field: induced currents flow without decay and, by Lenz's law, keep the interior field at zero. Now reverse the order: apply the field first, then cool. A perfect conductor would trap the field inside, because any change is opposed and the flux present at the moment resistance vanished is frozen in. A real superconductor does something different and more remarkable: cooled in a field, it actively expels the field as it passes through T_c, ending in the same field-free interior state regardless of history. The interior condition B = 0 is an equilibrium property of the phase, like the density of ice, not a memory of how it got there. In the language of Topic 1, a superconductor is a perfect diamagnet with susceptibility χ = −1, some five orders of magnitude stronger than ordinary diamagnetism.

The expulsion is accomplished by screening currents flowing in a surface layer. The field does not stop abruptly at the surface; it decays exponentially inside over the **London penetration depth** λ:

$$ B(x) = B_0 exp(−x/λ) $$

Typical values are tens of nanometres: about 50 nm in many elemental superconductors, around 150 nm in cuprates for field along certain directions. At a depth of 3λ the field is down to exp(−3) ≈ 0.05, five percent of its surface value. The London equation relates λ to the density n_s of superconducting electrons:

$$ λ = √(m_e/(μ_0 n_s e^2)) $$

For n_s = 10^28 m^-3 this gives λ ≈ 53 nm, matching observation. Measuring λ therefore counts the superconducting electrons, and its temperature dependence, growing as T approaches T_c and diverging there, tracks how the superconducting fraction evaporates at the transition.

## Flux quantization and the factor of two

Make the superconductor into a ring and cool it in a field. The interior of the material still expels field, but flux through the hole of the ring can remain, trapped by a persistent current. Experiments in 1961 showed the trapped flux is quantized:

$$ Φ = nΦ_0, Φ_0 = h/(2e) ≈ 2.07×10^-15 Wb $$

The denominator is 2e, not e. The charge carriers in the superconducting state therefore have charge 2e: electrons travel in pairs. This single measurement, flux quantization, is direct macroscopic evidence for electron pairing, obtained before any microscopic theory is invoked. The same quantum appears in each vortex of a type-II superconductor (Topic 5) and sets the sensitivity of SQUID magnetometers, which can detect changes of a tiny fraction of one flux quantum through a loop.

## Levitation, pinning, and stability

A magnet above a type-I superconductor is repelled because the screening currents act like a mirror image magnet pushing back. The equilibrium can be stable, unlike the unstable equilibrium of static permanent magnets, which Earnshaw's theorem forbids to levitate stably without feedback or diamagnetism. With type-II materials, flux pinning adds locking: vortices threading the superconductor are pinned to defects, so the magnet is held at a fixed distance and orientation, resisting sideways sliding and even supporting hanging configurations. This flux-pinned levitation is used in frictionless bearings and in demonstration levitation, and it is a direct, visible consequence of the vortex physics of Topic 5. The magnetic pressure scale is B^2/(2μ_0): at a field of 0.4 T at the surface, that is about 6.4×10^4 Pa, roughly two thirds of atmospheric pressure, ample to support substantial loads over modest areas.

There are limits. The Meissner state survives only below H_c1 in type-II materials; above it, field enters as vortices and expulsion is partial. Thin films and small samples comparable to λ cannot fully expel field, because the screening layer is the whole sample. Geometry matters too: a superconducting sphere in a uniform field concentrates the field at its equator to 1.5 times the applied value, so parts of the surface reach the critical field before the applied field does.

## Screening currents and kinetic inductance

The screening layer is not a passive boundary; the currents flowing in it store kinetic energy, which appears electrically as an extra inductance called kinetic inductance. In a thin superconducting film the kinetic inductance can dominate the ordinary geometric inductance, and this is exploited in sensitive detectors and in compact resonators for quantum circuits, where a short length of thin film provides inductance that would otherwise need a large coil. The same physics sets a limit on how thin a shield can be: a film much thinner than λ only partially screens, because there is not enough material to carry the required screening current at sub-critical density. Magnetic shielding with superconductors therefore uses bulk material or thick films, while devices that want field to penetrate in a controlled way, such as SQUID loops, use thin films deliberately. The penetration depth also grows near T_c as n_s falls, so a shield or resonator operated close to its transition changes its properties rapidly with temperature, a sensitivity that can be either a nuisance or, in transition-edge detectors, the entire point.

> **Misconception:** Levitation above a superconductor is just Lenz's law from a very good conductor, and a copper plate cooled enough would do the same. A perfect conductor would trap flux depending on its history; a superconductor expels flux as an equilibrium property, which is the Meissner effect and cannot be derived from zero resistance alone. A second error is that the field stops exactly at the surface. It penetrates over the London depth λ, and that thin layer of screening current is where the physics lives; samples thinner than λ behave quite differently from bulk.

## Worked examples

**Example 1 — Field decay inside the surface.** A superconductor with λ = 50 nm has surface field B_0 = 0.10 T. At depth x = 100 nm, B = 0.10 × exp(−2) ≈ 0.014 T. At 250 nm, B = 0.10 × exp(−5) ≈ 6.7×10^-4 T. Within a quarter of a micrometre the interior is effectively field-free, which is why bulk samples expel flux so completely.

**Example 2 — Counting superconducting electrons.** Measured λ = 40 nm. From λ = √(m_e/(μ_0n_se^2)), solve n_s = m_e/(μ_0e^2λ^2) = 9.11×10^-31/[(4π×10^-7)(1.602×10^-19)^2(4.0×10^-8)^2] ≈ 1.8×10^28 m^-3, comparable to the total conduction-electron density of a metal. At low temperature, in other words, a large fraction of the electrons participate in the superconducting state.

**Example 3 — Trapped flux in a ring.** A superconducting ring of area 1.0 mm^2 = 10^-6 m^2 is cooled in a field of 50 μT, roughly Earth's field. The flux through it is 5×10^-5 × 10^-6 = 5×10^-11 Wb, which is 5×10^-11/2.07×10^-15 ≈ 24,000 flux quanta. Quantization is invisible at this scale; it becomes conspicuous only for micrometre-sized loops and sensitive detectors, which is why it took until 1961 to observe.

## Exercises

1. A superconductor has λ = 80 nm. At what depth does the field fall to 1 percent of its surface value? Express the answer in nanometres and in units of λ.
2. Using λ = √(m_e/(μ_0n_se^2)), find λ for n_s = 4×10^27 m^-3, and compare with the 53 nm found for n_s = 10^28 m^-3. Verify the inverse-square-root scaling.
3. A SQUID loop has area 10^-10 m^2. What change in applied field adds exactly one flux quantum through the loop? Why does this make SQUIDs extraordinarily sensitive magnetometers?
4. A magnet levitates over a superconductor with field 0.30 T at the surface over an effective area of 20 cm^2. Estimate the supporting force using pressure B^2/(2μ_0), and the mass it can support.
5. Explain the field-cooled versus zero-field-cooled experiment that distinguishes a superconductor from a perfect conductor, stating the interior field in each case for both materials.
6. A superconducting sphere is placed in a uniform field of 0.06 T. The material has critical field 0.08 T. The equatorial surface field is 1.5 times the applied field. Is the sphere fully in the Meissner state? What is the largest applied field for full expulsion?

### Solutions

1. exp(−x/λ) = 0.01 gives x/λ = ln(100) ≈ 4.6, so x ≈ 4.6 × 80 ≈ 370 nm.
2. λ scales as 1/√n_s. Reducing n_s by a factor of 2.5 increases λ by √2.5 ≈ 1.58, giving λ ≈ 53 × 1.58 ≈ 84 nm. Direct substitution gives the same result.
3. ΔB = Φ_0/A = 2.07×10^-15/10^-10 ≈ 2.1×10^-5 T per flux quantum. SQUIDs resolve a small fraction of a flux quantum, of order 10^-6 Φ_0 in good devices, corresponding to field changes around 10^-11 T or less in such a loop, and far less with larger pickup coils: hence sensitivity to fields a billion times weaker than Earth's.
4. Pressure = (0.30)^2/(2 × 4π×10^-7) ≈ 3.6×10^4 Pa. Force = pressure × area = 3.6×10^4 × 2.0×10^-3 ≈ 72 N, supporting a mass of about 7.3 kg. This is an order-of-magnitude estimate; real geometry and pinning modify it, but it shows why levitation bearings can carry serious loads.
5. Zero-field-cooled, then field applied: both perfect conductor and superconductor keep the interior field zero, by induced currents. Field-cooled, field applied while normal, then cooled: a perfect conductor traps the flux, interior field stays at the applied value; a superconductor expels it, interior field falls to zero. The second protocol is the decisive one, and its outcome defines the Meissner effect.
6. Equatorial field = 1.5 × 0.06 = 0.09 T, which exceeds the critical field 0.08 T, so the equator region cannot remain fully superconducting and expulsion is incomplete. Full expulsion requires applied field below 0.08/1.5 ≈ 0.053 T.

## Essay prompts

1. Explain why the Meissner effect, rather than zero resistance, establishes superconductivity as a thermodynamic phase. Use the field-cooled and zero-field-cooled protocols and the idea of history independence.
2. Flux quantization gives Φ_0 = h/(2e). Explain how this measurement reveals electron pairing, where else the same flux quantum appears, and why its smallness makes it both hard to observe and useful for sensing.
