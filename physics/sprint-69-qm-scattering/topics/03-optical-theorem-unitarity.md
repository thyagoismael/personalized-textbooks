# Topic 3 — The Optical Theorem and Unitarity

A beam of neutrons travels toward a thin target. A detector sits far behind the target, exactly on the beam axis. With no target, it counts a steady rate. Insert the target. The count drops.

Some neutrons were deflected sideways. Some were absorbed or caused a reaction. All of those events remove particles from the forward beam.

Can one number in the forward direction tell us the total removed in all directions? Yes. That number is the imaginary part of the scattering amplitude at zero angle. The relation is the optical theorem: probability conservation in wave language.

## The total cross section

A cross section is an effective area. It measures how strongly the target interacts with the beam, not always its physical size.

The incident flux is the number of particles crossing unit area per unit time. Call it J_{inc}. If one target removes R$ particles per unit time from the beam, by scattering, absorption, or reaction, then the total cross section is

$$ \sigma_{tot} = R / J_{inc} $$

The units check: particles per second, divided by particles per square metre per second, gives square metres. A common unit in nuclear and particle physics is the barn:

$$ 1 barn = 10^{-28} m^2 = 100 fm^2 $$

where fm means femtometre, 10^{-15} m.

The total cross section splits into parts. Elastic scattering changes the particle direction but not its identity or internal state. Its cross section is \sigma_{el}. Everything else — absorption, excitation, breakup, particle production — is grouped as inelastic or reaction cross section, \sigma_{inel}. So

$$ \sigma_{tot} = \sigma_{el} + \sigma_{inel} $$

The differential cross section d\sigma/d\Omega tells how much scattering goes into a particular direction. Here \Omega is solid angle, measured in steradians. Integrating over all directions gives the elastic part:

$$ \sigma_{el} = ∫ (d\sigma/d\Omega) d\Omega $$

That integral is over the full sphere of outgoing directions. The total cross section is larger whenever inelastic channels are open. A channel means one possible final outcome, such as "neutron captured" or "target excited."

## The scattering amplitude in the forward direction

Recall the far-away form of the wavefunction for a particle scattered by a localized target. The incident wave is a plane wave with wave number k. The wave number is related to momentum p by p = (h/(2\pi)) k, where h is Planck's constant and h/(2\pi) is the reduced Planck constant. Far from the target, at distance r and scattering angle \theta,

$$ \psi ≈ e^{ikz} + f(\theta) e^{ikr} / r $$

The first term is the incident plane wave travelling along the z axis. The second term is an outgoing spherical wave. The scattering amplitude f(\theta) is a complex number. It has units of length. Its squared magnitude gives the differential cross section:

$$ d\sigma/d\Omega = |f(\theta)|^2 $$

The phase of f does not appear here. A detector counting particles at angle \theta measures only |f(\theta)|^2. But the phase matters in one special place: the forward direction, \theta = 0. There, the scattered wave travels in the same direction as the incident wave. The two waves overlap. They interfere.

Interference means amplitudes add before squaring. If the scattered wave is out of phase with the incident wave in the forward direction, the total forward intensity drops. That drop is exactly the shadow of the target. Particles removed from the beam must show up as missing forward intensity. Nothing is lost. Probability is conserved.

## Statement of the optical theorem

The optical theorem states:

$$ \sigma_{tot} = (4\pi/k) Im f(0) $$

Here f(0) is the scattering amplitude at zero angle, and Im means the imaginary part. The real part of f(0) does not enter. Only the imaginary part controls how much intensity is removed from the forward beam.

Read the equation physically. The left side counts everything that can happen: elastic scattering into all angles, plus all inelastic outcomes. The right side uses only the forward amplitude. One complex number, at one angle, encodes the total probability of interaction.

The name "optical" comes from light: a screen's shadow is destructive interference behind it. The same bookkeeping works for any wave that conserves probability.

## Why it must be true: probability conservation

