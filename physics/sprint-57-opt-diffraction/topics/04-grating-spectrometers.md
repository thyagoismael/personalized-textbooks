# Topic 4 — Grating Spectrometers in Practice

A street lamp in an equatorial town looks yellow-white. Send its light through a slit, a grating, and a lens onto a phone camera, and the blur resolves into discrete bright lines on darkness: sodium vapour lamps emit strongly near 589 nm, with weaker lines elsewhere. An LED lamp gives a broad hump instead. That difference, line spectrum versus continuum, is chemical information obtained without touching the source. A **spectrometer** is the instrument that makes it quantitative: wavelength on one axis, intensity on the other, calibrated well enough to trust.

## Anatomy of a spectrometer

A basic grating spectrometer has five parts. An **entrance slit** defines a narrow source. A **collimating lens or mirror** makes rays from the slit parallel before they hit the grating, so incidence angle is well defined. The **grating** disperses by angle. A **camera lens or mirror** focuses each angle to a position on a detector. The **detector**, eye, film, CCD, or CMOS sensor, records intensity versus position.

Position on the detector maps to angle, x ≈ f θ for focal length f and small angles, more exactly x = f tan θ. Angle maps to wavelength through d sin θ = m λ. Calibration means measuring known lines, for example mercury or neon lamp lines, and fitting position to wavelength. Without calibration you have a pretty rainbow. With it you have data.

The entrance slit width is the central compromise. Narrow slit: sharper lines, less light. Wide slit: brighter, but each wavelength's image is a wide slit image, and close lines merge. Slit-limited resolution often binds before grating R = m N does. A spectrometer is a chain; the weakest link sets performance. That sentence generalises to most engineering.

## Linear dispersion and detector sampling

**Linear dispersion** is position change per wavelength on the detector, dx ÷ dλ. It equals focal length times angular dispersion:

$$ dx ÷ dλ = f m ÷ (d cos θ) $$

Example: f = 0.50 m, 600 lines per mm, m = 1, θ near 19°, angular dispersion 6.35 × 10^-4 rad per nm from Topic 3. Linear dispersion = 0.50 × 6.35 × 10^-4 m per nm = 3.2 × 10^-4 m per nm = 0.32 mm per nm. Sodium doublet, 0.6 nm apart, separates by 0.19 mm. A detector with 5 μm pixels samples that with about 38 pixels between lines. Plenty. A phone camera behind a CD grating has far shorter effective f and coarser sampling, yet still separates sodium lines from mercury green at 546 nm, because 43 nm at even 0.02 mm per nm is 0.86 mm.

**Sampling** matters: to record a line profile faithfully, pixel size should be at most about half the line width on the detector, a Nyquist rule of thumb. Finer pixels than that add data, not information. Coarser pixels throw resolution away after you paid for it in grating and optics.

## Resolution budget

Three effects broaden a spectral line. First, grating diffraction: Δλ_grating = λ ÷ (m N). Second, slit width: slit image width on detector divided by linear dispersion. Third, aberrations and detector pixel size, converted the same way. The observed width is roughly the combination, often estimated by adding squares and taking the square root when effects are independent.

Worked budget: λ = 589 nm, grating 1200 lines per mm illuminated over 20 mm, m = 1. N = 24000, R = 24000, Δλ_grating = 589 ÷ 24000 ≈ 0.025 nm. Slit image width 50 μm, linear dispersion with f = 0.25 m: angular dispersion for this grating at 589 nm, sin θ = 589 ÷ 833 = 0.707, θ = 45°, dispersion = 1 ÷ (0.833 × 10^-6 × 0.707) = 1.70 × 10^-3 rad per nm. Linear: 0.25 × 1.70 × 10^-3 = 4.25 × 10^-4 m per nm = 0.425 mm per nm. Slit contribution: 0.050 mm ÷ 0.425 mm per nm ≈ 0.12 nm. Slit dominates grating by about five times. Narrowing the slit to 10 μm image width brings slit term to 0.024 nm, matching grating, at one fifth the light. That is the real design conversation, in numbers.

## Types: transmission, reflection, echelle, concave

School spectrometers often use transmission gratings and a telescope on a rotating arm, measuring θ directly with a vernier. Research instruments favour reflection gratings and mirrors, avoiding glass absorption and chromatic aberration. An **echelle grating** uses coarse spacing, tens of lines per mm, in very high orders, m = 50 to 100 or more, with a second disperser crossing the orders into a two-dimensional pattern. R = m N becomes huge: m = 80 and N = 1000 gives R = 80000. Astronomical spectrographs reach R above 100000 this way, measuring stellar radial velocities from Doppler shifts of metres per second. A **concave grating** curves the grating so it focuses as well as disperses, reducing parts, common in compact ultraviolet instruments.

Fibre-fed spectrometers, common in labs and industry, deliver light through an optical fibre to a fixed bench instrument. Stability improves; throughput depends on fibre coupling. The physics inside is unchanged: slit, collimate, disperse, focus, detect.

## Calibration and errors

Calibration lines must span the range. Fit λ as a function of pixel with a low-order polynomial, check residuals, and distrust extrapolation beyond the outermost known line. Temperature shifts grating spacing and bench length; a 10 °C change can shift lines by amounts that matter at high R. Stray light, light reaching the detector without proper dispersion, fills in dark regions and corrupts weak-line intensities. Second-order contamination puts ultraviolet lines on top of visible ones unless filters block them.

Intensity calibration is separate from wavelength calibration. Grating efficiency varies with λ and polarisation, detector sensitivity varies with λ, so raw counts are not source spectrum until corrected with a known lamp. Many disputes in spectroscopy are really uncalibrated intensity disputes.

