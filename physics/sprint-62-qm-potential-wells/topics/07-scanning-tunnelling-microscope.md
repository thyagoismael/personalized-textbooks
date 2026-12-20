# Topic 7 — The Scanning Tunnelling Microscope

In 1981 Binnig and Rohrer at IBM Zurich built a microscope with no lenses. A sharp metal tip hovers about 0.5 nm above a conducting surface, close enough that electrons tunnel across the vacuum gap. Raster the tip across the surface, track the tunnelling current, and you map the surface atom by atom. Within a few years the instrument imaged silicon atoms in rows, moved individual atoms into patterns, and earned the Nobel Prize in 1986. It works because tunnelling current depends exponentially on distance: the gap is its own amplifier.

## Principle: current as a ruler

Tip and sample are electrodes separated by vacuum barrier of width a ≈ 0.4–1.0 nm and height set by work functions, φ ≈ 4–5 eV, so κ ≈ 10–11 nm⁻¹ for electrons near the Fermi level. Apply bias voltage V, typically 0.01–2 V. Electrons tunnel from filled states on one side to empty states on the other. Current follows Topic 5:

$$ I ∝ V × e^(−2κa) $$

at low bias, roughly. The distance sensitivity is brutal and useful: increasing a by 0.1 nm multiplies I by e^(−2 × 10 × 0.1) = e⁻² = 0.135. One ångström of extra gap cuts current by a factor of about 7–10. Conversely, measuring I to 1% precision resolves distance changes of about 0.0005 nm, a two-hundredth of an atomic diameter, in the vertical direction. No lens achieves this; exponential dependence does.

Typical operating point: a ≈ 0.6 nm, V = 0.1 V, I ≈ 1 nA. That is about 6 × 10⁹ electrons per second, each tunnelling through a 4 eV barrier. Reduce gap to 0.4 nm and current rises roughly e⁴ = 55-fold; crash risk rises faster. The feedback loop, below, exists to hold the gap in the narrow window where current is measurable but tip and sample do not touch. Contact is not tunnelling; it is a short circuit and usually a ruined tip.

## Two imaging modes

**Constant-current mode**: feedback electronics adjust tip height z continuously to hold I at a setpoint while scanning x-y. The recorded z(x, y) map is the image. Because I depends on both distance and the sample's electronic states, the image is a contour of constant tunnelling probability, close to surface topography for simple metals, but really a map of local density of states near the Fermi level. Atoms appear as bumps typically 0.01–0.1 nm high in the map, smaller than their physical size, because electronic contours are smoother than hard spheres.

**Constant-height mode**: tip scans at fixed z, current variations form the image. Faster, suitable for flat surfaces and video-rate movies of moving atoms, but a step edge or tall adsorbate crashes the tip. Mode choice is a risk-speed trade, familiar from any machining operation.

Lateral resolution comes from the same exponential: tunnelling is dominated by the single tip atom closest to the surface, because 0.1 nm farther atoms contribute ten times less current. A blunt tip still images sharply if one atom protrudes. When two atoms compete, double images and ghost features appear, the STM equivalent of a chipped cutting tool. Tip preparation, etching tungsten wire or cutting platinum-iridium, and in-situ conditioning by voltage pulses, is half the craft.

## What the image really shows

Bias voltage selects which electronic states tunnel. Positive sample bias probes empty states; negative probes filled states. Graphite, silicon, and molecules can look different, even inverted, at opposite bias, because different orbitals dominate. **Scanning tunnelling spectroscopy** (STS) parks the tip, sweeps V, and records dI/dV, proportional to local density of states at energy eV. STS measures superconducting gaps (millivolts), semiconductor band edges, and molecular orbitals, at a chosen atom. Topography plus spectroscopy at atomic scale is why STM remains a primary tool in nanoscience forty years on.

The famous silicon (111) 7×7 reconstruction image, bumps in a pattern repeating every 2.7 nm, settled a surface-science argument no diffraction average could. Later, Eigler and Schweizer positioned 35 xenon atoms on nickel to spell IBM, using tip-sample forces at low temperature to drag atoms. Single-atom manipulation led to atomic-scale data storage demonstrations, chlorine vacancies encoding bits at densities far beyond hard drives, still laboratory curiosities because throughput is glacial. STM writes one atom at a time; industry needs billions in parallel.

## Engineering the instrument

The physics is one exponential; the engineering is vibration, drift, and feedback. Gap stability needed: picometres over a scan of minutes. Building vibrations, acoustic noise, and thermal drift all exceed that raw. Solutions: spring suspension and eddy-current damping, rigid short mechanical loop between tip and sample, temperature stabilisation, and **piezoelectric scanners**, ceramic tubes that expand nanometres per volt, moving the tip with sub-atomic precision. Early instruments worked in air on graphite; modern ones run in ultra-high vacuum at liquid-helium temperature, 4 K or below, freezing diffusion and sharpening spectra. Even so, a skilled operator reads images sceptically: scan-direction streaks, tip changes mid-image (sudden contrast shift), and thermal drift shear are artefacts to recognise, not discoveries to publish.

