# Topic 8 — Photonics Systems: Networks, Sensors, Lidar, and Manufacturing

A submarine cable lands on the Brazilian coast carrying terabits per second. A fibre Bragg sensor glued to a bridge reports strain. A lidar on a survey drone maps terrain through gaps in forest canopy. A fibre laser welds car bodies. None of these is a single device; each is a system combining source, guiding, modulation, detection, and signal processing. **Photonics** is that systems discipline: generating, guiding, controlling, and detecting light to do work. This topic assembles the sprint's pieces and shows the numbers that decide designs.

## Communication networks

Modern long-haul fibre carries many wavelengths at once: **wavelength-division multiplexing**, WDM. Each channel is a laser at a slightly different wavelength, modulated with data, combined into one fibre, amplified together by EDFAs, and separated at the far end by filters. Channel spacing of 100 GHz near 1550 nm corresponds to wavelength spacing Δλ = λ² Δf/c = (1.55 × 10⁻⁶)² × 10¹¹/3.00 × 10⁸ = 8.0 × 10⁻¹⁰ m = 0.80 nm. Dozens of channels, each at 100 to 400 Gbit/s, give tens of terabits per fibre. Coherent receivers mix the signal with a local laser and recover amplitude and phase, packing more bits per symbol, the optical analogue of modern radio. The limits are the ones from Topics 5 and 7: attenuation handled by amplifiers, dispersion compensated or processed digitally, nonlinear phase noise setting maximum launch power, and amplifier noise setting reach. Energy per bit in a modern transceiver is of order picojoules; the network's power bill is dominated by electronics and cooling, not by the light itself.

Access networks bring fibre to homes, FTTH, using passive splitters: one feeder fibre splits to 32 or 64 homes with no powered electronics in between, wavelengths separating downstream and upstream traffic. The split costs 15 to 18 dB of loss, which the link budget of Topic 5 must absorb. In a small town as elsewhere, the last metres are the expensive part: ducts, poles, drops, and installation labour, not the glass.

## Sensing with light

A **fibre Bragg grating** is a periodic index modulation written into a fibre core. It reflects a narrow wavelength band:

$$ λ_B = 2 n_eff Λ $$

where Λ is the grating period and n_eff the effective index. For λ_B = 1550 nm and n_eff = 1.45, Λ = 535 nm. Stretching the fibre or heating it shifts λ_B, about 1.2 pm per microstrain and 10 pm per degree Celsius. Interrogating the reflected wavelength measures strain or temperature, immune to electromagnetic interference, multiplexable by wavelength along one fibre, and safe in explosive atmospheres. Bridges, dams, pipelines, and aircraft wings carry such sensors.

Interferometric sensors use phase: a fibre loop gyroscope measures rotation by the Sagnac effect, guiding aircraft and spacecraft without moving parts. Distributed sensing sends pulses down a fibre and analyses backscattered light, turning kilometres of fibre into thousands of temperature or vibration sensors, monitoring pipelines and perimeters. Optical gas sensors tune a laser across a molecular absorption line and measure the dip; methane leaks, breath analysis, and industrial safety use this. In each case light is the probe because it is fast, non-contact, and sensitive to phase, wavelength, and absorption in ways electronics is not.

## Lidar and imaging

**Lidar** times laser pulses: distance = c Δt/2. A timing resolution of 1 ns gives range resolution 15 cm; 100 ps gives 1.5 cm. Scanning lidar maps terrain, forests, cities, and archaeological sites under canopy. Automotive lidar uses 905 nm or 1550 nm pulses; 1550 nm permits higher pulse energy under eye-safety rules because the cornea absorbs it before the retina, Topic 3, at the cost of more expensive detectors. Flash lidar and solid-state scanning are replacing spinning units. Time-of-flight cameras in phones use the same principle at short range for face recognition and photography depth.

Imaging photonics includes optical coherence tomography, OCT, which uses low-coherence interferometry to image retina and tissue layers micrometres deep, standard in ophthalmology. Confocal and two-photon microscopy, Topic 7, image cells. Machine vision with structured light measures parts on production lines. The common thread: coherence, timing, or wavelength selectivity extracts information that a plain camera cannot.

## Medicine, manufacturing, and energy

Lasers cut, weld, drill, and mark in manufacturing, Topic 3, with fibre lasers dominant for metals and CO₂ for organics. Additive manufacturing melts metal powder layer by layer with a scanning laser, building parts impossible to machine. In medicine: LASIK reshapes corneas with excimer ultraviolet, retinal photocoagulation seals leaking vessels, lithotripsy fragments kidney stones with pulsed lasers through fibres, and photodynamic therapy activates drugs with light. Photovoltaics is photonics in reverse, photons to electrons; solar cell efficiency limits and anti-reflection coatings are optical design. Lighting with LEDs, displays, and optical data storage complete the picture. Integrated photonics fabricates waveguides, modulators, and detectors on silicon chips, transparent above about 1.1 µm, promising cheaper transceivers and sensors manufactured like electronics.

Choosing a photonic solution starts from the target interaction: what wavelength is absorbed, what power or sensitivity is needed, what environment, what cost. Then source, delivery, detection, and safety follow. The physics in this sprint, inversion, cavity, guiding, loss, dispersion, coherence, nonlinearity, is the checklist.

> **Misconception:** "Photonics is just faster electronics, and will replace it." Wrong. Photons excel at transport and sensing but interact weakly with each other, making logic and memory hard. Real systems are hybrid: electronics computes and decides, photonics carries and measures. The boundary moves, but the division of labour is physical, not temporary.

## Reliability, standards, and cost

