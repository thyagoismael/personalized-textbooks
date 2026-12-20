# Practical Project — PHYS-064 Measuring Hydrogen Lines and Simulating Orbitals

This project is optional, for interest and embodiment only. It is not an assignment, is not evaluated or graded, does not unlock the next sprint, and is not fed back unless you voluntarily choose to discuss it. Do the spectral part only with borrowed institutional equipment. Do the simulation at home. Either half stands alone.

## Goal

Measure or read off Balmer series wavelengths, compare with Rydberg predictions, and estimate the Rydberg constant from your numbers. Then compute radial probability P(r) for 1s, 2s, and 2p, finding most probable radii, nodes, mean radii, and enclosed probabilities numerically.

## Physics used

Photon energy equals level difference: E_photon = 13.6 eV (1/n_f^2 − 1/n_i^2), with λ = hc/E_photon and hc = 1240 eV nm. Balmer lines end on n_f = 2. A diffraction grating separates wavelengths by d sin θ = m λ, for spacing d and order m. Radial probability is P(r) = |R(r)|^2 r^2, using R_10, R_20, R_21 from Topic 5. Most probable radius maximizes P(r). Enclosed probability and mean radius are integrals of P(r) and r P(r), done numerically by spreadsheet sums over small steps.

## Materials

- Borrowed hydrogen discharge tube with its manufactured supply, operated by its owning school or laboratory, plus grating slide, 500 or 1000 lines per mm (R$ 0 if borrowed)
- Home alternative: calibrated hydrogen spectrum image with wavelength scale (R$ 0)
- Optional grating film or CD fragment for ordinary lamps (R$ 0–20)
- Phone or computer with spreadsheet, or paper and calculator (R$ 0)
- Notebook, ruler, protractor if measuring angles (R$ 0–15)

## Estimated cost and time

R$ 0–35, assuming tube access is borrowed, not purchased. About 60 to 120 minutes total.

## Safety limits

Battery only for anything you power yourself. No mains wiring, no opening equipment, no homemade high-voltage supply. Discharge tubes need kilovolts: use only manufactured equipment under its owner's rules, insulation intact, or skip the tube and use the spectrum image. Eye safety: never stare into a discharge at close range, never aim optics at the Sun, no laser pointers for alignment. Keep liquids away from powered equipment. Stop and hand equipment back if insulation is damaged or anything smells hot or buzzes abnormally.

## Steps

1. Predict first: compute Balmer wavelengths for n_i = 3, 4, 5, 6 to n_f = 2. Write predictions before observing.
2. Observe through the grating, or examine the calibrated image. Identify red, blue-green, and violet lines. Record wavelengths and estimated uncertainty.
3. If using a bench grating, measure first-order angle θ for red and blue-green lines, compute λ = d sin θ. Keep grating perpendicular to line of sight.
4. Fit: plot 1/λ against (1/4 − 1/n_i^2). Slope estimates R_H. Compare with 1.097 × 10^7 m^-1.
5. Simulation: spreadsheet column x = r/a₀, 0 to 15, step 0.05. Compute P in units of 1/a₀: 1s as 4 x^2 exp(−2x); 2s proportional to x^2 (2 − x)^2 exp(−x); 2p proportional to x^4 exp(−x). Normalize each so sum of P Δx equals 1.
6. Find maxima, node positions, enclosed probability inside x = 1, 2, 3 for 1s by cumulative sum, and mean x by summing x P Δx for each state.
7. Plot P against x for all three states. Label peaks, nodes, tails.

## What to observe and record

Predicted versus measured wavelengths, percent differences, grating spacing and angles if used, R_H estimate with uncertainty. For simulation: most probable radius, mean radius, nodes, enclosed probabilities, in units of a₀ and nanometres. Note the 2s inner peak and how far tails extend.

## Expected results

Balmer lines: 656 nm, 486 nm, 434 nm, 410 nm. Agreement within about 1% with a grating slide, worse by eye. R_H near 1.10 × 10^7 m^-1, equivalent to 13.6 eV. Simulation: 1s peak at x = 1.00, mean x = 1.50, enclosed inside x = 1 near 32%, inside x = 3 near 94%. 2s node at x = 2, peaks near x = 0.76 and x = 5.24, mean x = 6.0. 2p peak at x = 4.0, mean x = 5.0, no finite radial node. Multiply x by 0.0529 nm for nanometres: 1s peak 0.0529 nm, 2p peak 0.212 nm. Disagreement beyond a few percent means check normalization and step size first.

## Troubleshooting

No lines: room too bright, grating rotated wrongly, tube not hydrogen. Darken room, rotate grating 90°, confirm label with owner. Smeared lines: source too wide or geometry off perpendicular. Wavelengths systematically off: grating spacing confused, 1000 lines per mm means d = 1.0 micrometre. Probabilities not summing to 1: normalization or Δx omitted. Peaks misplaced: exponents copied wrong, 1s P uses exp(−2x), 2s and 2p use exp(−x) after squaring.

## Harder variation

Add 3s, 3p, 3d from a reference table of radial functions. Verify node counts n − l − 1, peaks, and mean radii, and test mean potential energy against the virial prediction. Or analyse a helium or sodium spectrum, identify lines hydrogen formulas cannot explain, and attribute failure to screening and l-dependent energies. Or include the Balmer series limit near 365 nm and estimate ionization energy from n = 2 directly.
