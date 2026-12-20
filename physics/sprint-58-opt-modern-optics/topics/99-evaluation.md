# Evaluation — PHYS-058 Modern Optics: Lasers and Fibre Optics

Sprint UUID: 26d8b456-ce30-4f60-9e48-f64c64bcb323

This evaluation is the only part of the sprint that is fed back. Your answers here are used to judge what was actually learned, to find gaps precisely, and to adapt the level, pacing, and emphasis of later material. The topics, the practical project, and the appendix are not graded; this is. That is why the rules matter. Answer all questions. Show working, units, and assumptions. A wrong answer with visible working is more useful than a blank or a copied correct number, because it shows exactly where the reasoning broke. There are no solutions in this document. Do not look solutions up while answering; if you use a constant or formula from memory, write it down as you remember it, since recall is part of what is being measured. Submit your answers with the sprint UUID above, exactly as printed, or by scanning the QR code printed with this sprint, which encodes the same UUID. The UUID identifies this sprint and version, so answers are matched to the right material even if titles or numbering change later.

Work in one or two sittings. Note the time taken; it is data, not a judgement. If a question needs an assumption, state it and continue. If you are stuck for more than a few minutes, write what you tried and move on. Sharp statements of confusion in the self-report are worth more than vague claims of understanding. Numerical answers should carry sensible significant figures and a sanity check where one exists: order of magnitude, limiting case, or unit check. Where a question asks for explanation, use plain language first and equations second, as the topics did.


A note on constants: use c = 3.00 × 10⁸ m/s, h c ≈ 1240 eV·nm, kT ≈ 0.0257 eV at 300 K, and 1 eV = 1.602 × 10⁻¹⁹ J unless a question states otherwise. Answers within a few percent of the expected value, with correct method and units, count as correct; physics judgement is being assessed, not arithmetic endurance. Where a question has several parts, later parts may use earlier results, so carry your numbers forward even if you suspect an error, and say so. That habit, continuing with stated assumptions instead of stopping, is itself part of engineering competence and is credited here.

## Calculation questions

1. A laser emits 10 mW at 532 nm. Find the photon energy in eV and joules, and the photon rate. A second laser emits 10 mW at 1064 nm. Compare photon energies and rates, and state which beam, focused to the same spot size, has higher intensity and which has higher photon flux.
2. For a transition of 1.91 eV at 300 K, compute the thermal population ratio N₂/N₁ using kT = 0.0257 eV. Explain in one or two sentences why pumping, not heating, is required for inversion, and what negative temperature means in this context.
3. A gain medium has small-signal gain coefficient g = 25 m⁻¹ and length 6.0 cm. Find the single-pass amplification. If round-trip losses transmit 0.20 of the power, is the device above threshold? Justify with numbers.
4. A laser cavity is 0.20 m long, with R₁ = 0.999, R₂ = 0.92, and internal loss α = 0.30 m⁻¹. Find threshold gain g_th, longitudinal mode spacing, and the number of modes inside a gain bandwidth of 6.0 GHz.
5. A single-frequency laser has linewidth 50 kHz; an LED at 650 nm has spectral width 35 nm. Find both coherence lengths and their ratio. State one application that needs the laser value and why.
6. A 3.0 W beam is focused to a spot 60 µm in diameter. Find intensity in W/m² and W/cm². The same laser unfocused has beam diameter 3.0 mm; find that intensity and the ratio. State the safety implication in one sentence.
7. A fibre has core n₁ = 1.48 and cladding n₂ = 1.46. Find numerical aperture, acceptance half-angle in air, critical angle at the core-cladding boundary, and the maximum ray angle to the axis inside the core. Check consistency between the external and internal angles using Snell's law at the end face.
8. A fibre has core radius 4.1 µm and NA = 0.14. Compute V at 1310 nm and at 1550 nm, state whether it is single-mode at each wavelength, and find the cutoff wavelength. Repeat the V calculation for a multimode fibre of core radius 25 µm, NA = 0.20, at 850 nm, and estimate its mode count.
9. A link launches +2 dBm. Fibre is 55 km at 0.22 dB/km. There are 12 splices at 0.06 dB and 4 connectors at 0.35 dB. Receiver sensitivity is −30 dBm and required margin is 3 dB. Build the budget, find received power, and state whether the link closes and by how much.
10. Standard fibre has D = 17 ps/(nm·km) at 1550 nm. A laser has Δλ = 0.08 nm and the link is 70 km. Find pulse spreading. Compare with bit periods at 2.5 Gbit/s and 10 Gbit/s, and state which rate the link supports on dispersion grounds. What Δλ would make the 10 Gbit/s case work over the same distance, allowing spreading up to half a bit period?
11. Two beams at 633 nm cross at 45° to record a hologram. Find fringe spacing and lines per millimetre. A sensor with 3.45 µm pixel pitch records digital holograms at the same wavelength; find its maximum crossing angle, requiring at least two pixels per fringe. State the practical consequence.
12. A 1064 nm beam is frequency-doubled in a crystal with 35% power conversion from 2.0 W input. Find green output power and photon rates in and out. Then a Raman process in silica shifts a 1450 nm pump by 13.2 THz; find the Stokes wavelength. Finally, estimate Δn in silica, n₂ = 2.6 × 10⁻²⁰ m²/W, at intensity 2.0 × 10¹² W/m².

## Essay questions

1. A student says: "A laser is just a very bright LED, and a fibre is just a mirrored tube." Correct both claims precisely. Include stimulated emission, population inversion, cavity feedback, coherence, total internal reflection, and modes, with at least two numbers that separate the devices.
2. Compare three ways to send data 30 km: single-mode fibre at 1550 nm, multimode fibre at 850 nm, and a free-space laser link. Cover loss, dispersion or beam spreading, alignment, weather, latency, and cost drivers. Choose one for a fixed link between two towns and state what fact would change your choice.
3. Holography and nonlinear optics both waited for the laser. Explain what property each needed, coherence in one case and intensity in the other, with the relevant threshold or stability numbers from this sprint. Why could brighter lamps not substitute in either case?
4. Eye safety rules treat a 5 mW pointer as hazardous and a 5 mW LED as harmless, and treat 1550 nm more leniently than 905 nm at equal power. Explain both from the optics of the eye, including retinal focusing gain and the retinal hazard region, and state the practical rules that follow for workshop and field work.

## Self-report

Answer briefly and honestly. This section is not graded for correctness. It is used to adapt the next sprint.

1. Which topic was hardest, and at what exact step did you get stuck, if anywhere?
2. Which formulas can you now write from memory without looking: photon energy, Boltzmann ratio, gain I = I₀ exp(g x), threshold gain, mode spacing, coherence length, numerical aperture, critical angle, V-number, decibel loss, dispersion spreading, fringe spacing, Kerr index? Mark each as solid, shaky, or absent.
3. Did decibel and dBm arithmetic cause errors? If so, give one example and the rule that would have prevented it.
4. How long did the sprint take, in how many sittings, and was the topic size right?
5. Did you do the practical project, or intend to? What would make it more likely to happen?
6. What is one thing in this sprint you still do not believe or do not understand, stated as sharply as you can?
