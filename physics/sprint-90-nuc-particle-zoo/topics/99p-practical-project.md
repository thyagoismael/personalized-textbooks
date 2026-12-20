# Practical Project — PHYS-090 Simulating Particle Decays and Detector Signatures

Optional, for interest only: not an assignment, not evaluated or graded, does not unlock the next sprint, not fed back unless you discuss it.

## Goal

Build a small Monte Carlo simulation, using only a computer or phone, of three signatures from this sprint: invariant-mass reconstruction of a Higgs-like resonance decaying to two photons, neutrino oscillation versus distance, and the running strong coupling. No laboratory equipment, no chemicals, no radiation sources, and no mains-powered apparatus are involved; a battery-powered computer or phone and a notebook are the whole setup.

## Physics used

Two-photon invariant mass: m^2 c^4 = 2 E_1 E_2 (1 − cos θ). A resonance at 125 GeV/c^2 appears as a peak over smooth background. Neutrino oscillation probability P = sin^2(2θ) sin^2(1.27 Δm^2 L/E), with Δm^2 in eV^2/c^4, L in km, E in GeV. Strong coupling running at one loop: α_s(Q) ≈ 12π/((33 − 2 n_f) ln(Q^2/Λ^2)), Λ ≈ 0.2 GeV. Thresholds: pair production needs √s ≥ 2 m c^2.

## Materials

Computer or phone with Python or a spreadsheet; notebook. No cost beyond equipment already owned.

## Estimated cost and time

No additional cost; 2–3 hours.

## Safety limits

Simulation and data analysis only. Ordinary screen use; take breaks. Nothing in this project requires or permits handling radioactive material, high voltage, or any physical particle source.

## Procedure

1. Resonance simulation: generate 20,000 background photon pairs with energies drawn uniformly between 20 and 90 GeV and opening angles drawn so cos θ is uniform between −1 and 1. Compute invariant mass for each and histogram in 2 GeV bins from 80 to 170 GeV/c^2. Then add 800 signal events: sample a true mass from a Gaussian centred at 125 GeV/c^2 with width 1.7 GeV/c^2 (detector resolution, not the 4.1 MeV natural width), and assign photon energies and angle consistent with that mass by a simple construction of your choice. Re-histogram and locate the peak.
2. Significance estimate: in the window 122–128 GeV/c^2, count signal-plus-background and estimate background from sidebands 110–120 and 130–140 GeV/c^2, scaled by window width. Compute S/√B. How many times more data would five-sigma discovery need if your simulation gives less?
3. Oscillation: tabulate P for L from 0 to 2000 km at E = 0.5, 1, and 2 GeV, using Δm^2 = 2.5 × 10^(−3) eV^2/c^4 and sin^2(2θ) = 1. Mark first maxima and verify they scale with E.
4. Running coupling: compute α_s at Q = 2, 5, 10, 91, and 1000 GeV with n_f = 5 and Λ = 0.2 GeV. Plot or tabulate against the measured 0.118 at 91 GeV and note where the one-loop formula is trustworthy.
5. Threshold table: list minimum √s for muon, tau, charm, bottom, W, Z, Higgs-plus-Z, and top pair production, and mark which a 10 GeV, 100 GeV, and 1 TeV collider could reach.

## Observe and record

Peak position and width versus input values; S/√B and its scaling with event count; oscillation maxima positions; α_s values; threshold table. Note every place a modelling shortcut was taken.

## Expected results

A peak near 125 GeV/c^2 with width set by the 1.7 GeV resolution you imposed, standing over smooth background; significance growing as the square root of data volume. Oscillation first maximum near L ≈ 495 km at 1 GeV, scaling linearly with E. α_s falling from roughly 0.3 at 2 GeV toward 0.09 near 1 TeV, passing near 0.13 at 91 GeV in this crude formula. Thresholds spanning 0.21 GeV for muons to 345 GeV for top pairs.

## Troubleshooting

No peak: check the invariant-mass formula uses (1 − cos θ), energies in GeV, and that signal masses were actually sampled near 125. Peak too wide: the imposed resolution dominates; that is realistic. Oscillation period wrong by orders of magnitude: check E is in GeV and L in km in the 1.27 factor. α_s negative or huge: Q must exceed Λ; the formula fails near and below 1 GeV.

## Harder variation

Add a second resonance, a Z-like peak at 91 GeV/c^2 in a dilepton channel with different resolution, and fit both peaks plus background by least squares. Then simulate a blind search: hide the signal mass from yourself by randomizing it between 100 and 160 GeV/c^2, scan windows, and account for the look-elsewhere effect by estimating how often background alone produces a three-sigma bump somewhere in the range.
