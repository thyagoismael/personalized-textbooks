# Practical Project — PHYS-065 Polariser Spin Analogy and Stern-Gerlach Simulation

This project is optional, for interest and embodiment only. It is not an assignment, is not evaluated or graded, does not unlock the next sprint, and is not fed back unless you voluntarily choose to discuss it.

## Goal

Use polarising filters to embody measurement-axis probabilities, then run a paper or spreadsheet simulation of sequential Stern-Gerlach measurements showing cos²(θ/2) for spin versus cos²θ for light polarisation. The contrast is the lesson: similar apparatus logic, different angle law, because photon polarisation and electron spin-1/2 differ.

## Physics used

A polariser passes light polarised along its axis. Malus's law: transmitted intensity I = I₀ cos²θ, where θ is angle between incoming polarisation and filter axis. Spin-1/2 prepared up along one axis, measured along axis at angle θ, gives up with probability cos²(θ/2), Topic 2. Sequential measurement updates state: after passing a filter or Stern-Gerlach selector, the system is in the selected state, and earlier axis information is lost. Three polarisers at 0°, 45°, 90° transmit light even though 0° and 90° alone transmit none, the optical analogue of z-x-z Stern-Gerlach reviving z-down outcomes.

## Materials

- Two or three polarising filters, cheap camera filters, polarised sunglasses lenses, or polarising film sheets (R$ 15–60)
- LED flashlight or phone torch, white card or wall, protractor or printed angle scale
- Optional phone light-meter app, or fixed-exposure phone camera, for relative intensity
- Paper, spreadsheet, or Python on any computer for simulation; no purchase needed
- Optional small neodymium magnets and iron filings or compass for field-gradient demonstration only, see safety

## Estimated cost and time

R$ 0–60 depending on filters already owned. About 60–90 minutes: polariser measurements 30 minutes, three-filter test 10 minutes, simulation and comparison table 30 minutes.

## Safety limits

Battery-powered LED or phone torch only. NO mains wiring, no opened lamps, no modified chargers, nothing connected to household supply. Do not stare into LED at close range and do not use laser pointers. Magnets, if used for optional gradient feel with a compass: keep small magnets away from children, pacemakers, bank cards, and phone storage areas; neodymium magnets pinch skin hard and shatter if snapped together, so handle one at a time, keep fingers clear, store separated with cardboard spacers, and never swallow-risk small magnets loose on a table. No heating, no chemicals, no high voltage. This project needs no magnet at all; skip magnets if any doubt.

## Steps

1. Darken room. Fix LED and first polariser so beam passes through filter onto white card. Mark filter axis orientation 0° with tape. This prepares polarised light, analogue of spin selection.
2. Place second polariser in beam. Rotate it to θ = 0°, 15°, 30°, 45°, 60°, 75°, 90° relative to first. At each angle record brightness: light-meter reading, fixed-exposure photo brightness estimate, or ranked visual scale if no meter.
3. Normalise readings by θ = 0° value. Compare with cos²θ. Note leakage at 90°: real filters are imperfect, expect 1–5% transmission, not exact zero.
4. Three-filter test: first 0°, last 90°, confirm near darkness. Insert middle filter at 45°. Observe transmission return. Rotate middle filter and find maximum near 45°.
5. Simulation: spreadsheet columns θ = 0° to 180° in 15° steps, spin P(up) = cos²(θ/2), polariser I/I₀ = cos²θ. Plot or tabulate both. Mark θ = 90°: spin 0.50, polariser 0.
6. Sequential simulation: start 10,000 spin-up z atoms. Apply x selector keeping x-up: multiply by cos²45° = 0.50. Apply z measurement: split remaining by cos²45° each way. Compare final z-down count with no x selector case, zero. Repeat logic for polarisers 0°, 45°, 90° using cos²45° twice: transmission 0.25 of polarised input.
7. Optional random simulation: coin-flip or spreadsheet random numbers for 200 atoms through z-x-z sequence using probabilities above. Compare counts with expected values and fluctuation scale.

## What to observe and record

Record filter angles, raw brightness, normalised intensity, cos²θ prediction, and percentage difference. Record three-filter brightness with and without middle filter. For simulation record table of θ, spin probability, polariser transmission, and sequential counts at each stage. Note filter leakage, ambient light, and meter saturation as error sources.

## Expected results

Polariser normalised intensity near: 0° 1.00, 15° 0.93, 30° 0.75, 45° 0.50, 60° 0.25, 75° 0.067, 90° near 0, realistically 0.01–0.05 leakage. Spin probability cos²(θ/2): 0° 1.00, 30° 0.93, 60° 0.75, 90° 0.50, 120° 0.25, 180° 0. Spin curve is polariser curve stretched by factor two in angle. Sequential spin: 10,000 z-up → 5,000 x-up → 2,500 z-up and 2,500 z-down. Three polarisers: 0° and 90° alone near zero; inserting 45° gives about 25% of light after first polariser, since cos²45° × cos²45° = 0.25. Measurement creates possibilities that were absent, in both systems.

## Troubleshooting

No extinction at 90°: filters may be circular polarisers from sunglasses or camera filters; try flipping one filter, or use linear polarising film. Brightness readings saturate: move card farther, dim LED, fix camera exposure, or measure reflected spot instead of direct beam. Angles drift: tape filters to cardboard rings with degree marks, rotate ring not film. Simulation mismatch: check degrees versus radians in spreadsheet cos function; convert θ to radians or use cos of half-angle in degrees with correct function setting. Random counts off: expected fluctuation near square root of count; 200 trials will not match percentages exactly.

## Harder variation

Simulate singlet correlations: two detectors at relative angle θ, singlet gives opposite outcomes with probability cos²(θ/2) in the convention of Topic 6, same outcomes sin²(θ/2). Tabulate correlation versus θ and compare with classical opposed-arrow prediction, which varies linearly with angle. Plot both and identify angles where they differ most, near 45° and 135°, the Bell-test regime. Or simulate Larmor precession: Bloch vector rotating at f_L for B = 0.10 T electron, phase after each nanosecond, and find pulse duration for π rotation with B₁ = 1 mT using Topic 5 numbers.
