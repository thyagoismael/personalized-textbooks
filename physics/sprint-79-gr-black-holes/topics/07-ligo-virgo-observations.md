# Topic 7 — Observations I: LIGO, Virgo, and the Gravitational-Wave Catalogue

On 14 September 2015, the two LIGO detectors recorded a signal that swept upward in frequency from 35 to 150 Hz in a fifth of a second, matching the predicted waveform of two black holes, about 36 and 29 solar masses, merging 1.3 billion light-years away. It was the first direct detection of gravitational waves and the first direct observation of a black hole merger — two discoveries in one event, GW150914. Since then, LIGO, Virgo, and KAGRA have catalogued well over a hundred compact-binary mergers, turning black holes from inferred objects into a measured population. This topic explains how the detectors work, what the landmark events established, and what the growing catalogue teaches about black hole formation.

## How an interferometer hears spacetime

LIGO's detectors at Hanford, Washington, and Livingston, Louisiana, are L-shaped laser interferometers with 4 km arms; Virgo in Italy and KAGRA in Japan have 3 km arms. Laser light is split between the arms, reflected from suspended mirrors, and recombined. A passing gravitational wave stretches one arm while squeezing the other (for a favourably oriented wave), shifting the interference pattern by an amount corresponding to length changes around 10⁻¹⁸ m. The measured quantity is the differential strain,

$$ h = (ΔL₁ − ΔL₂)/L $$

so disturbances that move both arms together — temperature drift, much seismic noise — cancel to first order, while the wave's opposite action on the two arms adds. The mirrors hang from multi-stage pendulums to isolate them from ground vibration, the light travels in vacuum, and the optical power circulating in the arms is hundreds of kilowatts, built up by resonant cavities. The dominant noises — seismic at low frequency, thermal in the middle, quantum shot noise at high frequency — define a sensitivity band from about 10 Hz to a few kilohertz, with best strain sensitivity around 10⁻²³ per root hertz.

Two or more detectors are essential. A real signal must appear in both LIGO instruments within the light-travel time between them (10 ms), with consistent waveforms, while local disturbances — trucks, earthquakes, instrument glitches — do not coincide. Adding Virgo and KAGRA improves sky localisation from hundreds of square degrees to tens, which matters for pointing telescopes at electromagnetic counterparts. Searches use matched filtering: correlating the data against large banks of predicted waveforms from numerical relativity and analytic approximations, which extracts signals buried below the noise in any single instant.

## GW150914 and what it proved

The first event's parameters, extracted from the waveform, were startling. Component masses of about 36 and 29 M_sun were heavier than the stellar-mass black holes previously known from X-ray binaries, which cluster below about 20 M_sun. The remnant was 62 M_sun with spin a∗ ≈ 0.67, and about 3 M_sun was radiated as gravitational waves. The distance was about 410 Mpc. The signal matched general relativity's predictions through inspiral, merger, and ringdown with no significant deviation, testing the theory in the strong-field, highly dynamical regime for the first time. It also proved that binary black holes exist, merge within the age of the universe, and can be tens of solar masses — facts that stellar evolution theory then had to accommodate, including the role of low-metallicity stars that retain more mass.

Subsequent events filled in the population: dozens of binary black hole mergers with component masses from about 5 to over 100 M_sun, including GW190521, whose remnant of about 150 M_sun was the first clear intermediate-mass black hole, and systems with unequal masses and measurable spins. The mass distribution shows features, such as a pile-up near 35 M_sun and a scarcity above about 50 M_sun in the component masses, plausibly linked to pair-instability supernovae that destroy stars in a certain mass range instead of leaving black holes. Spin measurements suggest many systems have modest spins, with hints of misaligned spins that would indicate formation in dense star clusters rather than isolated binary evolution. Each event is one draw from a population; the catalogue as a whole is becoming an astrophysical instrument in its own right.

## Neutron stars, multi-messenger astronomy, and black hole–neutron star systems

On 17 August 2017, LIGO and Virgo detected GW170817, the merger of two neutron stars about 40 Mpc away. A gamma-ray burst followed 1.7 s later, and telescopes worldwide found a kilonova — the radioactive glow of freshly forged heavy elements, including gold and platinum, ejected in the merger. This single event confirmed that neutron star mergers produce short gamma-ray bursts and manufacture much of the universe's heavy elements, constrained the speed of gravity to equal the speed of light within one part in 10¹⁵, and measured the expansion rate of the universe by a method independent of the distance ladder, since the waveform gives the distance directly while the host galaxy gives the redshift. Mergers of a black hole with a neutron star have also been detected since 2020, completing the trio of compact-binary types.

For black hole physics specifically, the catalogue tests the no-hair theorem through ringdown spectroscopy: the remnant's oscillation tones must match the Kerr prediction for its measured mass and spin. Current data are consistent with Kerr, with precision improving as detectors upgrade. The area theorem has also been checked by comparing horizon areas inferred before and after merger. No deviation from general relativity has been found, which constrains alternative theories of gravity in a regime no previous experiment could reach.

## The road ahead

