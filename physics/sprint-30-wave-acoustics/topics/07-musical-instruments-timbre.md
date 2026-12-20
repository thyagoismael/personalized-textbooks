# Topic 7 — Musical Instruments, Timbre

Play A4, 440 Hz, on a piano, a violin, and a flute at the same loudness. The pitch is identical, the loudness matched, yet no listener confuses them. The difference is **timbre**: the harmonic recipe, how it evolves in time, and the noise components mixed in. Timbre is where Topics 4 and 5 meet perception, and it is also practical engineering: a spectrum analyser reading of a machine, a voice, or an instrument is a timbre measurement with the poetry removed.

## The spectrum of a musical tone

A sustained musical tone is (nearly) periodic, so by Fourier's theorem — the Fourier-analysis sprint — it decomposes into harmonics n f₁ with amplitudes A_n and phases. Plot A_n versus n: the **spectrum**. A flute spectrum is dominated by the fundamental, with weak harmonics: near-sinusoidal, pure, breathy. A clarinet shows strong odd harmonics, weak even (Topic 4's closed pipe). A violin or trumpet shows many harmonics decaying slowly with n: bright, rich. A square-wave-like reed or distorted guitar shows odd harmonics falling as 1/n.

Two facts keep this honest. First, phase matters less than amplitude for steady tones: listeners are largely insensitive to harmonic phases, which is why synthesis can ignore them. Second, the spectrum is not static. The **envelope** — attack, decay, sustain, release (ADSR) — is half of timbre: a piano tone attacks in milliseconds and decays over seconds with harmonics dying faster than the fundamental (Topic 5); a violin sustains as long as the bow moves; an organ sustains flat and stops abruptly. Reverse a piano recording and it sounds like nothing on Earth, though the long-term spectrum is unchanged. Timbre = spectrum × time evolution, plus noise (bow scrape, breath, hammer thump) that identifies the mechanism.

> **Misconception:** "Timbre is a mysterious quality beyond physics, the soul of the instrument." Timbre is measurable: harmonic amplitudes, envelope times, noise level, vibrato rate and depth. Synthesizers reproduce recognisable instruments from exactly these parameters, and a spectrum plot lets you predict, before listening, whether a tone will be hollow (odd harmonics), bright (strong high harmonics), or pure (fundamental only). What remains subjective is preference, not identity.

## How instruments excite resonances

Classify by excitation, because excitation decides spectrum and envelope. **Plucked strings** (guitar, harp): initial displacement shape sets harmonic amplitudes, pluck position filters modes (Topic 5), then free decay — no energy input after the pluck. **Struck strings** (piano): hammer contact time filters harmonics (a soft hammer, longer contact, suppresses high harmonics — hence felt hardness is a tone control), then decay. **Bowed strings** (violin): stick–slip friction feeds energy continuously, sustaining a sawtooth-like string motion rich in all harmonics; the body resonances (formants) stamp fixed emphasis regions regardless of pitch, a large part of "violin-ness". **Air-jet** (flute, recorder): jet instability locks to pipe resonance (Topic 4), spectrum near-sinusoidal, breath noise added. **Reeds** (clarinet single, oboe double, brass lips): a valve chops airflow periodically, generating rich harmonics that the pipe then filters — clarinet pipe keeps odd, oboe and trumpet keep all. **Voice**: vocal cords chop air (rich harmonic source, f₁ 100–250 Hz), vocal tract resonances (formants near 500, 1500, 2500 Hz for a neutral vowel) filter it; changing tongue and lips moves formants, changing vowel at constant pitch. Helium voice (Topic 1) is formants shifted by faster sound, cords unchanged.

Formants deserve emphasis because they explain instrument identity across pitch: a violin's body, a singer's tract, a guitar's soundhole resonance emphasise fixed frequency bands. Play higher and the harmonics slide under a fixed formant envelope, so tone colour changes with register in a characteristic way. Equalisation in audio engineering is artificial formant adjustment.

**Worked check 1 — reading a spectrum.** A tone f₁ = 220 Hz has harmonic amplitudes (relative) 1.0, 0.6, 0.4, 0.25, 0.15 at n = 1..5. Frequencies: 220, 440, 660, 880, 1100 Hz. Total intensity ∝ sum of squares: 1 + 0.36 + 0.16 + 0.0625 + 0.0225 = 1.605. Fundamental carries 1/1.605 = 62% of power. Removing harmonics above n = 2 (a low-pass filter, or a telephone) keeps (1.36/1.605) = 85% of power but audibly dulls the tone — power fraction understates perceptual importance of high harmonics.

**Worked check 2 — missing fundamental.** Play harmonics 440, 660, 880 Hz with no 220 Hz component (a small phone speaker cannot reproduce 220 Hz well anyway). Listeners still hear pitch 220 Hz: the auditory system infers f₁ from harmonic spacing. This **missing-fundamental** effect is exploited by bass-enhancement processing and explains why a tiny radio still conveys bass lines. Pitch is a perception computed from the pattern, not a single frequency present in the air.

**Worked check 3 — vibrato.** A singer's vibrato modulates f₁ by ±1% at about 5.5 Hz. At 440 Hz that is ±4.4 Hz, about ±17 cents. It widens the effective spectrum, adds chorus-like richness, and masks small pitch errors — one reason straight-tone singing sounds exposed. String players produce the same by rocking the fingertip, modulating L (Topic 5).

