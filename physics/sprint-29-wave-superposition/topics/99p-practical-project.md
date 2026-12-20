# Practical Project — PHYS-029 Beats, Interference, and Building a Square Wave

This project is optional interest and embodiment only. It is not an assignment, is not evaluated or graded, does not unlock the next sprint, and is not fed back into your course unless you voluntarily discuss it.

## Goal

Hear superposition three ways: beats between two close tones, loud and quiet spots from two speakers playing the same tone, and a square wave assembled from sine harmonics in Python.

## Physics used

Waves add point by point. Two tones at f₁ and f₂ produce beats at |f₁ − f₂|. Two sources of the same frequency interfere constructively where path difference is a whole number of wavelengths and destructively where it is a half-integer number. Fourier synthesis says a periodic wave is a sum of harmonics; a square wave needs only odd harmonics with amplitudes falling as 1/n.

## Materials

- Phone with a free tone-generator app, plus a second phone, tablet, or computer if available
- Wired earbuds or a cheap wired speaker splitter if you have one (R$10–25), otherwise two devices
- Computer with Python, or the phone alone for the listening parts
- Tape measure, masking tape for floor marks, notebook
- Optional: free spectrum-analyser app to see harmonics

## Estimated cost and time

R$0 with devices you own; up to R$25 for a splitter. About 60 minutes: 20 for beats and interference, 40 for synthesis and listening comparisons.

## Safety limits

Battery-powered devices only; no live mains, and do not open any speaker or charger. Protect your hearing: keep volume moderate, never put a tone generator at full volume into earbuds in your ears, and stop if a tone feels piercing. High frequencies at high volume damage hearing without sounding loud. Keep cables off walkways so nobody trips.

## Steps

1. Beats: play 440 Hz on one device and 444 Hz on another, side by side at moderate volume. Count loudness pulses for 10 seconds. Repeat with 440 and 442 Hz, then 440 and 448 Hz.
2. Interference: play the same 1000 Hz tone from two speakers about 1 m apart, facing the same way. Walk slowly along a line 2 m in front of them, marking loud and quiet spots with tape. Measure the spacing between neighbouring quiet spots.
3. Repeat the walk at 500 Hz and compare spacing. Note that λ = v/f with v ≈ 343 m/s in warm air, faster in equatorial heat, roughly 350 m/s at 35 °C.
4. Synthesis in Python: generate one second of a 220 Hz sine, then add odd harmonics 3, 5, 7, 9 with amplitudes 1/3, 1/5, 1/7, 1/9. Save each stage as a WAV file using only the standard library, and listen in sequence.
5. Build a sawtooth instead, using all harmonics with amplitudes 1/n, and compare its brightness with the square wave.
6. If you have a spectrum app, play a real instrument note, a whistle, and your synthesised waves, and sketch which harmonics appear.

## What to observe and record

Record beat counts versus frequency difference, quiet-spot spacing at both frequencies, and your computed wavelengths. For synthesis, note how the sound changes as each harmonic is added: when it stops sounding like a pure tone, when it becomes hollow or reedy, and how many harmonics you need before adding more changes little.

## Expected results

Beats should match the difference exactly: 4 beats per second for 440 versus 444 Hz, 2 per second for 442 Hz, 8 per second for 448 Hz, blurring into roughness above about 15 per second. At 1000 Hz, λ ≈ 0.35 m, so quiet spots along your walking line should repeat roughly every 0.2–0.4 m depending on geometry; at 500 Hz the spacing should roughly double. The square wave should sound hollow compared with the sawtooth, because missing even harmonics are exactly what your ear detects. Five odd harmonics already give a recognisable square character; the waveform plot, if you draw it, shows the corners sharpening as terms are added.

## Troubleshooting

If beats are inaudible, the devices may be at very different volumes; match them, since beats need comparable amplitudes. If interference spots are vague, room reflections are filling the nulls; move outdoors, raise the frequency, or walk closer to the speakers. If two phones drift in frequency, that is real incoherence; use one device with a splitter for cleaner nulls. If Python audio clicks at the start, fade the first and last few milliseconds.

## Harder variation

Synthesise a wave packet: many frequencies near 440 Hz with Gaussian weights, and watch it spread in a plot while hearing a short chirp-like blip. Or model two-source interference numerically on a grid, predict the null pattern, and compare with your tape marks. A practical extension: use beats to tune a string or a second tone generator to within 1 Hz, the way piano tuners do.
