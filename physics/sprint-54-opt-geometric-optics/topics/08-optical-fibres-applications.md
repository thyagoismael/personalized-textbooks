# Topic 8 — Optical Fibres: Introduction and Applications Preview

A glass thread thinner than a human hair carries telephone calls, video, and data across oceans. Bend it, within limits, and the light stays inside. Cut it cleanly and couple light in at the right angle, and almost all of it emerges kilometres later. This is total internal reflection turned into infrastructure. This topic introduces fibre geometry, acceptance angle, and numerical aperture, distinguishes the main fibre types, and previews applications across this sprint. It is an introduction, not a communications engineering course. Wave effects, modes, and dispersion in fibres belong to later nodes.

## Core, cladding, and guiding

An **optical fibre** is a cylindrical waveguide: a central **core** of refractive index n₁, surrounded by **cladding** of slightly lower index n₂, usually with a protective polymer coating outside. Typical silica values: core n₁ = 1.48, cladding n₂ = 1.46, at the wavelengths used for communications. Light inside the core striking the core-cladding boundary beyond the critical angle, sin θc = n₂/n₁, totally internally reflects and zigzags along the fibre. Rays closer to the axis bounce at grazing incidence and are guided. Rays too steep to the axis strike below θc, refract into the cladding, and are lost. The cladding is not packaging. It sets the critical angle, protects the guiding surface from contamination that would frustrate TIR, Topic 3, and keeps the evanescent field contained.

Bend the fibre too sharply and guiding fails on the outside of the bend: local incidence angles fall below θc and light leaks. Minimum bend radius is a specified, tested parameter, typically a few centimetres for installed cable, tighter for bend-insensitive designs. A kinked fibre is a broken link, not a cosmetic flaw.

## Acceptance angle and numerical aperture

Light enters the flat end of the fibre from air. It refracts at the end face, then must strike the core-cladding boundary beyond θc. Working through Snell's law at the end face and the critical condition at the wall gives the largest entrance angle from the axis, the **acceptance angle** θa, that still guides:

$$ sin θa = √(n₁² − n₂²) $$

The quantity √(n₁² − n₂²) is the **numerical aperture**, NA. It measures light-gathering ability. For n₁ = 1.48, n₂ = 1.46: NA = √(1.48² − 1.46²) = √(2.1904 − 2.1316) = √0.0588 = 0.242. Acceptance angle θa = arcsin 0.242 = 14.0° from the axis, a full cone of 28°. Light arriving inside that cone guides; outside it, light is lost into the cladding. For n₁ = 1.50, n₂ = 1.46: NA = √(2.25 − 2.1316) = 0.344, θa = 20.1°. Larger index step, wider cone, easier coupling, more guided ray paths.

Check the limits. If n₂ approaches n₁, NA approaches zero: no index contrast, no guiding, correct. If cladding were air, n₂ = 1.00, NA would exceed 1 for glass core, meaning even grazing entrance light guides, which is true for a bare glass rod in air but useless in practice because the surface contaminates and frustrates TIR. Cladding trades acceptance for reliability. That trade is engineering in one line.

Inside the fibre, a ray at angle α to the axis travels a path longer than the fibre by factor 1/cos α. For α = 10°, factor 1.015, 1.5% longer. Different ray angles therefore arrive at different times. A short input pulse spreads out. This is **modal dispersion**, and it limits data rate over distance in fibres that guide many ray paths, called **multimode fibres**, with core diameters around 50 μm to 62.5 μm. **Single-mode fibres**, core about 8 μm to 10 μm, guide effectively one wave mode, not a bundle of ray angles. The ray picture then only approximates; wave theory is required. Single-mode fibre is what crosses oceans and reaches homes in fibre-to-the-home networks, with attenuation around 0.2 dB/km at 1550 nm wavelength, roughly 95% transmission per kilometre before amplification or regeneration. Travel time is about 4.9 μs per kilometre at n = 1.48, Topic 6. Latency is physics, not provider laziness: 10,000 km of fibre imposes about 49 ms one-way delay from light speed in glass alone.