Related instruments borrow the principle. Atomic force microscopy replaces tunnelling current with force on a cantilever, imaging insulators STM cannot. Near-field optical microscopy tunnels photons through a sub-wavelength aperture, frustrated total internal reflection at nanometre scale. The family resemblance is evanescent fields decaying over nanometres, measured before they die.

> **Misconception:** "STM photographs atoms, like a camera with very good zoom." It records no photons and forms no optical image. It maps tunnelling probability, an electronic quantity, point by point, sequentially. The bumps are where electrons tunnel most readily, usually but not always above atomic nuclei. Interpreting STM images requires electronic-structure knowledge; naive literal reading has misled beginners since 1981.

## Worked examples

**Example 1 — sensitivity.** κ = 10.5 nm⁻¹. Gap increases 0.05 nm, half an ångström, typical atomic corrugation. Current factor e^(−2 × 10.5 × 0.05) = e^(−1.05) = 0.35. A 65% current drop from half-ångström height change: easily measured, hence atomic corrugation is visible even though it is tiny.

**Example 2 — setpoint and gap.** Current 1 nA at gap 0.6 nm. Operator raises setpoint to 10 nA at same bias. Required gap change: factor 10 = e^(2κΔa), Δa = ln(10)/(2 × 10.5) = 2.30/21 = 0.11 nm closer. New gap ≈ 0.49 nm. Setpoint is a distance control in disguise.

**Example 3 — barrier height from data.** Measure I versus a by retracting tip: ln I falls linearly with slope −2κ. Slope measured −21 nm⁻¹ gives κ = 10.5 nm⁻¹, apparent barrier φ = (κ/5.12)² eV = 4.2 eV, consistent with metal work functions. This I(z) spectroscopy checks tip quality: slope far from expected means contaminated tip or sample.

## Calculation exercises

1. κ = 10 nm⁻¹. Gap shrinks by 0.02 nm. Factor change in I?
2. Current drops from 2 nA to 0.5 nA at fixed bias while scanning over a depression in constant-height mode. Estimate depth, κ = 10.5 nm⁻¹.
3. Setpoint 0.1 nA at gap 0.7 nm. Estimate gap for setpoint 5 nA, same bias, κ = 10 nm⁻¹.
4. Apparent barrier from I(z): ln I slope −18 nm⁻¹. Find κ and φ.
5. Bias doubles from 0.1 V to 0.2 V at fixed gap, low-bias regime. Approximate current change, and state one reason real data deviate.
6. Tip has two protruding atoms, one 0.15 nm closer to sample. Ratio of their current contributions, κ = 10.5 nm⁻¹.
7. Electrons per second at I = 50 pA. Why is this still a smooth current, not countable clicks, in normal STM bandwidth?
8. Thermal drift moves sample 0.1 nm per minute laterally. Scan takes 2 minutes for 10 nm image. Estimate image shear percentage.

## Essay prompts

1. STM vertical resolution reaches picometres while lateral resolution is atomic. Explain the asymmetry using exponential distance dependence and tip geometry.
2. An STM image of a molecule shows a bright lobe where no atom sits, at one bias polarity only. Explain using density of states, and design an STS test to confirm your interpretation.
3. Compare STM, AFM, and electron microscopy as surface tools: sample requirements, environment, speed, information type. Choose one for imaging an insulating polymer film in air and justify.

## Solutions

1. Factor e^(2 × 10 × 0.02) = e^0.4 = 1.49. About 50% increase for 0.2 ångström approach.
2. Ratio 4 = e^(2κΔa), Δa = ln4/21 = 1.386/21 = 0.066 nm deep. Sub-atomic depth, clearly resolved.
3. Ratio 50, Δa = ln50/20 = 3.91/20 = 0.196 nm closer. Gap ≈ 0.50 nm.
4. κ = 9 nm⁻¹. φ = (9/5.12)² = 3.1 eV. Slightly low, suggesting contamination or adsorbates lowering apparent barrier.
5. Roughly doubles, I ∝ V at low bias. Deviations: density of states varies with energy, barrier tilts at higher bias, states enter or leave the bias window.
6. Ratio e^(2 × 10.5 × 0.15) = e^3.15 ≈ 23. Closer atom dominates 23:1; image mostly single-atom sharp.
7. 50 × 10⁻¹²/1.602 × 10⁻¹⁹ ≈ 3.1 × 10⁸ electrons per second. Even at kilohertz bandwidth, 3 × 10⁵ electrons per sample average out shot noise to about 0.2%.
8. Drift 0.2 nm over 10 nm scan: 2% shear. Features slant; calibration against known lattice corrects it.

## Summary

The STM holds a metal tip within a nanometre of a conducting surface and measures tunnelling current I ∝ V e^(−2κa), κ ≈ 10 nm⁻¹. Ångström distance changes alter current tenfold, giving picometre vertical sensitivity and single-atom lateral resolution. Constant-current maps and dI/dV spectroscopy image electronic structure, not literal atomic billiard balls. Vibration isolation, piezo scanners, and feedback make the exponential usable.

**What you can now do:** convert current ratios to distance changes, extract apparent barrier height from I(z), and interpret STM contrast as density of states.

Forward link: Topic 8 surveys tunnelling devices that earn money or set limits: tunnel diodes, flash memory, Josephson junctions, and resonant tunnelling.
