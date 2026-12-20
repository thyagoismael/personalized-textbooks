# Topic 5 — Fibre Loss, Dispersion, and the Link Budget

A signal launched into a fibre at 1 mW arrives 80 km later at about 25 µW, and that is considered excellent. Copper cable carrying the same data rate would need repeaters every hundred metres. The engineering of fibre links is the accounting of two enemies: loss, which shrinks the signal, and dispersion, which spreads pulses until bits overlap. Both are handled with decibel arithmetic that every technician and engineer should do fluently.

## Decibels and attenuation

Loss is measured in **decibels**: a loss of X dB means output power is input power times 10 raised to −X/10. Thus 3 dB is half power, 10 dB is one tenth, 20 dB is one hundredth. Absolute power uses **dBm**, decibels relative to 1 mW: 0 dBm = 1 mW, −10 dBm = 0.1 mW, −30 dBm = 1 µW. Decibels turn multiplication into addition, which is why link budgets are sums.

**Attenuation coefficient** α, in dB/km, gives total fibre loss α × L. Modern single-mode fibre achieves about 0.35 dB/km at 1310 nm and 0.20 dB/km at 1550 nm, near the theoretical limit set by Rayleigh scattering from frozen-in density fluctuations in the glass. Rayleigh scattering falls as 1/λ⁴, which is why longer wavelengths lose less: scattering at 850 nm is (1550/850)⁴ ≈ 11 times stronger than at 1550 nm. Absorption peaks from hydroxyl impurities near 1383 nm historically split the spectrum into windows at 1310 and 1550 nm; modern low-water-peak fibre opens the whole band. Plastic fibre, by contrast, loses about 150 dB/km at 650 nm, fine for metres, hopeless for kilometres.

Check the scale: 0.20 dB/km over 100 km is 20 dB, so 1% of launched power survives. That is still easily detectable. The same 100 km of good coaxial cable at gigahertz frequencies would attenuate by thousands of decibels. This is the quantitative reason fibre owns long-distance communication.

## Dispersion: pulses spread

**Chromatic dispersion** arises because refractive index depends on wavelength, so the components of a pulse, which always spans some spectral width Δλ, travel at different group speeds. Pulse spreading is:

$$ Δt = |D| × L × Δλ $$

where D is the dispersion coefficient in ps/(nm·km). Standard fibre at 1550 nm has D ≈ 17 ps/(nm·km); near 1310 nm D crosses zero, which is why early systems used 1310 nm despite higher loss. A laser with Δλ = 0.1 nm over 80 km spreads by 17 × 80 × 0.1 = 136 ps. At 10 Gbit/s the bit period is 100 ps, so pulses overlap badly; dispersion compensation or narrower lasers are required. At 2.5 Gbit/s, period 400 ps, the same link is comfortable. Data rate, distance, and spectral width trade against each other through this one product.

**Polarisation mode dispersion** is a smaller effect: slight fibre asymmetry makes two polarisations travel at different speeds, spreading pulses by picoseconds over tens of kilometres. It matters only at high rates. Modal dispersion in multimode fibre was covered in Topic 4 and is far larger. Nonlinear effects at high launch power, Topic 7, add further limits: the signal itself changes the index it travels through.

## Splices, connectors, and amplifiers

Every joint costs loss. A good **fusion splice**, where fibre ends are arc-melted together, loses about 0.05 dB. A connector pair loses 0.2 to 0.5 dB. Dirt on a connector end face can cost several decibels and is the most common field fault; cleaning and inspection fix more links than any theory. Reflections at connectors also disturb lasers, so angled physical-contact connectors tilt the end face by 8° to throw reflections out of the core, reducing return loss to below −60 dB.

When loss accumulates beyond the receiver's reach, an **erbium-doped fibre amplifier** (EDFA) restores the signal optically: pump diodes at 980 or 1480 nm invert erbium ions in a doped fibre section, and the 1550 nm signal is amplified by stimulated emission, exactly Topic 1, without converting to electronics. Gains of 20 to 30 dB per amplifier, spaced 80 km apart, carry signals across oceans. Amplifiers add noise, amplified spontaneous emission, so the number of spans is limited by signal-to-noise ratio, not just power. Submarine cables also need electrical power fed from shore to run the amplifiers, thousands of volts down the cable centre conductor.

## The link budget

A **link budget** adds all losses and checks the received power against receiver sensitivity, the minimum power for acceptable error rate. Worked in dBm and dB, it is simple addition, and it decides whether a design works before anyone digs a trench.

Budget items: transmitter power, fibre loss αL, splice losses, connector losses, a safety margin of 3 dB for ageing and repairs, and receiver sensitivity. If received power exceeds sensitivity with margin to spare, the link closes. If not, options are a stronger transmitter, better fibre, fewer connectors, an amplifier, or a shorter route. Dispersion must be checked separately; a link can have plenty of power and still fail because pulses overlap.

> **Misconception:** "Fibre carries light at the speed of light, so latency is zero." Wrong twice. Light in fibre travels at c/n ≈ 2.0 × 10⁸ m/s, about 5 µs per kilometre, so a 10,000 km submarine path adds 50 ms one way before any electronics. Physics sets a floor under latency that no equipment upgrade removes; only shorter routes help.

## Measuring loss in the field

