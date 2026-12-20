# Practical Project — PHYS-052 Series RLC Resonance from Phone Audio

This project is optional, for interest and embodiment only. It is not an assignment, is not evaluated or graded, does not unlock the next sprint, and is not fed back unless you voluntarily discuss it.

## Goal

Drive a series resistor-inductor-capacitor circuit from a phone's headphone output running a tone generator, sweep frequency, and find resonance: minimum impedance, maximum current, peak voltage across the resistor. Measure quality factor Q from bandwidth. This is radio tuning, at about one volt.

## Physics used

AC values are RMS; for a sine wave V RMS = V peak ÷ √2. Reactances are X L = ω L and X C = 1 ÷ (ω C); series impedance magnitude Z = √(R² + (X L − X C)²). Phasors track phase: inductor voltage leads current, capacitor voltage lags. Resonance at X L = X C gives f₀ = 1 ÷ (2 π √(L C)), Z = R minimum, voltage and current in phase. Quality factor Q = (1 ÷ R) √(L ÷ C) = f₀ ÷ Δf, Δf being bandwidth between half-power points.

## Materials

- Phone with tone-generator app and headphone jack or adapter, plus a sacrificial earphone cable for leads (R$ 10–20)
- Inductor: 200–500 turns of enamelled wire on an iron bolt or ferrite, or salvaged (R$ 0–15)
- Film or ceramic capacitors, 1 μF and 10 μF; not polarised electrolytics (R$ 2–8)
- Resistors 10 Ω, 47 Ω, 100 Ω (R$ 2–5); multimeter with AC millivolt range if possible
- Optional earphone across the resistor as a loudness indicator

## Estimated cost and time

R$ 5–30, mostly the sacrificial cable. About 90 minutes including winding and a careful sweep.

## Safety limits

Low-voltage AC only, from phone headphone output at roughly 0.5–1 V RMS maximum — absolutely never wall power, a mains socket, a mains transformer, or any plug-in charger output. Keep volume moderate for hearing and the phone's output stage. Always keep at least 10 Ω in series so the phone never sees a short. No polarised electrolytic capacitors on AC.

## Steps

1. Wind or salvage the inductor; a few hundred turns on iron gives roughly 5–50 mH. Record L if your meter measures it; otherwise f₀ will reveal it.
2. Choose C = 1 μF and predict f₀; for L = 10 mH, f₀ ≈ 1600 Hz, well inside phone audio. Adjust C if L differs greatly.
3. Wire in series: phone lead, R = 47 Ω, inductor, capacitor, phone ground. Put the multimeter across R only, on AC volts; V R = I R makes it your resonance detector.
4. Sine tone, fixed moderate volume. Sweep from 200 Hz upward in steps, recording frequency and V R, volume untouched.
5. The V R peak is f₀; refine with small steps nearby. Compute L from f₀ and C, or compare with predicted f₀.
6. Find frequencies where V R falls to 0.707 of peak, below and above f₀. Their difference is Δf; Q = f₀ ÷ Δf.
7. Repeat with R = 10 Ω and 100 Ω. Then swap C to 10 μF and check f₀ falls by about √10 ≈ 3.16.
8. Optional: listen across R with an earphone and hear loudness peak at resonance.

## What to observe and record

Record R, C, L estimate, the full frequency against V R table per configuration, f₀, half-power frequencies, Δf, and Q. Plot V R against frequency; the curve shape is the result. Note peak V R against source voltage, since at resonance R should take nearly all of it.

## Expected results

With L = 10 mH and C = 1 μF, expect f₀ ≈ 1590 Hz. At resonance Z = R plus winding resistance, current peaks, and V R approaches much of the roughly 0.5 V source. Q = (1 ÷ R total) √(L ÷ C) ≈ (1 ÷ 50) × 100 ≈ 2 at R = 47 Ω, giving Δf ≈ 800 Hz, a broad peak. R = 10 Ω should sharpen it toward Q ≈ 5–8; 100 Ω flattens toward Q ≈ 1. C = 10 μF should move f₀ to about 500 Hz. Absolute f₀ within 20–30 percent of prediction is good for a hand-wound inductor; scaling laws, f₀ with 1 ÷ √C and Q with 1 ÷ R, should hold more precisely.

## Troubleshooting

No peak: polarised capacitor misbehaving, inductor winding resistance huge, tone playing through speaker instead of cable, or meter AC range too coarse — use earphone loudness instead. Peak at sweep edge: L far from estimate; change C tenfold to bring f₀ into 200–5000 Hz. Drifting readings: volume auto-adjusting or loose joints; fix volume, twist or solder firmly. Buzzing near resonance: volume too high, core saturating; turn down and repeat.

## Harder variation

Make it a filter: output across the capacitor for low-pass, across the inductor for high-pass, recording output against frequency for both. Then build parallel RLC and show impedance peaks rather than dips at f₀. Finally, infer phase without an oscilloscope: compare V R with source voltage using phasor geometry to get φ and power factor cos φ at several frequencies, confirming cos φ = 1 only at resonance.