A cheap build teaches all of this. Cardboard tube, slit from two razor blades or foil edges, CD fragment as reflection grating, phone camera as detector. You will not reach R = 24000. You will see sodium lines, mercury lines, LED continuum, and the slit-width trade-off with your own hands. The practical project formalises a version of this.

> **Misconception:** "A spectrometer measures colour directly, so calibration is a formality." Wrong. It measures position or angle. Wavelength comes from d sin θ = m λ plus a calibration fit, and intensity comes only after efficiency correction. Skip calibration and a 2 nm systematic error can misidentify a line, or fake a Doppler shift of about 1000 km per second at 600 nm. Instruments measure proxies. Physics converts them.

## Worked examples

**Example 1 — Doppler shift.** Hydrogen alpha at 656.3 nm appears shifted by +0.22 nm in a galaxy spectrum. For speeds well below c, Δλ ÷ λ = v ÷ c. v = c × 0.22 ÷ 656.3 = 3.00 × 10^8 × 3.35 × 10^-4 ≈ 1.0 × 10^5 m per second = 100 km per second, receding. Required R to see the shift as a displacement is modest, λ ÷ Δλ ≈ 3000. Measuring it to 1% needs centroid precision, not just resolution, and excellent calibration.

**Example 2 — choose focal length.** Need linear dispersion 0.10 mm per nm with 600 lines per mm, m = 1, angular dispersion 6.35 × 10^-4 rad per nm. f = (0.10 mm per nm) ÷ (6.35 × 10^-4 rad per nm) = 1.0 × 10^-4 ÷ 6.35 × 10^-4 ≈ 0.157 m. A 160 mm camera lens suffices. Check units: metres per nm divided by radians per nm gives metres, radian dimensionless. Good.

**Example 3 — slit versus grating.** Instrument from the budget section, slit image 100 μm, linear dispersion 0.425 mm per nm. Slit Δλ = 0.100 ÷ 0.425 ≈ 0.235 nm, R_slit ≈ 589 ÷ 0.235 ≈ 2500. Grating alone promised 24000. The slit throws away a factor near ten. Conclusion: narrow slit or accept R near 2500. No grating upgrade fixes a wide slit.

## Calculation exercises

1. f = 0.30 m, angular dispersion 1.0 × 10^-3 rad per nm. Find linear dispersion in mm per nm and separation of lines 2.0 nm apart.
2. Lines at 546.1 nm and 579.1 nm, mercury, fall 12.0 mm apart on a detector. Find linear dispersion. Predict separation of sodium doublet, 0.6 nm.
3. Grating R = 20000 at 500 nm. Find Δλ_grating. Slit term is 0.080 nm. Which dominates, and what is R if slit dominates?
4. Echelle m = 60, N = 1500. Find R and Δλ at 600 nm.
5. A line shifts from 500.0 nm to 500.5 nm. Find radial velocity and direction.
6. Detector pixels 10 μm, linear dispersion 0.20 mm per nm. How many nm per pixel? How many pixels across a 0.10 nm line width?
7. Calibration: pixel 200 is 450 nm, pixel 800 is 650 nm, linear fit. Find nm per pixel and wavelength at pixel 500.
8. Temperature expands grating spacing by 0.01%. At fixed θ, what fractional wavelength error results? At 600 nm, how many nm?

## Essay prompts

1. Design a school spectrometer to separate sodium doublet with margin, choosing grating, order, focal length, and slit. Show the resolution budget and state the weakest link.
2. Why do astronomers accept echelle complexity and overlapping orders instead of one clean low order? Answer with R = m N, free spectral range, and detector area.
3. A measured spectrum shows a bright line nobody expected. List four instrumental explanations to exclude before claiming a new element, and the test for each.

## Solutions

1. Linear dispersion = 0.30 × 1.0 × 10^-3 = 3.0 × 10^-4 m per nm = 0.30 mm per nm. Separation = 2.0 × 0.30 = 0.60 mm.
2. Δλ = 33.0 nm over 12.0 mm, so 0.364 mm per nm. Sodium separation = 0.6 × 0.364 ≈ 0.22 mm.
3. Δλ_grating = 500 ÷ 20000 = 0.025 nm. Slit 0.080 nm dominates. R ≈ 500 ÷ 0.080 = 6250.
4. R = 60 × 1500 = 90000. Δλ = 600 ÷ 90000 = 0.0067 nm.
5. Δλ ÷ λ = 0.5 ÷ 500 = 1.0 × 10^-3. v = 3.00 × 10^5 m per second, receding, redshift.
6. 10 μm = 0.010 mm. nm per pixel = 0.010 ÷ 0.20 = 0.050 nm per pixel. Line width 0.10 nm spans 2 pixels. Adequate sampling, barely.
7. Slope = 200 nm ÷ 600 pixels = 0.333 nm per pixel. At pixel 500, 300 pixels past 200: λ = 450 + 300 × 0.333 = 550 nm.
8. λ = d sin θ ÷ m, so fractional λ error equals fractional d error, 0.01% = 1.0 × 10^-4. At 600 nm, error = 0.060 nm. Significant at high R.

## Summary

A grating spectrometer collimates light from an entrance slit, disperses it by d sin θ = m λ, focuses angles to detector positions, and requires wavelength and intensity calibration. Linear dispersion is f m ÷ (d cos θ). Resolution is budgeted among grating R = m N, slit image width, aberrations, and pixel sampling; the slit often dominates. Echelle gratings reach very high R in high orders. Stray light, order overlap, and temperature shifts are standing error sources.

**What you can now do:** lay out a spectrometer, compute linear dispersion and sampling, build a resolution budget, calibrate with known lines, and convert line shifts to velocities.

Forward link: Topic 5 states the general resolution criterion behind all of this: when two points, lines, or features count as separate, and when they have merged beyond recovery.
