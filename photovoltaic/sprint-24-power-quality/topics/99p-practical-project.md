# Practical Project — PV-024 Harmonics and Droop in Simulation

Optional, for interest only: not an assignment, not evaluated or graded, does not unlock the next sprint, and is not fed back unless you choose to discuss it.

## Goal

Build a small simulation — spreadsheet or Python — that (a) synthesises distorted current waveforms from harmonic spectra and computes THD, RMS, true power factor, and neutral current, and (b) simulates two droop-controlled grid-forming units sharing a varying load. Compare every simulated result against the hand arithmetic of Topics 2–5.

## Physics used

Fourier synthesis: i(t) = Σ √2 I_h sin(hωt + φ_h). THD_I = √(Σ_{h≥2} I_h²)/I₁; I_rms = I₁√(1 + THD_I²); true PF = cos φ₁/√(1 + THD_I²). Triplen harmonics add in the neutral of a balanced three-phase system. Droop: f = f_0 − m_p(P − P_0) per unit, common frequency, outputs read off each unit's line; swing equation df/dt = f₀ΔP/(2HS_base) for the transient between operating points.

## Materials

A computer with a spreadsheet (any) or Python with NumPy/Matplotlib. No electrical hardware. Notebook for predictions written before each run.

## Estimated cost and time

R$0. About 2–3 hours, less if spreadsheet-fluent.

## Safety limits

Simulation only. LOW-VOLTAGE ONLY applies to the whole sprint's practical work: do not connect anything to mains, inverters, or household wiring for this project, and do not open equipment. There is no measurement step; every waveform is computed. If you later measure real waveforms, that is a different activity requiring rated instruments and qualified supervision, outside this project.

## Procedure

1. Predict, then compute: for I₁ = 10 A, I₃ = 3 A, I₅ = 2 A, I₇ = 1 A (all sine phase), synthesise one 60 Hz cycle at 1000 points. Compute RMS numerically and compare with I₁√(1 + THD²) ≈ 10.68 A. Plot the waveform and mark its crest factor.
2. Vary the 3rd-harmonic phase from 0° to 180° in steps. Record crest factor and RMS at each step. Explain in one sentence why RMS is phase-independent but crest factor is not.
3. Build the three-phase version: three phase currents shifted 120°, same spectrum. Sum them sample by sample to get neutral current; verify its RMS against the triplen arithmetic of Topic 5 (expect about 9.2 A for the spectrum above: 3rd contributes 9 A, no 9th present). Add I₉ = 0.5 A per phase and re-verify.
4. Capacitor resonance scan: for S_sc = 800 kVA, tabulate h_r = √(S_sc/Q_c) for Q_c from 10 to 100 kvar in 5 kvar steps. Mark which bank sizes land within ±0.3 of the 5th or 7th harmonic. This is the check Topic 5 demands for every switching step.
5. Droop sharing: units A (5 kW, m_p = 0.10 Hz/kW) and B (10 kW, m_p = 0.05 Hz/kW), f_0 = 60.2 Hz. Sweep load 0–15 kW; compute common frequency and each output; plot loading percentage versus load and confirm both units track together. Then set B's slope to 0.08 Hz/kW and find the load at which A reaches 100 percent.
6. Transient: starting from the 9 kW operating point of Topic 3, step the load to 13 kW. Integrate the swing equation with aggregate H = 1.5 s on S_base = 15 kVA and droop response from both units, in 10 ms steps for 3 s. Plot frequency versus time; read off initial RoCoF, nadir, and settling frequency, and compare each with hand calculation.

## What to observe

RMS values matching quadrature sums regardless of phase; crest factor moving with phase; neutral current appearing only from triplen orders; resonance orders sweeping through characteristic harmonics as bank size changes; proportional sharing under matched slopes and its breakdown under a settings error; frequency dipping then settling at the droop-predicted value, not at 60.00 Hz.

## Expected results

Step 1 RMS ≈ 10.68 A, THD_I ≈ 37 percent. Step 3 neutral ≈ 9.0 A without 9th harmonic, ≈ √(81 + 2.25) ≈ 9.12 A with I₉ = 0.5 A per phase. Step 5: at 9 kW, f = 59.9 Hz, split 3/6 kW; with B mis-set, A saturates at 10 kW total load (equal split, A at its 5 kW rating). Step 6: initial RoCoF = 60 × (−4)/(2 × 1.5 × 15) = −5.3 Hz/s before droop acts — deliberately severe, showing why low-inertia islands need fast response — settling near f = 60.2 − 13/30 ≈ 59.77 Hz.

## Troubleshooting

RMS off by √2: peak versus RMS amplitudes in the synthesis. Neutral near zero: phase shifts applied to the fundamental only — each harmonic h must be shifted by h × 120°. Droop sweep diverging: sign error in f = f_0 − m_p·P. Transient exploding: time step too large for the swing integration; reduce to 1–5 ms. Spreadsheet slow: 1000 points is enough; do not synthesise a full second at high resolution.

## Harder variation

Add a passive 5th-harmonic filter branch and a source inductance, and compute voltage THD at the bus with and without the filter across a range of source strengths; or implement virtual-inertia response in the transient simulation and find how much emulated H halves the frequency nadir. State, with numbers, what each addition costs in rating or losses.
