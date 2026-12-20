# Topic 7 — Polarisation

Rotate a pair of sunglasses in front of a phone screen and the screen darkens, sometimes to black. Rotate polarised sunglasses while looking at glare off water or a road and the glare fades at one angle. A radio antenna works best when its rods align with the transmitted field; turn it ninety degrees and the signal collapses. All three are **polarisation**: the direction in which E oscillates, within the plane perpendicular to travel. Sound in air has no such property, because its oscillation is along travel. Transverse waves have a direction to choose, and that choice carries information, controls glare, and determines whether antennas and optical systems work at all.

## Linear polarisation, defined

For a plane wave travelling in +z, E lies in the x-y plane. If E oscillates along a fixed line, say E = E₀ cos(kz − ωt) along x, the wave is **linearly polarised** along x. By convention, polarisation direction means E direction. B is then fixed by E × B along travel: here B along y. The convention matters because older optics texts sometimes used the other field; in this sprint and in modern physics, polarisation is E.

**Unpolarised** light has E direction varying randomly and rapidly, with no preferred axis: sunlight, incandescent bulbs, most LEDs, to good approximation. It can be modelled as an equal mixture of two perpendicular linear polarisations with random relative phase. That model gives correct intensity results through polarisers. A laser, a radio transmitter with a straight antenna, and light reflected at a specific angle are polarised to a high degree.

If the x and y components of E oscillate with a phase difference, the tip of the E vector traces an ellipse: **elliptical polarisation**. Equal amplitudes with phase difference of ninety degrees give **circular polarisation**: E magnitude constant, direction rotating once per cycle, left-handed or right-handed depending on rotation sense relative to travel. Satellite links and some antennas use circular polarisation because it is insensitive to receiver rotation about the beam axis. For this sprint, master linear polarisation and Malus's law; recognise circular as the equal-amplitude, quarter-cycle-phase case.

> **Misconception:** "Polarised sunglasses are just darker sunglasses." Ordinary dark lenses attenuate all polarisations roughly equally. A polarising lens transmits one linear polarisation and absorbs the perpendicular one. Glare reflected from horizontal surfaces is preferentially horizontally polarised, Topic 8, so a lens with vertical transmission axis removes glare selectively while passing much of the rest of the scene. Rotation changes what is removed; darkness alone does not.

## Polariser and Malus's law

An ideal **polariser** transmits the component of E parallel to its **transmission axis** and absorbs the perpendicular component completely. If linearly polarised light of intensity I₀ arrives with E at angle θ to the transmission axis, transmitted field amplitude is E₀ cos θ, and since intensity is proportional to amplitude squared:

$$ I = I₀ cos²θ        (Malus's law) $$

At θ = 0, all passes. At θ = 90 degrees, none passes: crossed polarisers extinguish the beam, ideally. At θ = 45 degrees, half passes. For unpolarised input intensity I_unpol, averaging cos² over random θ gives one half:

$$ I_transmitted = I_unpol/2 $$

regardless of polariser orientation. Real polarisers absorb some of the wanted component and leak some of the unwanted, so transmission is below these ideals and extinction is finite, often 1000:1 or better for good sheet polariser. State "ideal polariser" when using the formulas, and expect real numbers to be worse.

A three-polariser paradox tests understanding. Crossed polarisers, axes at 0 and 90 degrees, transmit nothing. Insert a third polariser between them at 45 degrees and light gets through: first passes half of unpolarised input, middle passes cos²45° = 1/2 of that, last passes cos²45° = 1/2 again, total 1/8 of original. The middle polariser does not "let through" what was blocked; it projects the field onto a new axis, creating a component along the final axis that did not exist before. Projection, not filtering of pre-existing labelled photons in the classical picture, is the correct mental model. Quantum mechanics gives the same intensities with photon probabilities.

> **Misconception:** "A polariser works like a fence with slots; waves aligned with slots pass, others are blocked, and adding more fences can only reduce transmission." The slot picture fails for the three-polariser case and for circular polarisation. The field-component projection, E_parallel = E cos θ, with intensity cos²θ, predicts all cases correctly. Use components, not fences.

## Polarisation by reflection, scattering, and materials

Reflection polarises light partially, strongly at one angle, Brewster's angle, derived in Topic 8: reflected light there is completely linearly polarised perpendicular to the plane of incidence. That is why glare from water, roads, and glass is polarised and why polarising filters help photography and driving. Scattering by air molecules polarises skylight, strongest at ninety degrees from the Sun; bees and some instruments use this for navigation. Stress in transparent materials creates birefringence, different n for different polarisations, so stressed plastic between crossed polarisers shows coloured patterns: photoelastic stress analysis, and a quick workshop check for stress in transparent parts.

Materials that rotate polarisation, optically active materials such as sugar solutions and some crystals, are used to measure concentration: a polarimeter measures rotation angle, proportional to concentration and path length. Liquid-crystal displays are polarisation devices: polarisers front and back, with liquid crystal rotating polarisation under applied voltage to switch pixels between bright and dark. The phone-screen darkening through sunglasses is that structure meeting an external polariser. Polarisation is not a curiosity; it is the operating principle of the screen you are likely reading specifications on.

Antennas obey the same component rule. A straight receiving antenna responds to E component along its length. Transmit vertical, receive horizontal: ideal received power zero, real world reduced by reflections that scramble polarisation, typically by tens of decibels. Broadcast, satellite, and radar systems specify polarisation — vertical, horizontal, circular — as part of the link design, and dual-polarisation systems send two independent signals on perpendicular polarisations in the same band, doubling capacity. Polarisation is a channel dimension, like frequency and time.

## Worked checks

**Check 1 — Malus with numbers.** Polarised light I₀ = 8.0 W/m² meets a polariser at θ = 30 degrees. I = 8.0 cos²30° = 8.0 × 0.75 = 6.0 W/m². At 60 degrees: 8.0 × 0.25 = 2.0 W/m². Note cos², not cos: using cos alone gives 6.9 and 4.0, both wrong. Field gets cos, intensity gets cos².

**Check 2 — unpolarised through two polarisers.** Unpolarised I = 10 W/m², first polariser passes 5.0 W/m², polarised along its axis. Second at 45 degrees to first: I = 5.0 cos²45° = 2.5 W/m². Second crossed at 90 degrees: zero, ideally. The first polariser's one-half factor applies only to unpolarised input; after that, Malus with the actual angle.

**Check 3 — antenna misalignment.** Received power proportional to cos²θ for linear antennas misaligned by θ. At θ = 20 degrees, cos² = 0.883, loss about 12 percent, roughly 0.54 dB. At 45 degrees, half power, 3 dB loss. At 80 degrees, cos² = 0.030, about 15 dB loss. Small misalignments are cheap; near ninety degrees is catastrophic. That asymmetry guides installation tolerances.

## Calculation exercises

1. Polarised light of intensity 12 W/m² passes a polariser at θ = 0, 30, 45, 60, 90 degrees. Tabulate transmitted intensity.
2. Unpolarised light I = 20 W/m² passes one ideal polariser, then a second at 30 degrees to the first. Find final intensity and final polarisation direction.
3. Three polarisers at axes 0, 45, 90 degrees receive unpolarised I = 16 W/m². Find transmitted intensity. Repeat with middle polariser at 30 degrees.
4. At what angle does a polariser transmit 25 percent of incident polarised light? Transmit 10 percent?
5. A transmitter radiates vertically polarised signal; receiver antenna is 15 degrees from vertical. What fraction of maximum power is received? Express loss in decibels, 10 log₁₀ of power ratio.
6. E field of a wave travelling in +z is E_x = E₀ cos(kz − ωt), E_y = E₀ cos(kz − ωt − 90 degrees). Describe the polarisation and the motion of the E tip at fixed z. What is |E| as a function of time?
7. Sunglasses transmit 40 percent of unpolarised light overall, including absorption losses, and block horizontal polarisation ideally. Glare is purely horizontally polarised, I_glare = 2.0 W/m², scene unpolarised I_scene = 10 W/m². Estimate transmitted glare and scene intensities with correct lens orientation. State assumptions.
8. Two crossed ideal polarisers transmit zero. Real polarisers each leak 0.1 percent of the blocked component and transmit 90 percent of the wanted component. Estimate transmission of unpolarised light through the crossed pair, as a percentage.

## Essay prompts

1. Explain the three-polariser result using field components. Why does the fence-and-slots picture fail, and what does projection mean physically?
2. Why do polarised sunglasses cut road and water glare more than they darken the rest of the scene? Connect reflection polarisation, lens axis orientation, and Malus's law.
3. Polarisation as an engineering channel: explain antenna polarisation mismatch loss and dual-polarisation reuse, and why circular polarisation suits satellite links to moving receivers.

## Solutions

1. I = 12 cos²θ: 12, 9.0, 6.0, 3.0, 0 W/m² respectively.
2. First: 10 W/m², polarised along first axis. Second: 10 cos²30° = 7.5 W/m², polarised along second axis.
3. Axes 0, 45, 90: 16 → 8.0 → 4.0 → 2.0 W/m², total 1/8. Middle at 30 degrees: 16 → 8.0 → 8.0 cos²30° = 6.0 → 6.0 cos²60° = 1.5 W/m², since angle from middle to last is 60 degrees.
4. cos²θ = 0.25 gives cos θ = 0.50, θ = 60 degrees. cos²θ = 0.10 gives cos θ = 0.316, θ = 71.6 degrees.
5. Fraction = cos²15° = 0.933. Loss = −10 log₁₀(0.933) = 0.30 dB. Small misalignment, small loss.
6. Equal amplitudes, phase difference ninety degrees: circular polarisation. At fixed z, E tip rotates in a circle at angular frequency ω. |E| = E₀ constant, since cos² + sin² = 1. Intensity is constant in time, unlike linear polarisation where instantaneous S oscillates to zero.
7. Ideal polariser would pass half the unpolarised scene, 5.0 W/m², and zero horizontal glare with vertical axis. With overall 40 percent transmission for unpolarised light instead of ideal 50 percent, scale scene by 0.40/0.50 = 0.80: about 4.0 W/m². Glare remains near zero under ideal blocking assumption; real lenses leak some. Assumptions: glare purely horizontal, lens axis vertical, losses uniform.
8. Unpolarised input I: first polariser transmits about 0.90 × I/2 wanted plus 0.001 × I/2 leaked, approximately 0.45I polarised mainly along first axis. Crossed second transmits 90 percent of the small leaked component aligned with it and 0.1 percent of the main component: roughly 0.001 × 0.45I = 4.5 × 10⁻⁴ I, about 0.045 percent, plus smaller terms. Extinction is finite; order 10⁻³ to 10⁻⁴ of input, not zero.

## Summary

Polarisation is the direction of E oscillation in the transverse plane. Linear, circular, elliptical, and unpolarised states are distinguished by component amplitudes and phase. An ideal polariser projects E onto its axis, giving Malus's law I = I₀ cos²θ, and halves unpolarised light. Reflection, scattering, birefringence, displays, and antennas all exploit or suffer polarisation. You can now compute transmission through polariser stacks, estimate antenna mismatch loss, and explain glare reduction quantitatively. Forward: Topic 8 — what happens at a boundary between materials: reflection, refraction, and total internal reflection.
