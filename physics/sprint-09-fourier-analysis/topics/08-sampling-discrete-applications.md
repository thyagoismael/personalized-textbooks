# 8. Sampling, Discrete Signals and Applications (Introduction)

Every digital recording, oscilloscope capture, and sensor log replaces a continuous signal by numbers taken at regular instants. A CD samples audio 44,100 times per second and reproduces frequencies up to about 20 kHz. Why that rate? Why not 30,000? The answer is the sampling theorem, and its failure mode — **aliasing** — is the wagon-wheel effect in films, where wheels appear to rotate backwards. This closing topic connects the continuous theory to the discrete world where you will actually compute.

## Sampling as multiplication by an impulse train

Sampling every Tₛ seconds (sampling rate fₛ = 1/Tₛ) keeps f(nTₛ) for integers n. Model it as multiplying f(t) by an impulse train Σₙδ(t − nTₛ). By Topic 5's dual theorem, multiplication in time is convolution in frequency: the sampled spectrum is the original spectrum convolved with the transform of the impulse train, which is itself an impulse train in frequency, spacing ωₛ = 2π/Tₛ. Result: **the spectrum repeats**, copies of F(ω) centered at every multiple of ωₛ. Everything follows from this picture.

If F(ω) is zero beyond |ω| > ωₛ/2 — the signal is **band-limited** to below half the sampling rate — the copies do not overlap. The original copy can be isolated by an ideal low-pass filter, reconstructing f(t) exactly from its samples. This is the **Nyquist–Shannon sampling theorem**: sample faster than twice the highest frequency present, fₛ > 2f_max, and no information is lost. fₛ/2 is the **Nyquist frequency**. CD audio: f_max ≈ 20 kHz, fₛ = 44.1 kHz, leaving margin for real anti-alias filters, which cannot be brick walls (Topic 6).

## Aliasing: when copies overlap

If content exists above fₛ/2, copies overlap and high frequencies masquerade as low ones: a component at frequency f appears at |f − kfₛ| for the integer k bringing it into [0, fₛ/2]. Example: sample at fₛ = 1000 Hz; a 900 Hz tone appears as |900 − 1000| = 100 Hz. A 1100 Hz tone also appears as 100 Hz. After sampling they are indistinguishable — no later processing can separate them, because the samples are literally identical. Hence the **anti-alias filter**: an analog low-pass before the sampler that removes content above fₛ/2. It must be analog and before; digital filtering afterwards is too late. The wagon wheel: film at 24 frames/s samples rotation; a wheel turning 23 times/s aliases to −1 turn/s, appearing to rotate backwards slowly.

## Worked example 1: designing a sampler

A vibration sensor on a motor: content of interest to 500 Hz, but electrical noise extends to 100 kHz. Choose fₛ = 2000 Hz (Nyquist 1000 Hz, margin factor 2 over signal band for filter transition). Anti-alias low-pass: pass to 500 Hz, strongly attenuate by 1000 Hz. Without it, 1900 Hz noise aliases to |1900 − 2000| = 100 Hz, inside the band, impersonating a mechanical fault. Check the design logic: the filter specification comes from fₛ and f_max, not from the noise level. Oversampling (higher fₛ) relaxes the analog filter at the cost of data rate; that trade is standard practice.

## The discrete Fourier transform (DFT)

Given N samples x[0], …, x[N−1], the DFT computes N frequency bins:

X[k] = Σₙ₌₀^{N−1} x[n] e^{−i2πkn/N}, k = 0, …, N−1

Bin k corresponds to frequency k·fₛ/N Hz (for k up to N/2; above that, negative frequencies). Frequency resolution is Δf = fₛ/N = 1/(total record duration) — Topic 7 again: longer records, finer resolution. The inverse DFT carries 1/N. The **FFT** (fast Fourier transform) is an algorithm computing the DFT in about N log₂N operations instead of N²; for N = 1,000,000, that is roughly 20 million versus 10¹², the difference between instant and impossible. Almost every spectrum you will ever see was computed by an FFT.

Two practical warnings. **Leakage:** if the record does not contain a whole number of cycles of a tone, its energy spreads across bins (the DFT implicitly assumes the record repeats; a mismatch at the seam is a jump, with 1/n spectral decay). Window functions (Hann and relatives) taper the record edges, trading wider peaks for far less leakage. **Resolution versus zero-padding:** padding with zeros interpolates the spectrum smoothly but adds no information; true resolution is set by record duration alone.

## Worked example 2: reading a DFT

Sample rate 8000 Hz, N = 1024 samples. Record duration 1024/8000 = 0.128 s. Bin spacing Δf = 7.8125 Hz. A peak at bin k = 64 means 500 Hz. Nyquist is 4000 Hz at bin 512. To resolve tones 2 Hz apart need duration about 0.5 s, N = 4000 samples at this rate (use 4096). Check with Topic 7: Δf·duration ≈ 1. Consistent.

## Applications survey

