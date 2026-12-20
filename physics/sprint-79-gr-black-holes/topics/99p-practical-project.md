# Practical Project — PHYS-079 Simulating a Merger Chirp and a Black Hole Shadow

Optional, for interest only: not an assignment, not evaluated or graded, does not unlock the next sprint, not fed back unless you discuss it.

## Goal

Simulate the inspiral chirp of a merging binary black hole — frequency and time-to-merger as functions of chirp mass — and compute the angular size of black hole shadows for a table of real and hypothetical systems, checking both against the GW150914 and Event Horizon Telescope results in Topics 7 and 8.

## Physics used

Chirp mass M_chirp = (m₁m₂)^(3/5)/(m₁ + m₂)^(1/5); time to merger from wave frequency f: τ ≈ (5/256)(GM_chirp/c³)^(−5/3)(πf)^(−8/3); wave frequency is twice the orbital frequency; shadow radius b_c ≈ 2.60r_s with r_s ≈ 2.95 km per solar mass; angular diameter θ ≈ 2b_c/D.

## Materials

A phone or computer running on battery power only, unplugged, with a spreadsheet or Python (no cost); notebook and pen. No mains-powered equipment, no lasers, nothing to buy.

## Estimated cost and time

No cost; 1–2 hours.

## Safety limits

None beyond ordinary screen use. Work unplugged on battery power; recharge afterwards as usual.

## Procedure

1. Build a table of r_s, photon-sphere radius (1.5r_s), ISCO radius (3r_s), and shadow diameter (5.20r_s) for masses 10, 30, 10⁶, 4.3 × 10⁶, and 6.5 × 10⁹ M_sun.
2. For M87∗ (6.5 × 10⁹ M_sun, 16.8 Mpc) and Sagittarius A∗ (4.3 × 10⁶ M_sun, 8.2 kpc), compute the shadow angular diameter in microarcseconds (1 rad = 206265 arcseconds; 1 pc = 3.09 × 10¹⁶ m). Compare with the measured ring diameters, about 42 and 52 microarcseconds.
3. Chirp simulation: for M_chirp = 28 M_sun (GW150914-like), tabulate τ at f = 20, 30, 35, 50, 75, and 100 Hz. Confirm τ ≈ 0.85 s at 20 Hz and about 0.19 s at 35 Hz. Plot f against time-to-merger on log–log axes and check the slope matches f ∝ τ^(−3/8).
4. Repeat step 3 for a double neutron star, M_chirp = 1.22 M_sun, from f = 30 Hz. How much warning time is there, and why does this matter for pointing telescopes?
5. Separation check: using r = (GM/(πf)²)^(1/3) with total mass 65 M_sun, compute the binary separation at f = 35 Hz and 150 Hz in km, and compare with the total Schwarzschild radius, about 192 km. Where does the simple inspiral picture break down?
6. Optional audio: if your spreadsheet or Python can generate tones, synthesise a 2-second chirp sweeping 35 to 150 Hz with amplitude growing as f^(2/3), and listen at low volume on the device speaker. Note how most of the time is spent at low frequency.

## Observe and record

Shadow sizes versus the EHT measurements; chirp times for both systems; the log–log slope; separations at the start and end of the audible chirp.

## Expected results

Shadow diameters of roughly 40 and 53 microarcseconds, close to the measured rings (the bright ring is slightly larger than the shadow). Heavy binaries chirp through the band in under a second; neutron star binaries take about a minute from 30 Hz. Separation falls from about 890 km at 35 Hz to about 340 km at 150 Hz, only a few times r_s, marking the transition to merger where numerical relativity takes over.

## Troubleshooting

Shadow too small by a factor of 2.6: you used r_s instead of b_c. Chirp times off by orders of magnitude: check M_chirp is in kg inside GM_chirp/c³, and that f is the wave frequency, not the orbital frequency. Microarcsecond conversion: multiply radians by 206265 × 10⁶.

## Harder variation

Add spin: for prograde disks the ISCO moves from 6GM/c² toward GM/c² as a∗ goes from 0 to 1. Using the efficiency values 0.057 (a∗ = 0) and 0.42 (a∗ = 1), estimate how the accretion rate needed to power a 10³⁹ W quasar changes with spin, and discuss why high spin helps explain how supermassive black holes grew while shining brightly.