Two instruments verify a budget after installation. A **light source and power meter** measure end-to-end loss directly: launch known power, read received power, subtract. It gives one number and no location information. An **optical time-domain reflectometer** launches pulses and records backscattered and reflected light against time, hence against distance, producing a trace where splices, connectors, bends, and breaks appear at their positions. The OTDR is how a fault 30 km away is found from one end, in minutes, without digging. Its distance scale uses the fibre group index, so the index setting must match the fibre or every distance is wrong by that ratio.

Acceptance testing compares measured loss against the budget, splice by splice. A splice measuring 0.30 dB against a 0.05 dB allowance is redone before the crew leaves, because margin consumed by bad workmanship is margin unavailable for future repairs. The budget is therefore not paperwork; it is the contract between design and installation, checked with instruments.

## Worked examples

**Example 1 — attenuation.** Launch 0 dBm into 60 km of fibre at 0.22 dB/km. Fibre loss = 13.2 dB. Received power before other losses: −13.2 dBm = 10 raised to −1.32 mW ≈ 0.048 mW = 48 µW. Check: 10 dB would leave 100 µW; 13.2 dB leaves a bit under half of that. Correct.

**Example 2 — full budget.** Transmitter 0 dBm. Route 40 km at 0.25 dB/km: 10 dB. Ten splices at 0.05 dB: 0.5 dB. Four connectors at 0.3 dB: 1.2 dB. Margin 3 dB. Total loss 14.7 dB, received −14.7 dBm. Receiver sensitivity −28 dBm. Margin beyond sensitivity: 13.3 dB. The link closes easily; in fact it could run much farther or accept many more splices.

**Example 3 — dispersion limit.** D = 17 ps/(nm·km), laser Δλ = 0.05 nm, rate 10 Gbit/s, bit period 100 ps. Allow spreading up to half a period, 50 ps. Maximum length L = 50/(17 × 0.05) = 59 km. Beyond that, compensate dispersion or narrow the laser. Note the budget of Example 2 would allow far more distance on power alone; dispersion is the binding constraint here.

## Calculation exercises

1. Convert to dBm: 2.0 mW, 0.50 mW, 10 µW. Convert −20 dBm and +13 dBm to milliwatts.
2. Fibre loss is 0.20 dB/km. How far until power falls to 1% of launch? To 0.1%?
3. A link launches −3 dBm, loses 18 dB in fibre and joints, receiver sensitivity −30 dBm. Find received power and margin.
4. Plastic fibre loses 0.15 dB/m. Find loss over 20 m and surviving power fraction.
5. D = 17 ps/(nm·km), Δλ = 0.2 nm, L = 50 km. Find pulse spreading and compare with bit period at 2.5 Gbit/s.
6. An EDFA gives 25 dB gain to a −20 dBm signal. Find output in dBm and mW. If fibre after it loses 0.22 dB/km, how far to fall back to −20 dBm?
7. A dirty connector adds 4 dB loss. By what factor does received power drop?
8. Two cities are 3000 km apart by fibre. Find one-way propagation delay with n = 1.47, and round-trip delay.

## Essay prompts

1. Explain why 1550 nm won for long haul despite zero dispersion at 1310 nm, naming the two technologies that changed the balance.
2. A link has 15 dB power margin but high error rate at 10 Gbit/s. Diagnose two possible causes that power measurements would miss.
3. Submarine cables are limited by noise, not power. Explain why amplifiers cannot simply be made stronger to cross any ocean.

## Solutions

1. 2.0 mW = +3.0 dBm. 0.50 mW = −3.0 dBm. 10 µW = 0.010 mW = −20 dBm. −20 dBm = 0.010 mW. +13 dBm = 20 mW.
2. 1% is 20 dB, so L = 20/0.20 = 100 km. 0.1% is 30 dB, L = 150 km.
3. Received = −3 − 18 = −21 dBm. Margin = −21 − (−30) = 9 dB.
4. Loss = 3.0 dB, surviving fraction = 10 raised to −0.30 = 0.50. Half the power survives 20 m of plastic fibre, ignoring coupling losses.
5. Δt = 17 × 50 × 0.2 = 170 ps. Bit period at 2.5 Gbit/s = 400 ps. Spreading is 42% of a period: workable but not comfortable.
6. Output = +5 dBm = 3.2 mW. To lose 25 dB at 0.22 dB/km needs 114 km.
7. Factor = 10 raised to −0.40 = 0.40. Received power falls to 40%, a 60% drop from one dirty connector.
8. One way: t = n L/c = 1.47 × 3.0 × 10⁶/3.00 × 10⁸ = 14.7 ms. Round trip 29 ms, before equipment delays.

## Summary

Fibre loss is accounted in decibels: 3 dB halves power, dBm measures absolute power, and modern fibre loses about 0.20 dB/km at 1550 nm, limited by Rayleigh scattering falling as 1/λ⁴. Chromatic dispersion spreads pulses by |D| L Δλ and often limits rate before loss does. Splices cost about 0.05 dB, connectors a few tenths, dirt several decibels. EDFAs restore power optically but add noise. A link budget sums transmitter power, all losses, margin, and receiver sensitivity, with dispersion checked separately.

**What you can now do:** convert between mW, dB, and dBm, build a link budget, estimate dispersion-limited distance, and compute fibre latency.

Forward link: Topic 6 uses coherence for something stranger than communication: recording and reconstructing the full wavefront in holography.
