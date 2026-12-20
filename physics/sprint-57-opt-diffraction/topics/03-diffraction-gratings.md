# Topic 3 — Diffraction Gratings: Many Slits, Sharp Orders

Hold a CD under a lamp in an equatorial town and tilt it. Rainbow bands sweep across the surface. No pigment does that. The CD surface carries spiral tracks spaced about 1.6 μm apart, and that regular spacing is a **diffraction grating**: many equally spaced openings or reflecting grooves that send each wavelength to its own sharp angle. A single slit spreads colours into a smear. A grating sorts them into lines you can measure. Spectrometers, wavelength meters, and much of astronomy run on this device.

## From two slits to many

Two slits separated by d give interference maxima where path difference d sin θ equals a whole number of wavelengths. Add more slits with the same spacing. Maxima stay at the same angles, because every slit pair agrees there. Between maxima, cancellation becomes more complete and peaks become narrower. With N slits, peak width in angle is of order λ ÷ (N d). The total ruled width W = N d acts like one big aperture for sharpness, while spacing d sets the angles.

A **diffraction grating** is an array of N equally spaced slits or grooves with spacing d, also called the **grating period**. A transmission grating passes light through slits. A reflection grating reflects from grooves; CDs, DVDs, and most spectrometer gratings work in reflection. The **grating equation**, for normal incidence, is:

$$ d sin θ = m λ,   m = 0, ±1, ±2, ... $$

m is the **diffraction order**. m = 0 is the **zero order**: all wavelengths overlap at θ = 0, white, undispersed, like a mirror reflection. Higher orders disperse: larger λ goes to larger θ within each order. Note the contrast with single-slit minima, a sin θ = m λ. Same form, opposite meaning: grating maxima, slit minima. Confusing them is the classic error. The letters help: d for grating spacing gives maxima; a for slit width gives minima.

Groove density is usually quoted in lines per millimetre. 600 lines per mm means d = 1 mm ÷ 600 = 1.67 μm. 1200 lines per mm means d = 0.833 μm. Finer gratings spread orders wider and allow fewer orders, because m λ must not exceed d: |m| ≤ d ÷ λ. For d = 1.67 μm and λ = 550 nm, m_max = 3.03, so orders 0, ±1, ±2, ±3 exist, the third at a grazing angle. For a CD, d = 1.6 μm, red λ = 650 nm: first order sin θ = 0.406, θ ≈ 24.0°, second order sin θ = 0.813, θ ≈ 54.3°, third order impossible. That matches the two rainbow fans you see on a CD.

## Envelope: missing orders

Real grating slits have width a, not zero. The pattern is the many-slit interference peaks multiplied by the single-slit envelope of Topic 1. Where the envelope has a minimum, that grating order is suppressed: a **missing order**. If d = 3a, envelope minima sit at a sin θ = λ, 2λ, ..., which coincide with grating orders m = 3, 6, .... Orders 3 and 6 vanish. Designers choose groove shape, **blazing**, to push light into a chosen order instead of wasting it in zero order. A **blazed grating** has sawtooth grooves angled so specular reflection from each groove face coincides with the desired order. Efficiency can exceed 70% in that order. Without blazing, most light may sit uselessly in m = 0.

## Dispersion: angle per wavelength

**Angular dispersion** is how fast angle changes with wavelength, dθ ÷ dλ. Differentiate the grating equation at fixed m: d cos θ × dθ = m dλ, so:

$$ dθ ÷ dλ = m ÷ (d cos θ) $$

Higher order, finer grating, and larger θ all increase dispersion. Example: 600 lines per mm, d = 1.67 μm, m = 1, λ = 550 nm, θ = 19.3°, cos θ = 0.944. Dispersion = 1 ÷ (1.67 × 10^-6 × 0.944) = 6.35 × 10^5 rad per metre of wavelength, which is 6.35 × 10^-4 rad per nm, or 0.036° per nm. Sodium lines at 589.0 nm and 589.6 nm differ by 0.6 nm, so their angles differ by 0.022°. Small, but a lens of focal length 0.50 m turns that into 0.19 mm on a detector. Measurable. Topic 4 builds the instrument.

