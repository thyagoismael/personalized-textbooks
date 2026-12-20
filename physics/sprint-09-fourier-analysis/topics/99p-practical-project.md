# Practical Project — PHYS-009 Taking Sound Apart with Fourier Analysis

This project is optional, for interest and embodiment only: a way to hear what a Fourier series means and see your own voice as a spectrum. It is not an assignment, is not evaluated or graded, does not unlock the next sprint, and is not fed back into your course unless you voluntarily choose to discuss it.

## Goal

Record sounds with your phone — a whistled or hummed note, a sustained vowel, a tapped glass, a fan's hum — and decompose them into frequencies with Python's FFT. Identify harmonics, rebuild a square wave and watch Gibbs overshoot, and filter a recording in the frequency domain. The artifact is labelled spectrum plots plus filtered audio.

## Physics used

Fourier series: a periodic signal as harmonics with coefficients giving amplitude and phase. The Fourier transform for non-periodic sounds, turning a recording into a spectrum. Convergence and Gibbs phenomenon: partial sums overshoot about 9 percent near a jump however many terms you add. Convolution and filtering: cutting high frequencies smooths the signal. Bandwidth and uncertainty: a short click spreads across frequencies, a long pure tone concentrates in one. Sampling: 44.1 kHz gives a Nyquist limit near 22 kHz, above hearing.

## Materials

- Phone with voice-recorder app, WAV if possible; MP3 also works. Free.
- Computer or phone running Python with NumPy and Matplotlib, free; a free spectrum app such as phyphox gives instant spectra without code.
- Sound sources: voice, whistling, glass tapped with a spoon, jingling keys, a fan. Free.
- Headphones or earphones you already own, at moderate volume.
- Notebook for predicted spectra.

## Estimated cost and time

Cost: R$ 0. Time: 30 minutes recording, 1 hour computing and plotting spectra, 45 minutes on square-wave synthesis and filtering.

## Safety limits

Battery-powered phone and computer only; no wiring, no mains connection, no circuit to build. Protect your hearing: moderate playback volume, especially with synthesised tones that may contain unexpected loud components, and never test high-frequency tones at full volume in earphones. Record only yourself or sounds you may capture. 

## Steps

1. Record short clips, 3–10 seconds: steady hummed or whistled note, sustained vowel, tapped glass, hand clap or keys, and ten seconds of room tone with a fan if available. Label each clip.
2. Load a clip in Python, plot the waveform, compute the FFT, and plot magnitude against frequency up to a few kilohertz. The tallest peak is the fundamental.
3. List harmonic peaks and relative heights. Compare the whistle (nearly pure, one dominant peak) with the vowel or glass (a comb of harmonics with a characteristic envelope).
4. Synthesise a square wave from odd harmonics with amplitudes 1, 1/3, 1/5, and so on. Plot partial sums with 1, 3, 10, and 50 terms and measure overshoot near the jump.
5. In the fan or room recording, find narrow hum peaks, zero those frequency bins, transform back, and listen to the cleaned audio.
6. Low-pass a voice recording by zeroing frequencies above 500 Hz and listen to the muffle; then high-pass above 1000 Hz for the thin, telephone-like opposite.

## What to observe and record

Each sound's fundamental, first several harmonics and relative amplitudes, and how spectra change across successive one-second windows. Harmonic peaks sitting at exact integer multiples of the fundamental. The clap's broad, spread-out spectrum: uncertainty in audio form. Gibbs overshoot size as a fraction of the jump at each term count. 

## Expected results

A hum near 150 Hz should show peaks at 150, 300, 450, 600 Hz and beyond, amplitudes falling with frequency; a whistle near 1000 Hz, one dominant peak with harmonics at least ten times smaller. A tapped glass often rings at 500–2000 Hz with a few inharmonic partials, since a glass is not a perfect string. Square-wave partial sums overshoot about 8.9 percent of the jump with 10 terms or 50 — the overshoot narrows but does not shrink. Brazilian mains hum appears at 60 Hz with multiples 120 and 180 Hz; removing them should audibly clean the recording. Voice low-passed at 500 Hz stays intelligible but muffled: vowel identity lives low, consonant clarity higher.

## Troubleshooting

Featureless spectrum with no peaks: you plotted silence and noise too; select a steady one-second segment and apply a window before the FFT. Peaks at wrong frequencies: check the sample rate told to Python against the file's actual rate — a mismatch scales every frequency. Inverse transform returning noise or silence: modify the complex spectrum symmetrically, or use the real-FFT functions consistently. Extra harmonics everywhere: you recorded too loud and clipped; move the phone back and re-record, since clipping manufactures harmonics.

## Harder variation

Build a spectrogram — FFTs of successive short windows as an image — and watch speech form patterns: vowels as horizontal bands, consonants as vertical bursts. Shorten the window and see frequency resolution blur while time resolution sharpens: bandwidth–uncertainty with your voice as instrument. Add echo by convolution, verifying the theorem in both domains. Finally, classify local soundscape recordings by spectrum.