Detector upgrades — higher laser power, squeezed light, better mirror coatings, longer baselines in planned observatories such as Cosmic Explorer (40 km arms) and the Einstein Telescope (underground, in Europe) — aim to increase the detection volume by orders of magnitude, eventually recording mergers throughout cosmic history. LISA, a space interferometer planned for the 2030s with 2.5-million-km arms, will hear supermassive black hole mergers across the universe and test whether the first black hole seeds were light (from stars) or heavy (direct collapse). The field has moved in one decade from first detection to routine astronomy; black holes are now counted, weighed, and spun by the hundreds.

> **Misconception:** LIGO detects gravitational waves the way a microphone detects sound, by being shaken, and a single detector's blip would suffice. The measurement is differential length between two perpendicular arms, not absolute shaking; common disturbances cancel, which is the point of the design. And a lone blip proves nothing against glitches — coincidence between separated detectors, plus waveform consistency with general relativity, is what makes a detection. A related error is that the mergers are "heard" as sound in space; the chirp is a conversion of strain data to audio, faithful in frequency evolution but not a pressure wave.

## Worked examples

**Example 1 — Distance from amplitude.** Strain falls as 1/D. GW150914 at 410 Mpc peaked at h ≈ 10⁻²¹. An identical merger at 41 Mpc would peak at 10⁻²⁰, and one at 4.1 Gpc at 10⁻²², near the edge of current detectability. Because volume grows as D³, doubling detector sensitivity (halving the minimum detectable h) increases the event rate roughly eightfold — the economic logic behind every upgrade.

**Example 2 — Localisation by timing.** The Livingston and Hanford detectors are about 3000 km apart, a light-travel time of 10 ms. GW150914 arrived at Livingston about 7 ms before Hanford, restricting the source to a ring on the sky; waveform amplitude and phase consistency narrowed it to a region of a few hundred square degrees. Adding Virgo for later events, with its different location and orientation, typically shrinks regions to tens of square degrees, small enough for telescope follow-up.

**Example 3 — Standard siren distance.** GW170817's waveform gave a distance of about 40 Mpc, and its host galaxy NGC 4993 has a recession velocity of about 3000 km/s. The Hubble constant follows as H₀ ≈ v/D ≈ 3000/40 ≈ 75 km/s/Mpc, with large uncertainty from this single event (the published value was about 70, with errors of roughly ±15). The method needs no distance ladder: general relativity itself calibrates the loudness of the chirp.

## Exercises

1. GW150914 radiated about 3 M_sun in roughly 0.2 s. Estimate the average luminosity during the event and compare with the Sun's luminosity, 3.8 × 10²⁶ W.
2. A detector upgrade improves strain sensitivity by a factor of 2. By what factor do the maximum detection distance and the event rate (volume) increase?
3. Two detectors 3000 km apart record the same merger 5 ms apart. What does this imply about the direction to the source? What is the maximum possible time delay?
4. A binary black hole merger is detected with peak strain 2 × 10⁻²¹ and is intrinsically identical to GW150914 (h ≈ 10⁻²¹ at 410 Mpc). Estimate its distance.
5. Why did GW170817, a neutron star merger, constrain the speed of gravity so much better than black hole mergers had?
6. The remnant of GW150914 has mass 62 M_sun and spin a∗ ≈ 0.67. State two predictions the Kerr/no-hair description makes for its ringdown, and what a violation would suggest.

### Solutions

1. E ≈ 3 × 1.99 × 10³⁰ × 9.00 × 10¹⁶ ≈ 5.4 × 10⁴⁷ J. Average power ≈ 5.4 × 10⁴⁷/0.2 ≈ 2.7 × 10⁴⁸ W, about 7 × 10²¹ times the Sun's luminosity. The peak power, about 3.6 × 10⁴⁹ W, was higher still.
2. Distance reach doubles, since h ∝ 1/D. Volume, and hence event rate for a uniform population, grows by 2³ = 8.
3. The delay corresponds to a path difference cΔt = 3.00 × 10⁸ × 5 × 10⁻³ = 1500 km, half the detector separation, so the source direction makes an angle whose cosine is 1500/3000 = 0.5 with the baseline: 60 degrees, defining a ring on the sky. Maximum delay is 3000 km/c = 10 ms, for a source aligned with the baseline.
4. h ∝ 1/D, so twice the strain means half the distance: about 205 Mpc.
5. It had an electromagnetic counterpart: gamma rays detected 1.7 s after the gravitational waves, after travelling together for about 40 Mpc (roughly 130 million years). Any speed difference would have produced a far larger arrival offset; black hole mergers in vacuum emit no light, so no such comparison was possible.
6. The ringdown frequencies and damping times are fixed functions of mass and spin alone; measuring two tones must give the same M and a∗. A violation — tones inconsistent with any Kerr hole, or extra tones — would suggest a non-Kerr remnant, new fields, or a modification of general relativity in the strong-field regime.

## Essay prompts

1. GW150914 was simultaneously a detection of gravitational waves, of binary black holes, and a test of general relativity. Explain how one waveform accomplished all three, and which features of the signal carried each conclusion.
2. Gravitational-wave catalogues are turning black holes into a population with a mass and spin distribution. Discuss what such population measurements can teach about star formation and evolution that individual detections cannot.