Orders overlap when m λ for one colour equals (m + 1) λ for another. First-order red at 700 nm and second-order violet at 350 nm share an angle. Spectrometers use filters, **order-sorting filters**, to block unwanted orders. The wavelength range free of overlap in one order is the **free spectral range**, roughly λ ÷ m. Higher order gives more dispersion but smaller free range. Trade-offs everywhere.

## Resolving power

Dispersion spreads lines. Peak sharpness decides whether two close lines separate. The **resolving power** R is:

$$ R = λ ÷ Δλ = m N $$

Δλ is the smallest wavelength difference the grating can separate, by a Rayleigh-style criterion: maximum of one line falls on first minimum of the other. N is the number of illuminated grooves. This is a beautiful result: order times grooves. Illuminate 25 mm of a 1200 lines per mm grating: N = 30000. In first order, R = 30000, so at λ = 600 nm, Δλ = 600 ÷ 30000 = 0.020 nm. Sodium doublet needs only R = 589 ÷ 0.6 ≈ 980. A modest grating crushes it, if fully illuminated and well aligned. Illuminate only 2 mm and N falls to 2400, R = 2400, still enough for sodium, marginal for finer structure.

Check the logic against Topic 2: total width W = N d sets angular peak width about λ ÷ (W cos θ). Dispersion converts wavelength difference to angle. Setting angle separation equal to peak width gives Δλ = λ ÷ (m N). Aperture width is again the fundamental resource. A grating is a wide aperture sliced into pieces that redirect light usefully.

## Gratings versus prisms

A prism disperses because index n depends on λ, strongly in blue, weakly in red, nonlinearly. A grating disperses by geometry, nearly linearly in λ within an order, with dispersion rising toward red at fixed order through cos θ. Gratings give higher resolving power for size, work in reflection for ultraviolet and infrared where glass absorbs, and can be replicated cheaply in plastic. Prisms give one clean spectrum, no overlapping orders, high throughput. Modern instruments mostly choose gratings and manage orders with filters. Neither is "better" outside a specification: range, resolution, throughput, cost.

> **Misconception:** "More lines per millimetre is always better." Wrong. Finer spacing increases dispersion but reduces the number of orders, pushes angles toward grazing where efficiency and aberrations worsen, and shrinks free spectral range in high orders. A 300 lines per mm grating may be right for a broad visible survey; 2400 lines per mm suits narrow-band work. Match d and m to the job, then illuminate as many grooves as you can.

## Worked examples

**Example 1 — CD angles.** CD track spacing d = 1.60 μm. Green λ = 532 nm, normal incidence reflection treated like transmission angles from the normal. First order: sin θ = 532 × 10^-9 ÷ 1.60 × 10^-6 = 0.333, θ = 19.4°. Second: sin θ = 0.665, θ = 41.7°. Third: sin θ = 0.998, θ ≈ 86°, essentially grazing and useless. So you expect two strong rainbow fans. Observation agrees.

**Example 2 — identify a wavelength.** Grating 1200 lines per mm, d = 0.833 μm. A first-order line appears at θ = 45.0°. λ = d sin θ ÷ m = 0.833 × 10^-6 × 0.707 = 5.89 × 10^-7 m = 589 nm. Sodium yellow. Check order: if it were second order, λ = 295 nm, ultraviolet, invisible. So first-order sodium is the consistent reading.

**Example 3 — resolving power design.** Separate lines at 656.3 nm differing by 0.10 nm, hydrogen alpha region. Need R = 656.3 ÷ 0.10 ≈ 6560. With 600 lines per mm in m = 2, need N = R ÷ m = 3280 grooves, width = 3280 ÷ 600 per mm ≈ 5.5 mm illuminated. Feasible on a bench. In m = 1, need 11 mm. Higher order buys compactness, costs free spectral range: λ ÷ m ≈ 328 nm in second order, still comfortable here.