**Graded-index fibres** vary n smoothly across the core, highest on axis. Rays bend continuously, Fermat's principle in action, Topic 6, and steeper rays travel faster in lower-index outer regions, partially compensating their longer paths. Modal dispersion drops sharply compared with step-index multimode fibre. The design is a direct application of graded refraction, the same physics as a mirage, engineered instead of suffered.

## Applications preview across the sprint

Reflection, Topic 1 and Topic 4: mirrors in telescopes, headlights, solar concentrators, laser cavities, and barcode scanners. A parabolic solar dish concentrates sunlight to a receiver; a spherical approximation is cheaper and adequate for heating, inadequate for sharp imaging. The choice is cost against aberration, quantified.

Refraction and Snell's law, Topic 2 and Topic 7: lenses next sprint, the eye and its correction, camera and microscope objectives, apparent depth in measurement. Every spectacle prescription is surface power arithmetic.

Total internal reflection, Topic 3: fibres, prism binoculars, endoscopes carrying light and images into the body, rain sensors on car windscreens that detect frustrated TIR from water droplets, fingerprint scanners. One phenomenon, medical, automotive, and telecommunications uses.

Prisms and dispersion, Topic 5: spectrometers identifying elements by spectral lines, wavelength-division multiplexing filters separating colours of light in fibre networks, though modern systems mostly use interference filters and gratings. Rainbow physics is free; instrument physics is the same equations with tolerances.

Fermat's principle, Topic 6: lens shape optimisation, graded-index fibre design, mirage and atmospheric refraction corrections in surveying and astronomy. Variational thinking transfers to mechanics.

Geometric optics as a whole hands over to wave optics when apertures approach wavelength scale: diffraction limits microscope and telescope resolution, interference enables coatings, gratings, and interferometers. Knowing where the ray model stops is part of using it correctly. A model with stated limits is a tool. A model without them is a trap.

> **Misconception:** "Fibre is fast because light is fast, so fibre internet should have near-zero delay, and any delay is the provider cheating." Light in glass travels at c/1.48, about 2.0 × 10⁸ m/s, and distance is distance. A 10,000 km path costs about 49 ms one-way in the fibre alone, before routing, queuing, and processing. Fibre wins on bandwidth and low loss, not on repealing c. Physics sets the floor; engineering approaches it.

## Worked examples

**Example 1 — acceptance.** Core n₁ = 1.48, cladding n₂ = 1.46. NA = 0.242, θa = 14.0°, computed above. A source must launch within a 28° full cone. An LED emitting into a hemisphere couples only a small fraction into the fibre. A laser, emitting a narrow beam, couples efficiently. Source choice follows from NA arithmetic, not preference.

**Example 2 — delay and pulse spread, rough.** Multimode fibre, 1.0 km, axial ray time 4.94 μs. Steepest guided ray: inside angle to axis αmax satisfies cos αmax = n₂/n₁ = 1.46/1.48 = 0.986, αmax = 9.4°, matching Topic 3. Path factor 1/cos 9.4° = 1.014. Time for steep ray: 5.01 μs. Spread about 0.07 μs, 70 ns per kilometre. Pulses closer than that overlap. That limits step-index multimode fibre to modest data rates over distance, which is why long links are single-mode. Units: μs, ns. Scale check: 1.4% of 4.94 μs is 69 ns. Consistent.

**Example 3 — attenuation.** At 0.2 dB/km, 50 km gives 10 dB loss, a factor of 10 in power: 10% remains. Amplifiers or regenerators are spaced accordingly in long-haul systems. Decibels: loss in dB = 10 log₁₀(Pin/Pout). 10 dB means Pin/Pout = 10. The logarithm is a tool from PHYS-001, used here without apology.

## Calculation exercises

