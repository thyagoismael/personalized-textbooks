# Practical Project — PHYS-008 Phasors You Can Hear: A Battery RC Filter

This project is optional, for interest and embodiment only: a way to make complex numbers audible as amplitude loss and phase shift. It is not an assignment, is not evaluated or graded, does not unlock the next sprint, and is not fed back into your course unless you voluntarily choose to discuss it.

## Goal

Build a resistor–capacitor low-pass filter driven by your phone's headphone output — a low-voltage audio signal well under a volt — and measure how it attenuates tones of increasing frequency. Predict the response with complex impedance Z = R + 1÷(iωC) and compare measured amplitude and phase across cutoff. The artifact is a measured frequency-response curve with theory overlaid.

## Physics used

Complex arithmetic in rectangular and polar form; Euler's formula e^(iθ) = cos θ + i sin θ bridging them. Phasors: a sinusoid as a complex amplitude, magnitude giving size, angle giving phase. Capacitor impedance 1÷(iωC) and complex voltage division giving the transfer function H(iω) = 1 ÷ (1 + iωRC). Magnitude and argument of H as attenuation and phase lag. Complex exponentials as eigenfunctions: sine in, scaled shifted sine out.

## Materials

- Resistor about 1 kΩ and capacitor about 1 µF, non-polarised ceramic or film preferred: together R$ 1–4 at an electronics shop; the shop may have equivalents.
- 3.5 mm plug or sacrificial old earphone cable for the phone signal, R$ 0–10.
- Alligator-clip leads or small breadboard, R$ 0–20 if not owned; twisted wire joints work.
- Phone with a free tone-generator app; a second phone, computer, or microphone with a free spectrum app to measure output. A multimeter with AC millivolt range also works for amplitude.
- Notebook; Python for plotting.

## Estimated cost and time

Cost: R$ 5–35 depending on what you own; components themselves are a few reais. Time: 30 minutes assembling, 45 minutes sweeping frequencies, 45 minutes computing predictions and plotting.

## Safety limits

Strictly low-voltage and battery-powered: the only source is the phone's headphone output, under about 1 volt. Never connect this circuit to mains electricity, a wall charger, or household wiring, and do not open the phone or modify its charger. Keep listening volume moderate to protect hearing. Nothing here can get hot at these power levels; if anything feels warm, disconnect and look for a short. Soldering is optional; if you solder, mind burns and fumes.

## Steps

1. Compute cutoff first: f_c = 1 ÷ (2πRC). With R = 1 kΩ and C = 1 µF, f_c ≈ 159 Hz. Predict amplitude ratio |H| = 1 ÷ √(1 + (f÷f_c)²) and phase lag φ = −arctan(f÷f_c) from about 30 Hz to 3 kHz.
2. Wire it: phone output through the resistor to a node where the capacitor connects down to the common ground wire; output is taken across the capacitor. Short leads, firm joints.
3. Play a steady sine at moderate, fixed volume. Measure input and output amplitudes at 30, 60, 100, 159, 250, 400, 700, 1000, 2000, and 3000 Hz.
4. If your setup allows, estimate phase shift by comparing input and output waveforms; otherwise keep phase as a stated prediction.
5. Tabulate measured ratio beside predicted |H| and plot both against frequency on a logarithmic axis.
6. Draw phasor diagrams below, at, and above cutoff: input phasor, resistor voltage, and capacitor voltage forming their right triangle.

## What to observe and record

Component values as printed, phone volume setting, every input and output amplitude. Low tones passing almost untouched while high tones shrink, roughly halving in voltage per frequency doubling well above cutoff. Listening through it, the muffled quality is attenuation made audible. Note where measurement disagrees with theory.

## Expected results

At f = f_c ≈ 159 Hz, output about 0.707 of input, phase lag 45°. At 30 Hz ratio near 0.98; at 1000 Hz about 0.16; at 3000 Hz about 0.05. Agreement within 10–20 percent is success given component tolerances and phone audio quirks. On the log-frequency plot the curve bends smoothly at cutoff, then falls in a straight line — the classic Bode shape. If your capacitor is really 0.47 µF or 2.2 µF, the curve shifts sideways; fitting the bend recovers the true capacitance, reverse engineering.

## Troubleshooting

No output: check the ground — capacitor's lower lead and measurement ground must return to the cable's common conductor; a swapped plug contact is the usual culprit. Output equal to input at all frequencies: capacitor disconnected or far smaller than labelled. Jumping readings: secure the clips, shorten wires, move away from other electronics picking up hum. Multimeter nonsense above a few hundred hertz: many cheap meters specify AC accuracy only near 50–60 Hz; use a spectrum app instead.

## Harder variation

Swap resistor and capacitor for the high-pass version, predict H(iω) = iωRC ÷ (1 + iωRC), and verify it blocks bass, passes treble, and leads in phase. Cascade two stages and see why multiplying individual curves is only approximate under loading. Finally simulate a square-wave input in Python: each harmonic is a phasor the filter edits one by one.