Here is a sketch of the reasoning. Consider a large sphere around the target. Count the probability current flowing through it. The probability current is the flow of probability per unit area per unit time. For a stationary state with no absorption, the net flow through the sphere must be zero. What flows in must flow out.

The incident plane wave alone has zero net flow through a closed sphere. It enters one side and leaves the other. The scattered spherical wave alone carries probability outward. Its total outward flow is proportional to \sigma_{el}. That would create probability from nothing, unless a third term cancels it.

The third term is the interference between incident and scattered waves. Interference is strong only where the two waves overlap in direction, which is the forward cone. A careful calculation shows this interference term carries a net inward flow proportional to (4\pi/k)  Im  f(0). Setting total flow to zero gives

$$ \sigma_{el} = (4\pi/k) Im f(0) $$

when only elastic scattering occurs. If absorption or reactions also occur, probability also leaves through those channels. The balance then gives the full statement, with \sigma_{tot} on the left.

The argument assumes no weak target and no particular force, only probability conservation. That is why the theorem is so general.

## Unitarity: the deeper principle

Unitarity is the name for probability conservation in quantum mechanics. The word comes from unitary matrices, which preserve the length of vectors. In scattering, unitarity says the total probability of all outcomes equals one. The particle must do something: pass by, scatter, or react.

In partial-wave language, the incoming wave is decomposed into components of definite angular momentum l. Each component scatters with a phase shift, written \delta_l. A phase shift is the change in phase of that component caused by the target. For purely elastic scattering, each component keeps its magnitude and only changes phase. The scattering factor for that component is e^{2i\delta_l}, which has magnitude one. That is unitarity, component by component.

If absorption occurs, the magnitude drops below one. Write the factor as \eta_l e^{2i\delta_l}, with \eta_l between 0 and 1. If \eta_l = 0, that component is completely absorbed. The missing probability went into inelastic channels. Unitarity holds for the full system; it only looks violated in the elastic channel alone. It also caps each partial wave's contribution: strong interaction does not mean infinite cross section.

## The shadow intuition

Think of the target as casting a shadow in the beam. But this shadow is not made by blocking particles like a wall. It is made by interference. The scattered wave, in the forward direction, is partly out of phase with the incident wave. Their sum is smaller than the incident wave alone. Behind the target, intensity is reduced. To the sides, scattered particles appear. The books balance.

A perfectly black disk makes this vivid. It absorbs every particle that hits it. Naively, its total cross section should equal its geometric area, \pi R^2. Quantum wave theory says the total is twice that: 2\pi R^2. Half comes from absorption. The other half comes from diffraction, the wave bending around the edge, mostly into a narrow forward cone. The shadow and the diffraction are two sides of one interference effect. This factor of two is a classic result, and the optical theorem is the tool that proves it quickly.

## Absorption and inelastic channels

Suppose the target can capture the incoming particle. Then \sigma_{inel} is positive, and \sigma_{tot} exceeds \sigma_{el}. The optical theorem still holds, with the total on the left. Measuring Im f(0) therefore detects even channels you did not directly observe. If the forward shadow is deeper than elastic scattering can explain, something else is happening. Probability is going somewhere.

In high-energy physics, total cross sections are often obtained this way, because counting every final state is impossible. In practice one measures at small angles and extrapolates to \theta = 0, where no detector can separate scattered from incident particles. The theorem is exact; the measurement is approximate.

> **Misconception:** The optical theorem says the forward scattering rate determines the total cross section. It does not. The forward rate measures |f(0)|^2, which mixes real and imaginary parts. The theorem needs Im f(0) alone, including its phase information. Two targets can give the same forward count rate and different total cross sections.

## Worked examples

**Example 1.** A slow neutron has wave number k = 2.0 nm^{-1}. The forward amplitude has Im f(0) = 0.30 nm. Find \sigma_{tot}.

$$ \sigma_{tot} = (4\pi/k) Im f(0) = (4\pi/2.0)(0.30) nm^2 ≈ 1.88 nm^2 $$

