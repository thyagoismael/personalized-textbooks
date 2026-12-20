# 3. Beats revisited as interference

A piano tuner strikes a tuning fork at 440 Hz next to a string sounding at 442 Hz. The combined sound pulses: loud, quiet, loud, quiet, twice per second. As the tuner adjusts the string, the pulsing slows. When it stops, the string is in tune. You met beats briefly with damped and driven oscillations. Now treat them properly: beats are interference in time instead of space. In Topic 2 the phase difference changed as you walked. Here it changes as you wait, because the two frequencies differ and the phasors drift relative to each other.

## 3.1 Two close frequencies, one drifting phase

Add two sinusoids of equal amplitude A and frequencies f₁ and f₂, close to each other. The sum-to-product identity from trigonometry gives

$$ A sin(2πf₁t) + A sin(2πf₂t) = 2A cos(π(f₁ − f₂)t) · sin(2π f_avg t) $$

where f_avg = (f₁ + f₂)/2. Read the right side as a fast oscillation at the **average frequency** (the pitch you hear) multiplied by a slow **envelope** cos(πΔf t), where Δf = f₁ − f₂. The envelope passes through zero and changes sign; loudness depends on its magnitude, so loudness peaks twice per envelope cycle. The **beat frequency**, the rate of loudness pulses, is

$$ f_beat = |f₁ − f₂| $$

For 440 and 442 Hz: pitch heard ≈ 441 Hz, loudness pulses 2 times per second. Check the phasor picture: relative phase drifts at rate 2πΔf rad/s, so the phasors align, oppose, and align again once per 1/Δf seconds. Alignment is loud, opposition is quiet, and one full drift cycle contains one loud peak and one quiet trough. Hence pulses at Δf, not Δf/2. The cosine envelope has frequency Δf/2 but its absolute value, which sets loudness, repeats at Δf. This factor of two is the classic beats error; the phasor argument settles it.

Worked example. A guitar string sounds at 196 Hz against a reference at 200 Hz. Beats at 4 Hz, period 0.25 s between loud peaks. The player tightens the string, raising its frequency; beats slow to 1 Hz, then vanish at 200 Hz. If beats speed up again after vanishing, she has overshot. Beats alone do not tell her which side she is on, only the size of the error. That is why tuners approach from one side deliberately.

## 3.2 Unequal amplitudes and incomplete quiet

If amplitudes differ, A₁ ≠ A₂, the envelope oscillates between A₁ + A₂ (phasors aligned) and |A₁ − A₂| (phasors opposed). The quiet moments are not silent. Intensity ratio between loudest and quietest is ((A₁ + A₂)/(A₁ − A₂))². With A₂ = 0.5A₁, amplitude ratio is 1.5/0.5 = 3, intensity ratio 9. Deep, obvious beats need comparable amplitudes, which is why a tuner matches loudness before listening for the null, and why a faint second tone produces only a shallow wobble on a loud one.

> **Misconception:** "Beats are a third sound at the beat frequency, produced by the two tones." There is no acoustic energy at 2 Hz in the 440 + 442 example. A spectrum analyser shows two lines, at 440 and 442 Hz, and nothing at 2 Hz. The 2 Hz is the rate at which the interference condition cycles, perceived as loudness pulsing. Your ear is an envelope detector; the spectrum is not.

That distinction matters in electronics. If the two signals pass through a nonlinear element (a diode, a saturated amplifier), a real signal at the difference frequency does appear. That is **mixing**, deliberately used in radios, and it is not linear superposition. Keep the two apart: linear addition gives beats in the envelope only; nonlinear mixing creates new frequency components.

## 3.3 Beats as a measuring instrument

Beats convert a hard measurement (absolute frequency to 0.1 Hz at 440 Hz) into an easy one (count pulses per second, or time ten pulses with a stopwatch). Sensitivity is extreme: timing 20 beats in 40 s gives Δf = 0.50 Hz, and a stopwatch error of 0.2 s changes that by only 0.5%. Tuners, and physicists before electronic counters, exploited this.

The same trick measures speed. In **heterodyne** detection, an unknown signal is combined with a known reference oscillator; the beat (difference) frequency is low and easy to count precisely, even when both originals are radio frequencies. Radar speed guns and Doppler ultrasound use the idea: reflected wave returns shifted by motion, beat against the transmitted reference, difference proportional to speed. Example: a 10 GHz radar reflecting off a car approaching at 30 m/s gets a Doppler shift of about 2v/c × f = 2 × 30 / (3.0 × 10⁸) × 10¹⁰ = 2,000 Hz. Counting a 2 kHz beat is trivial; measuring 10 GHz to one part in five million directly is not.

