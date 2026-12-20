# Evaluation — PHYS-057 Diffraction and Resolution

Sprint UUID: 49c84f79-37ec-4dc9-bb5a-2e22b31b8895

This evaluation is the only part of the sprint fed back to adapt future material. The practical project and engineering appendix are not evaluated. Answer all questions. Show working, units, angle conventions, and which criterion you use where resolution is involved. A wrong answer with visible working is valuable data: it shows exactly where the gap is. A blank shows nothing. There are no solutions in this PDF.

Rules: work alone, no searching for answers, calculator allowed, formula sheet not allowed beyond what you remember. If you forget a formula, write what you do remember and continue; that itself is data. Suggested time: 90 to 120 minutes in one or two sittings. Submit answers with the sprint UUID above, by QR code scan where provided or by copying the UUID text exactly. State time taken in the self-report.

Constants you may use: visible reference λ = 550 nm unless stated, 1 rad = 206265 arcseconds, c = 3.00 × 10^8 m per second, copper Kα λ = 0.154 nm.

How to answer calculation questions: write the governing equation first, in symbols, before substituting numbers. State angle convention every time it could be ambiguous: from the normal for slit, grating, and Airy angles; from the lattice planes for Bragg θ, with detector angle 2θ named separately. Keep radians and degrees labelled, never bare numbers for angles. Convert nanometres, micrometres, and millimetres to metres or to a consistent unit before dividing, and show that conversion when exponents are involved, because most lost marks in this sprint will be powers of ten, not physics. Finish each answer with a check: a limiting case, a scaling comparison, a unit check, or an order-of-magnitude sanity statement. Example of acceptable check style: doubling aperture should halve angle, and it does; wavelength longer than grating spacing cannot give first order, and it does not. If your result violates sin θ ≤ 1, λ ≤ 2d for Bragg first order, NA ≤ n, or m λ ≤ d for a grating, stop and find the error instead of reporting an impossible number. Impossible numbers reported confidently are worse than wrong numbers flagged as suspicious, because they show the check was skipped.

How to answer essay questions: define terms before using them, give mechanism before conclusion, and attach at least one equation and one concrete number to each major claim. Distinguish diffraction limit from practical limit in every design answer: atmosphere, aberrations, sampling, contrast, noise, specimen damage, cost, and safety are not footnotes, they are part of the answer. Where a criterion is conventional, Rayleigh above all, say so and state conditions. Where a method beats a classical limit, name the extra assumption or measurement that makes it legitimate. Length target is roughly 150 to 250 words per essay: enough for mechanism, number, and trade-off, not a retelling of the topic. Bullet points are allowed if each bullet carries a complete claim. Vague adjectives without numbers, such as very sharp, extremely small, or high resolution, earn nothing unless followed by the quantity they summarise.

## Calculation questions

1. Green light λ = 532 nm passes a slit a = 0.060 mm. Screen L = 2.40 m. Find first-minimum angle, central maximum width, and angle of third minimum. State whether small-angle approximation is justified.
2. A hair of unknown thickness acts as an obstacle giving first minima separated by 18 mm on a screen 1.80 m away, λ = 650 nm. Estimate hair thickness. State assumption linking hair to slit pattern.
3. Circular aperture D = 120 mm, λ = 550 nm. Find Airy radius angle in arcseconds and Airy disc diameter on sensor for f = 600 mm. What f-number is this, and check disc diameter by 2.44 λ N.
4. Camera at f/11, λ = 550 nm, pixel pitch 4.0 μm. Find Airy disc diameter in μm and in pixels. At what f-number does disc diameter equal 8.0 μm?
5. Grating 900 lines per mm, λ = 589 nm, normal incidence. Find d, first and second order angles, and maximum order.
6. A grating line in first order at θ = 38.0° with 1200 lines per mm. Find λ. What wavelength in second order falls at same angle, and how would you exclude it?
7. Grating 600 lines per mm illuminated over 30 mm, m = 2, λ = 650 nm. Find N, resolving power R, and Δλ. Is second order geometrically allowed at this λ? Show check.
8. Spectrometer linear dispersion 0.25 mm per nm, slit image width 75 μm. Find slit-limited Δλ and R at 550 nm. Grating alone gives R = 30000. Which limits, by what factor?
9. Two stars separated by 0.80 arcseconds, λ = 550 nm. Minimum telescope D by Rayleigh? Seeing is 1.4 arcseconds. What actually limits a ground long exposure, and name two methods to do better.
10. Microscope objective NA = 1.25 oil, λ = 500 nm. Find s_min. Can it resolve points 250 nm apart? What NA would a dry objective need, and is that possible?
11. Objective NA = 0.85, useful magnification range? Sensor pixel 6.0 μm, total magnification 50×: specimen-plane pixel size, and sampling compared with s_min at λ = 550 nm.
12. Powder peak at 2θ = 36.0°, copper Kα λ = 0.154 nm. Find d. A second peak at 2θ = 76.0°: find its d and ratio to first. State θ convention used.

## Essay questions

1. A student says: "Diffraction is light bending around edges, resolution is magnification, and a bigger telescope always resolves finer." Correct all three claims precisely, with one equation and one number for each correction.
2. Compare single slit, grating, and crystal as diffracting structures. What sets angles, what sets sharpness, what sets which orders or peaks are strong? Include scale of spacing versus λ in each case.
3. Design choices: choose aperture and wavelength strategy for (a) resolving double stars from ground, (b) resolving bacteria structure, (c) identifying unknown mineral powder. Justify each with resolution formula, practical limit, and cost or safety constraint.
4. Explain empty magnification and detection versus resolution, using microscope virus example and telescope or camera example. Why can super-resolution and interferometry legitimately beat classical Rayleigh separation, and what extra assumptions or measurements do they add?

## Self-report

Answer briefly and honestly. This section is not graded for correctness. It is used to adapt the next sprint.

1. Which topic was hardest, and at what exact step did you get stuck, if anywhere?
2. Which formulas can you write from memory: single-slit minima, Airy angle, grating equation, dispersion, R = m N, Rayleigh criterion, microscope s_min, Bragg's law? Mark each solid, shaky, or absent.
3. Did angle conventions cause errors: from normal versus from plane, θ versus 2θ, degrees versus radians? Give one example if so.
4. How long did the sprint take, in how many sittings, and was topic size right?
5. What is one claim in this sprint you still do not believe or do not understand, stated as sharply as you can?
6. Which worked example or exercise solution changed how you would approach a problem, and what will you do differently on the next sprint?
7. Rate confidence per topic, 1 to 5: single slit, circular aperture, gratings, spectrometers, Rayleigh, telescopes, microscopes, X-ray diffraction. Low ratings are useful data, not failure; they direct revision material to where it pays.