## Calculation exercises

1. Grating 500 lines per mm, λ = 600 nm. Find angles for m = 1 and m = 2, and m_max.
2. DVD track spacing is 0.74 μm. For λ = 650 nm, find first-order angle and state whether second order exists.
3. A first-order line at 30.0° from a 1000 lines per mm grating: find λ. What second-order wavelength shares that angle?
4. Grating d = 2.00 μm, slit width a = 0.50 μm. Which orders are missing?
5. Compute dispersion in degrees per nm for 1200 lines per mm, m = 1, λ = 500 nm.
6. Illuminate 10 mm of 1800 lines per mm grating in m = 1. Find R and Δλ at 400 nm.
7. Sodium doublet separation 0.6 nm at 589 nm. Minimum N in m = 1? Width needed at 600 lines per mm?
8. Free spectral range estimate at λ = 600 nm for m = 1, 2, and 5. Comment on filter needs.

## Essay prompts

1. Derive R = m N in words from peak width and dispersion. Why does illuminating more grooves help even though d and m stay fixed?
2. Compare prism and grating spectrometers for: school lab visible spectrum, ultraviolet astronomy, and high-resolution stellar radial velocity. Justify each choice.
3. A CD and a DVD both make rainbows, but DVD colours spread wider and fewer orders appear. Explain with d, and predict what a Blu-ray disc, track spacing 0.32 μm, does to visible light at normal incidence.

## Solutions

1. d = 2.00 μm. m = 1: sin θ = 0.300, θ = 17.5°. m = 2: sin θ = 0.600, θ = 36.9°. m_max = d ÷ λ = 3.33, so m up to 3.
2. sin θ = 650 × 10^-9 ÷ 0.74 × 10^-6 = 0.878, θ = 61.4°. Second order needs sin θ = 1.76, impossible. Only zero and first orders.
3. d = 1.00 μm. λ = 1.00 × 10^-6 × sin 30° = 500 nm. Same angle in m = 2 means λ = 250 nm.
4. d ÷ a = 4, so envelope minima coincide with m = 4, 8, ... Those orders are missing.
5. d = 0.833 μm. sin θ = 500 ÷ 833 = 0.600, θ = 36.9°, cos θ = 0.800. Dispersion = 1 ÷ (0.833 × 10^-6 × 0.800) = 1.50 × 10^6 rad per m = 1.50 × 10^-3 rad per nm = 0.086° per nm.
6. N = 10 × 1800 = 18000. R = 18000. Δλ = 400 ÷ 18000 = 0.022 nm.
7. R_needed = 589 ÷ 0.6 ≈ 982. N_min ≈ 982 grooves in m = 1. Width = 982 ÷ 600 ≈ 1.6 mm. In practice illuminate more for margin and intensity.
8. λ ÷ m: 600 nm, 300 nm, 120 nm. Higher orders need narrower order-sorting filters and cover less range per exposure.

## Summary

A grating of spacing d gives sharp maxima at d sin θ = m λ, with zero order undispersed and higher orders dispersing λ to larger θ. Single-slit envelope and blazing control how much light each order receives; missing orders occur where envelope minima coincide with grating maxima. Angular dispersion is m ÷ (d cos θ). Resolving power is R = λ ÷ Δλ = m N for N illuminated grooves. Orders overlap beyond the free spectral range, about λ ÷ m.

**What you can now do:** predict grating angles, identify wavelengths, choose groove density and order, compute dispersion and resolving power, and explain CD and DVD rainbows quantitatively.

Forward link: Topic 4 turns the grating into a working spectrometer: slit, collimator, camera lens, detector, calibration, and the errors that actually limit measurements.