Photonic systems succeed when they are boring: standard connectors, specified loss budgets, eye-safe classes, and components with decades-long lifetimes. Telecom lasers are rated for 25-year service, with failure rates in parts per billion per hour, because a submarine repeater cannot be serviced. Standards bodies fix wavelength grids, connector geometries, and safety classes so equipment from different vendors interoperates; the 100 GHz WDM grid and the laser classes of Topic 3 are examples. Cost follows volume: a laser diode that cost hundreds of dollars in 1980 costs cents in optical-mouse and pointer volumes, while a stabilised single-frequency laser for metrology still costs thousands because few are made and stability is hard.

When evaluating a photonic product, separate the physics limit from the manufacturing cost. Loss, dispersion, coherence, and nonlinearity set what is possible; volume, packaging, and alignment labour set what it costs. Most price differences in catalogues are the second list wearing the clothes of the first.

## Worked examples

**Example 1 — WDM capacity.** 80 channels at 200 Gbit/s each: total = 16 Tbit/s per fibre. If a cable has 8 fibre pairs, capacity = 128 Tbit/s. Check plausibility: modern submarine cables are rated in exactly this range, hundreds of terabits per second. The glass is not the bottleneck; terminal electronics and power are.

**Example 2 — lidar range and timing.** A lidar measures round-trip time 6.7 µs. Distance = 3.00 × 10⁸ × 6.7 × 10⁻⁶/2 = 1005 m. To resolve 3 cm depth differences, timing must resolve Δt = 2 × 0.03/3.00 × 10⁸ = 2.0 × 10⁻¹⁰ s = 200 ps. Fast electronics, but routine.

**Example 3 — photodetector responsivity.** A photodiode converts photons to electrons with quantum efficiency η. Responsivity R = η λ/1.24 A/W, with λ in micrometres. At 1550 nm with η = 0.80: R = 0.80 × 1.55/1.24 = 1.0 A/W. Received power 10 µW gives photocurrent 10 µA. Check: each 0.80 eV photon yielding 0.8 electrons is exactly 1 A/W arithmetic.

## Calculation exercises

1. Channel spacing is 50 GHz near 1550 nm. Find wavelength spacing in nm.
2. A Bragg grating has period 530 nm in fibre of n_eff = 1.45. Find reflected wavelength. Strain shifts it 1.2 pm per microstrain; find shift for 500 microstrain.
3. Lidar pulse round trip is 2.0 µs in air. Find distance. What pulse duration gives 30 cm range resolution?
4. A photodiode at 1310 nm has η = 0.70. Find responsivity and photocurrent at 50 µW.
5. A splitter feeds 64 homes. Ideal splitting loss is 10 log₁₀(64) dB. Find it, and add 1 dB excess loss for a budget figure.
6. A transceiver uses 15 W to send 400 Gbit/s. Find energy per bit in picojoules.
7. OCT axial resolution is about λ²/(2 Δλ). For λ = 850 nm, Δλ = 50 nm, find resolution in air and in tissue of index 1.38.
8. A fibre laser welder delivers 3 kW at 35% wall-plug efficiency for 8 hours. Find electrical energy used in kWh and waste heat power.

## Essay prompts

1. Design a fibre link for a rural clinic 25 km from a town: choose wavelength, fibre type, transmitter, and budget items, and state what you would measure after installation.
2. Compare lidar at 905 nm and 1550 nm for a self-driving car, covering eye safety, detector cost, weather, and range.
3. Photonics and electronics divide labour in modern systems. Explain the physical reasons, and identify one task each side does badly.

## Solutions

1. Δλ = λ² Δf/c = (1.55 × 10⁻⁶)² × 5.0 × 10¹⁰/3.00 × 10⁸ = 4.0 × 10⁻¹⁰ m = 0.40 nm.
2. λ_B = 2 × 1.45 × 530 nm = 1537 nm. Shift = 500 × 1.2 pm = 600 pm = 0.60 nm.
3. Distance = 3.00 × 10⁸ × 2.0 × 10⁻⁶/2 = 300 m. Resolution 0.30 m needs Δt = 2 × 0.30/3.00 × 10⁸ = 2.0 ns pulse.
4. R = 0.70 × 1.31/1.24 = 0.74 A/W. Current = 0.74 × 50 × 10⁻⁶ = 37 µA.
5. 10 log₁₀(64) = 18.1 dB. With excess: about 19 dB, which the optical budget must supply.
6. Energy per bit = 15/4.0 × 10¹¹ = 3.75 × 10⁻¹¹ J = 37.5 pJ/bit.
7. Resolution = (850 nm)²/(2 × 50 nm) = 7225 nm ≈ 7.2 µm in air. In tissue divide by 1.38: about 5.2 µm.
8. Input power = 3/0.35 = 8.6 kW. Energy in 8 h = 69 kWh. Waste heat = 8.6 − 3.0 = 5.6 kW.

## Summary

Photonics systems combine sources, guiding, modulation, and detection. WDM packs dozens of channels, spaced 0.80 nm per 100 GHz at 1550 nm, into one fibre for tens of terabits per second. Bragg gratings, interferometers, and distributed sensing turn fibres into strain, temperature, and vibration sensors. Lidar ranges by c Δt/2, OCT images by low-coherence interference, and lasers manufacture and heal where wavelength and intensity are matched to the target. Electronics computes; photonics transports and measures.

**What you can now do:** estimate WDM capacity and spacing, Bragg sensor wavelengths and shifts, lidar range and timing, detector responsivity, splitter loss, and energy per bit.

Forward link: this closes the optics sequence. The evaluation tests the whole sprint; the appendix shows where each topic earns its keep in engineering practice.