1. Core n₁ = 1.50, cladding n₂ = 1.46. Find NA and acceptance angle θa.
2. Core n₁ = 1.48, cladding n₂ = 1.46. Find θc at the wall and the largest guided ray angle to the axis.
3. A fibre has NA = 0.22. Find its acceptance angle in air. What full cone angle must a source fit into?
4. Light travels 5.0 km in fibre, n = 1.48. Find travel time. Compare with vacuum.
5. Attenuation 0.2 dB/km over 25 km. Find total loss in dB and the fraction of power remaining.
6. A bare glass rod, n₁ = 1.50, in air acts as a light guide. Find θc at its surface and the largest guided angle to the axis. State one practical reason cladding is still used.
7. Multimode fibre length 500 m, n = 1.48, steepest ray factor 1.014. Estimate pulse spread in ns.
8. A graded-index fibre compensates modal dispersion. Explain in two or three sentences which rays travel faster and why that compensates path length.

## Essay prompts

1. Explain to a shopkeeper why fibre internet still has delay to another continent, using c/n and distance. Include a number for 8,000 km.
2. What would break if cladding index equalled core index? Trace the consequences through θc, NA, and guiding. Then state why a small index step is chosen instead of a large one for long links.
3. Pick one application from the preview, endoscope, rain sensor, solar dish, or spectrometer, and explain it fully with the relevant topic's equations and one failure mode.

## Solutions

1. NA = √(1.50² − 1.46²) = √(2.25 − 2.1316) = √0.1184 = 0.344. θa = arcsin 0.344 = 20.1° from the axis.
2. sin θc = 1.46/1.48 = 0.986, θc = 80.6° from the normal. Largest angle to axis: 90° − 80.6° = 9.4°.
3. θa = arcsin 0.22 = 12.7°. Full cone: 25.4°.
4. Time = nL/c = 1.48 × 5000 m / (2.998 × 10⁸ m/s) = 2.47 × 10⁻⁵ s, about 24.7 μs. Vacuum: 16.7 μs. Fibre is slower than vacuum by the index, unavoidable in glass.
5. Loss = 0.2 × 25 = 5.0 dB. Power ratio: 10^(5.0/10) = 3.16. Remaining fraction: 1/3.16 = 0.316, about 32%.
6. sin θc = 1.00/1.50, θc = 41.8° from normal. Largest angle to axis: 48.2°. Wide acceptance. Practical reason for cladding: it protects the guiding surface from contamination, contact, and damage that frustrate TIR, and sets a controlled, stable index step.
7. Axial time: 1.48 × 500/c = 2.47 μs. Steep ray: 2.47 × 1.014 = 2.50 μs. Spread about 0.035 μs, 35 ns.
8. Rays travelling farther from the axis pass through lower-index material, where light speed c/n is higher. Their geometric path is longer, but higher speed compensates in travel time. Optical path lengths for different ray angles become nearly equal, so pulses stay compact. Fermat's principle, engineered.

## Summary

An optical fibre guides light by total internal reflection at a core-cladding boundary, n₁ slightly above n₂. Numerical aperture NA = √(n₁² − n₂²) sets the acceptance cone, sin θa = NA. Typical silica fibre, 1.48/1.46, has NA = 0.242 and θa = 14.0°. Multimode fibres suffer modal dispersion from differing ray path lengths; single-mode and graded-index designs control it. Delay is about 4.9 μs/km and loss about 0.2 dB/km at 1550 nm. The sprint's laws cover mirrors, prisms, the eye, sensors, and fibres, and hand over to wave optics at wavelength-scale apertures.

**What you can now do:** compute NA, acceptance angle, critical angle, delay, and attenuation for a fibre, choose between multimode and single-mode on stated grounds, and map each sprint topic to a working device.

Forward link: node opt-lenses builds lenses from two refracting surfaces, Topic 7 twice, reusing the mirror equation form of Topic 4. Node opt-wave-optics then replaces rays with waves where diffraction and interference matter.