Beats also appear in space when two wave patterns of slightly different wavelength overlap: the **moiré pattern** on a screen or fabric, with broad bands spaced by the difference of spatial frequencies. Same mathematics, x instead of t. Topic 5 generalises this: a packet is beats with many frequencies at once.

## 3.4 Limits: when beats stop sounding like beats

If Δf grows beyond roughly 15–20 Hz, the ear stops hearing separate pulses and hears roughness, then two distinct tones. The mathematics does not change; perception does. If Δf is very small, below about 0.1 Hz, one beat takes over 10 s and drift in either source during that time spoils the measurement. Practical beat work lives between: Δf from a fraction of a hertz to a few hertz.

Also note what beats require: both waves present at the same point, in a linear medium, with stable frequencies over the observation. Random phase jitter in either source washes the envelope out. That requirement is coherence, Topic 8, arriving early.

## Summary

Two close frequencies superpose into a tone at the average frequency whose loudness pulses at the difference frequency. Phasor drift explains the factor of two. No new spectral component exists under linear addition; real difference-frequency signals require nonlinear mixing. Beats turn precise frequency differences into countable pulses.

**What you can now do:** predict beat frequency and perceived pitch, compute loud/quiet intensity ratios for unequal amplitudes, use beats to measure an unknown frequency against a reference, and distinguish envelope beats from nonlinear mixing.

**Used later in:** acoustics and instrument tuning, radio receivers (heterodyne), radar and medical Doppler, and wave packets, which are beats generalised to many frequencies.

## Calculation exercises

1. Tones at 256 Hz and 260 Hz, equal amplitude. Pitch heard, beat frequency, time between loud peaks?
2. A string beats at 3.0 Hz against a 330 Hz fork. What are the two possible string frequencies? How does the tuner decide which?
3. Amplitudes 1.0 and 0.80 units. Find max/min amplitude and intensity ratio during beats.
4. Timing beats: 15 loud peaks counted in 30 s against a 440.0 Hz reference, string known to be flat. String frequency?
5. Two oscillators at 100.0 MHz and 100.0005 MHz are combined linearly. Beat frequency? Is there a spectral component at that frequency?
6. Radar at 24 GHz, car approaching at 25 m/s. Doppler shift ≈ 2v f/c, c = 3.0 × 10⁸ m/s. Beat frequency against the transmitted signal?
7. Tones 440 Hz and 445 Hz start in phase. At what time are they first exactly out of phase? When next in phase?
8. A moiré: two gratings with line spacings 1.00 mm and 1.05 mm overlap. Band spacing is approximately d₁d₂/|d₁ − d₂|. Compute it and comment on the magnification.

## Solutions

1. Pitch ≈ **258 Hz**; beats **4 Hz**; peaks every **0.25 s**.
2. **327 Hz or 333 Hz**. Tighten slightly: if beats slow, it was flat (327); if they speed up, it was sharp (333).
3. Max amplitude **1.80**, min **0.20**; intensity ratio (1.80/0.20)² = **81**. Deep beats because amplitudes are close.
4. Δf = 15/30 = 0.50 Hz; flat, so **439.5 Hz**.
5. Δf = 0.0005 MHz = **500 Hz** envelope pulsing. **No** spectral component at 500 Hz under linear addition; spectrum has only the two 100 MHz lines.
6. Shift = 2 × 25 × 24 × 10⁹ / (3.0 × 10⁸) = **4,000 Hz**. A countable audio tone from a microwave measurement.
7. Relative phase drifts at Δf = 5 Hz. Out of phase after half a drift cycle: **0.10 s**. In phase again after **0.20 s**, the beat period.
8. Spacing = (1.00 × 1.05)/0.05 mm = **21 mm**. A 5% spacing difference produces bands 21 times the line spacing: moiré magnifies small differences, like beats in space.

## Essay prompts

1. Explain why a spectrum analyser and a human ear report different things for 440 + 442 Hz, and why neither is wrong. What would a nonlinear amplifier add to the spectrum?
2. A tuner says beats let her measure frequency "better than any single tone measurement." Explain the principle, with numbers, and state what limits the precision in practice.
3. Beats require stable frequencies. What happens to the beat pattern if one source drifts randomly in phase, and what does that tell you about what beats actually measure?