Consonance has a physical root here: notes whose harmonics coincide (octave 2:1, fifth 3:2) sound smooth because shared harmonics do not beat; ratios with near-miss harmonics (minor second) produce audible beating and roughness. Music theory's interval hierarchy is, in part, harmonic-overlap arithmetic — though culture decides what to do with it.

## Synthesis and analysis: timbre as data

Once timbre is spectrum plus envelope plus noise, it can be synthesised, stored, and recognised by machine. Additive synthesis builds tones harmonic by harmonic; subtractive synthesis starts from a harmonic-rich waveform and filters it, mimicking formants; FM synthesis generates sidebands that imitate bells and brass; physical modelling simulates string, pipe, or reed directly and inherits correct envelope behaviour. Sampling records real instruments because attack noise and body resonances remain expensive to fake. Analysis runs the other way: a spectrogram — spectrum versus time — shows vibrato as wavy harmonic lines, a piano note as harmonics decaying at different rates, speech as formant tracks that identify vowels. Automatic instrument recognition, music transcription, and fault diagnosis in machines (Appendix A.7) all read these patterns. The practical lesson for a builder: if you record a sound and plot its spectrum and envelope, you have measured most of what a listener means by its character, and you can compare, copy, or fix it quantitatively instead of arguing about adjectives.

## Exercises — calculation

1. A tone f₁ = 196 Hz (G3). Frequencies of harmonics 2–6? Which harmonic first exceeds 2 kHz?
2. Harmonic amplitudes 1.0, 0.5, 0.33, 0.25 (1/n, sawtooth-like). Power fraction in the fundamental? In harmonics above n = 2?
3. A clarinet-like spectrum: odd harmonics 1, 3, 5 with amplitudes 1.0, 0.4, 0.2; evens zero. Fundamental power fraction? Compare with Exercise 2.
4. A phone speaker reproduces only above 500 Hz. A bass note f₁ = 110 Hz is played: which harmonics survive? What pitch is heard and why?
5. Two notes, 440 Hz and 660 Hz, sound together. List harmonics of each up to 2640 Hz and mark coincidences. Interval name and ratio?
6. Vibrato ±0.8% at f₁ = 523 Hz. Frequency swing in Hz and in cents (cents = 1200 log₂ of ratio)?
7. A piano string's harmonics decay with time constants τ_n = τ₁/n, τ₁ = 4 s. After 2 s, amplitude factors for n = 1, 2, 4? Describe the timbre change.
8. A singer sustains 220 Hz; formants at 730 and 1090 Hz (vowel "ah", roughly). Which harmonics fall nearest each formant and get emphasised?

## Solutions

1. 392, 588, 784, 980, 1176 Hz. n = 11 gives 2156 Hz, first above 2 kHz (n = 10 is 1960).
2. Squares: 1, 0.25, 0.111, 0.0625; sum 1.424. Fundamental fraction 70%. Above n = 2: (0.111 + 0.0625)/1.424 = 12% of power, yet perceptually important brightness.
3. Squares: 1, 0.16, 0.04; sum 1.20. Fundamental 83%. More fundamental-dominated than the sawtooth, consistent with a hollower, purer tone.
4. Harmonics above 500 Hz: n ≥ 5 (550, 660, 770... Hz). Spacing remains 110 Hz, so the missing-fundamental mechanism yields pitch 110 Hz despite no energy at 110 Hz.
5. 440: 440, 880, 1320, 1760, 2200, 2640. 660: 660, 1320, 1980, 2640. Coincidences at 1320 and 2640 Hz. Ratio 3:2, perfect fifth.
6. Swing ±0.008 × 523 = ±4.2 Hz. Cents: 1200 log₂(1.008) ≈ 14 cents each way.
7. Amplitude factor e^(−t/τ_n): n = 1: e^(−0.5) = 0.61; n = 2: e^(−1) = 0.37; n = 4: e^(−2) = 0.14. High harmonics fade fastest; tone mellows as it decays.
8. Harmonics at 220, 440, 660, 880, 1100... Nearest to 730 is 660 (n = 3); nearest to 1090 is 1100 (n = 5). Those harmonics are boosted, stamping the vowel.

## Exercises — essay

1. Explain to a shopkeeper why a clarinet and an oboe playing the same note sound different, and why a phone can play a bass line it cannot physically reproduce.
2. "A better instrument has a richer, more complex sound." Test this against the flute's near-sine spectrum and the role of envelope and noise. What would you measure to compare two violins?
3. Reverse-played piano sounds alien though its spectrum is unchanged. What does this prove about timbre, and what must a synthesizer model besides harmonic amplitudes?

## Summary

Timbre = harmonic spectrum + envelope + noise, set by excitation mechanism and filtered by fixed formant resonances. Odd-only spectra sound hollow, strong high harmonics bright, fundamental-only pure. Pitch can be inferred from harmonic spacing with the fundamental absent.

**What you can now do:** read a spectrum quantitatively, predict tone colour from harmonic content, explain formants and the missing fundamental, and classify instruments by excitation.

**Forward:** Topic 8 closes the loop at the receiver: the ear as a spectrum analyser, its limits, and how noise is measured and controlled where it matters — at the worker's ear.