**Audio and communications:** compression (MP3/AAC discard masked spectral content), OFDM in Wi-Fi and 4G/5G (many narrow subcarriers, each an FFT bin), software radio. **Imaging:** MRI reconstructs images by inverse Fourier transform of measured spatial frequencies (k-space); JPEG uses the related discrete cosine transform on 8×8 blocks. **Engineering diagnostics:** vibration spectra for bearing faults, power-quality harmonic analysis (Topic 1 coefficients, measured), structural modal testing. **Science:** X-ray crystallography (diffraction pattern is a Fourier transform of electron density), spectroscopy, gravitational-wave data analysis. In each case the pattern is the same: transform, manipulate where the structure is simple, transform back.

## Worked example 3: aliasing in a measurement

An oscilloscope samples at 1 MSa/s. A switching power supply in the circuit oscillates at 1.05 MHz. Displayed alias: |1.05 − 1.00| MHz = 50 kHz, a phantom slow waveform that changes when you change the timebase (sampling rate). Diagnostic rule: if a suspicious low-frequency signal moves when only the sample rate changes, suspect aliasing and raise fₛ or add filtering. Real signals stay put.

> **Misconception:** "Sampling loses information, so digital audio is inherently inferior; more samples per second always means better quality." For a band-limited signal sampled above Nyquist, reconstruction is exact — the samples determine the continuous waveform completely, including between samples. Quality limits in practice come from anti-alias/reconstruction filters, quantization (finite bits, a separate issue), and jitter. Raising fₛ far beyond twice the bandwidth adds no signal information, though it can ease filter design. The theorem is precise about what matters: bandwidth, not sample count for its own sake.

## Exercises

1. Signal band-limited to 3400 Hz (telephone voice). Minimum sampling rate by the theorem? The standard rate is 8000 Hz; why the margin?
2. fₛ = 400 Hz. Where do tones at 150, 250, 450, 700 Hz appear after sampling?
3. A wheel rotates 30 times/s, filmed at 24 fps. Apparent rotation rate and direction?
4. DFT with fₛ = 48 kHz, N = 2048. Bin spacing? Duration? Bin index of a 3 kHz tone?
5. You need 0.5 Hz resolution at fₛ = 10 kHz. Minimum N and duration?
6. Explain why the anti-alias filter must precede sampling, using the 900/1100 Hz example at fₛ = 1000 Hz.
7. A record of a 60 Hz hum, duration 0.1 s, sampled fast. Whole cycles? Expect leakage or a clean bin? What duration gives a clean bin?
8. FFT cost estimate: N = 4096. Compare N² and N log₂N operation counts.

## Solutions

1. fₛ > 6800 Hz. Margin allows a realizable anti-alias filter with transition band 3400–4000 Hz instead of a brick wall at 3400.
2. Nyquist 200 Hz. 150 → 150. 250 → |250 − 400| = 150. 450 → |450 − 400| = 50. 700 → |700 − 800| = 100 Hz.
3. Alias: 30 − 24 = 6 turns/s forward (k = 1 brings it into range; sign: 30 mod 24 = 6, below Nyquist 12, so forward 6/s). Contrast 23/s → −1/s backward.
4. Δf = 48000/2048 ≈ 23.4 Hz. Duration ≈ 42.7 ms. 3000/23.4 ≈ bin 128.
5. Duration ≥ 1/0.5 = 2 s. N ≥ 20000 samples.
6. After sampling, 900 and 1100 Hz produce identical sample sequences (both alias to 100 Hz). No operation on identical data can recover which was present. Only removing 1100 Hz before sampling (and any content above 500 Hz) prevents the impersonation.
7. 0.1 s contains 6 cycles exactly: clean, if the hum is exactly 60 Hz and steady. In general duration = whole multiples of 1/60 s. If hum is 59.9 Hz, leakage returns; windowing is the robust choice.
8. N² ≈ 16.8 million. N log₂N = 4096×12 ≈ 49 thousand. About 340 times fewer operations.

## Essay prompts

1. "The samples determine the waveform between samples." Explain how this can be true, what assumption it rests on, and why it does not contradict intuition about missing data.
2. Aliasing is usually an enemy, but undersampling is deliberately used in some receivers to shift a high-frequency signal down. Explain how that can work and what filter must precede it.
3. Pick one application from the survey and explain, concretely, what is transformed, what manipulation is easy in the frequency domain, and what would be hard without it.

## Summary

Sampling repeats the spectrum at multiples of fₛ; if fₛ > 2f_max the copies separate and reconstruction is exact. Otherwise aliasing folds high frequencies into the band irreversibly, so analog anti-alias filtering comes first. The DFT gives bins spaced fₛ/N; resolution is 1/duration; the FFT makes it fast. Leakage and windowing are the daily practicalities.

**What you can now do:** choose sampling rates and anti-alias specifications, predict alias frequencies, set DFT size for a required resolution, and recognize aliasing artifacts.

**Forward link:** PDEs (math-pdes) use Fourier methods to solve heat and wave equations; signal processing and quantum mechanics both build directly on this sprint.