The units work: 1/k is a length, times a length gives an area.

**Example 2.** A target has \sigma_{tot} = 50 barn for neutrons with k = 1.0 × 10^{11} m^{-1}. Find Im f(0).

Convert: 50 barn = 50 × 10^{-28} m^2 = 5.0 × 10^{-27} m^2. Rearrange the theorem:

$$ Im f(0) = k\sigma_{tot}/(4\pi) = (1.0 × 10^{11})(5.0 × 10^{-27})/(4\pi) ≈ 4.0 × 10^{-17} m $$

That is about 40 fm.

**Example 3.** A material has number density n = 5.0 × 10^{28} nuclei per m^3. Each nucleus has \sigma_{tot} = 5.0 barn. A beam crosses a slab of thickness x = 0.020 m. What fraction is transmitted without interacting?

For a thin slice, the fraction removed is n\sigma_{tot} times the slice thickness. Stacking slices gives exponential attenuation:

$$ I/I_0 = e^{-n\sigma_{tot}x} $$

Compute the exponent: (5.0 × 10^{28})(5.0 × 10^{-28})(0.020) = 0.50. So I/I_0 = e^{-0.50} ≈ 0.61. About 61% pass through untouched. Note that \sigma_{tot}, not \sigma_{el}, belongs in the exponent: any interaction removes the particle.

## Exercises

1. A particle has k = 5.0 nm^{-1} and Im f(0) = 0.10 nm. Find \sigma_{tot} in nm^2.
2. A nucleus has \sigma_{tot} = 12 barn for a beam with k = 3.0 × 10^{11} m^{-1}. Find Im f(0) in femtometres.
3. A target has \sigma_{el} = 0.80 barn and \sigma_{inel} = 1.2 barn. Find \sigma_{tot}, and the fraction of interactions that are inelastic.
4. A slab has n = 2.0 × 10^{28} m^{-3}, \sigma_{tot} = 10 barn, and thickness x = 0.050 m. Find the transmitted fraction I/I_0.
5. At some energy, k = 0.50 fm^{-1} and f(0) = (0.20 + 0.40i) fm. Find \sigma_{tot} in fm^2 and in barn.
6. At fixed k, Im f(0) doubles. What happens to \sigma_{tot}? Then, at fixed Im f(0), k doubles. What happens to \sigma_{tot}?

### Solutions

1. \sigma_{tot} = (4\pi/5.0)(0.10) ≈ 0.25 nm^2.
2. \sigma_{tot} = 1.2 × 10^{-27} m^2. Im f(0) = k\sigma_{tot}/(4\pi) = (3.0 × 10^{11})(1.2 × 10^{-27})/(4\pi) ≈ 2.9 × 10^{-17} m ≈ 29 fm.
3. \sigma_{tot} = 0.80 + 1.2 = 2.0 barn. Inelastic fraction = 1.2/2.0 = 0.60, that is, 60%.
4. Exponent: (2.0 × 10^{28})(10 × 10^{-28})(0.050) = 1.0. So I/I_0 = e^{-1.0} ≈ 0.37. About 37% is transmitted.
5. Only the imaginary part enters: Im f(0) = 0.40 fm. \sigma_{tot} = (4\pi/0.50)(0.40) ≈ 10 fm^2. Since 1 barn = 100 fm^2, this is 0.10 barn. The real part, 0.20 fm, is irrelevant here.
6. \sigma_{tot} is proportional to Im f(0), so it doubles. It is inversely proportional to k, so doubling k halves \sigma_{tot}.

## Essay prompts

1. Explain, in plain words, why scattering into sideways directions forces a shadow in the forward direction. Your answer should use interference and probability conservation, not the image of a solid wall.
2. A perfectly absorbing disk has total cross section twice its geometric area. Explain where the extra half comes from, and what this teaches about the difference between particles hitting a target and waves interacting with it.
