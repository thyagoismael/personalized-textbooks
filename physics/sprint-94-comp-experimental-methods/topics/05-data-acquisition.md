# Topic 5 — Data Acquisition and Digitisation

Modern experiments end in numbers stored by a computer. **Data acquisition** is the chain that gets them there faithfully: sensor, conditioning, anti-alias filtering, analogue-to-digital conversion, timing, and storage with enough metadata to interpret the result later. Each link can silently corrupt the record. The mathematics of sampling is unforgiving but simple, and respecting it is cheaper than discovering, after a month of data taking, that the interesting peak was an alias of interference.

## Sampling and the Nyquist criterion

Sampling measures a continuous signal at discrete times separated by interval Ts, the reciprocal of the **sample rate** fs. The **Nyquist criterion** states that a signal containing no frequencies above fmax can be reconstructed exactly from samples taken faster than 2fmax. Half the sample rate, fs/2, is the **Nyquist frequency**. Frequencies above it do not disappear; they **alias**, folding back into the band below Nyquist and impersonating genuine low-frequency signal. A component at frequency f sampled at fs appears at the alias frequency obtained by subtracting the nearest multiple of fs and taking the absolute value. Sampling a 900 Hz tone at 1000 samples per second produces samples identical to a 100 Hz tone. No software can afterwards tell which was present.

$$ fs > 2 fmax $$

The practical defences are two. First, **anti-alias filtering**: an analogue low-pass filter before the converter removes energy above Nyquist, so there is nothing to fold back. Because real filters roll off gradually, sample rates are chosen comfortably above twice the signal bandwidth, leaving a transition band for the filter. Second, oversampling: sampling far faster than needed, then filtering and decimating digitally, where sharp filters are cheap and stable. What never works is sampling first and hoping. Aliased interference is indistinguishable from signal by construction.

Sample-rate choice also interacts with time resolution and data volume. Recording eight channels at 1 MS/s with two bytes per sample generates 16 MB per second, about 58 GB per hour. Triggered acquisition, recording only around events of interest, and on-the-fly reduction to physically meaningful quantities are often necessities, but reduction must preserve what later analysis needs. Raw data, once discarded, cannot be unreduced. Storage is cheap compared with repeating an experiment; metadata is cheaper still and more often missing.

## Analogue-to-digital conversion

An **analogue-to-digital converter**, ADC, maps a voltage within its input range to an integer code. An N-bit converter has 2ᴺ levels. A 12-bit converter spanning ±5 V has step size, one **least significant bit**, of 10 V/4096 ≈ 2.44 mV. A 16-bit converter over the same span has step 10/65536 ≈ 0.153 mV. **Quantisation error**, the rounding to the nearest level, behaves like noise of root-mean-square size step/√12 when the signal exercises many levels. Matching converter range to signal size matters as much as bits: a 16-bit converter measuring a signal occupying one percent of its range delivers barely 9 effective bits on that signal. Gain before conversion, Topic 2 again, is how resolution is earned.

Converter architectures trade speed against resolution. Integrating converters average over a fixed interval, rejecting line-frequency interference when the interval spans whole line cycles, and achieve high resolution slowly: ideal for steady sensor readings. Successive-approximation converters offer moderate speed and resolution for general acquisition. Flash and pipelined converters reach very high sample rates at lower resolution for fast waveforms. Delta-sigma converters oversample massively and shape quantisation noise out of the band of interest, achieving 20 or more effective bits at audio-like rates. Choosing among them is choosing which of speed, resolution, and cost to sacrifice; the physics of the signal should make that choice, not habit.

Real converters also have offset, gain error, and nonlinearity, specified and calibrated like any sensor. **Effective number of bits** summarises actual performance including noise and distortion, and is always less than the headline bit count at high input frequencies. Timing jitter in the sampling clock converts signal slope into voltage error: a fast-slewing signal sampled a picosecond late is recorded at the wrong voltage. For high-frequency, high-resolution acquisition, clock quality is part of the instrument.

## Multiplexing, timing, and synchronisation

Many acquisition systems share one converter among channels through a **multiplexer**, sampling channels in sequence. The resulting time skew between channels corrupts phase measurements and any comparison assuming simultaneity. Skew of 10 μs between channels measuring a 1 kHz signal is a phase error of 360 × 1000 × 10 × 10⁻⁶ = 3.6 degrees. Simultaneous sample-and-hold circuits, or a converter per channel, remove the skew at higher cost. Where channels must be compared — voltage and current for power, reference and signal for lock-in detection, arrays for beam position — simultaneity is a specification to demand explicitly.

Timing generally deserves the same care as voltage. Timestamps should come from a stable clock, with known relation to external events: a trigger input, a synchronisation pulse shared between instruments, or a common time standard. Drift between two free-running clocks of 50 parts per million accumulates 50 μs per second, 0.18 s per hour, enough to misalign supposedly simultaneous records. Recording a shared timing signal in every data stream is cheap insurance. Likewise, every file should carry its own context: sample rate, gains, ranges, filter settings, sensor identities, calibration constants, units, and date. Data without metadata become archaeology within months.

## From samples to conclusions

Digitised data invite powerful analysis: Fourier transforms reveal spectra, fitting extracts parameters, averaging beats down noise. Each tool has failure modes continuous with this sprint's themes. A Fourier transform of a finite record has frequency resolution about 1/record duration; windowing trades resolution against leakage of strong components into neighbouring bins. Fitting a model to data with correlated noise understates parameter uncertainties. Averaging records aligned by an imperfect trigger smears fast features. The defence is the same as everywhere: simulate. Generate synthetic data with known truth, pass it through the acquisition and analysis chain, and verify recovery. A pipeline never tested on known input is an opinion generator.

Dead time and throughput complete the picture for counting systems. After each event, detectors and electronics may be blind for a dead time τ; at true rate r, the observed rate falls below r, by a factor near 1/(1 + rτ) in one common model. At rτ = 0.10 the loss is about 9 percent and, worse, rate-dependent, distorting comparisons between strong and weak signals. Measuring dead time and correcting, or keeping rates low enough to neglect it, is part of honest counting.

> **Misconception:** Digitisation preserves the signal, and more bits or a higher sample rate are automatically better. Sampling without anti-alias filtering manufactures false low frequencies. Bits beyond the noise floor record noise in finer detail. Sample rate beyond the signal bandwidth buys data volume and aliasing headroom, not information. The correct specification flows from the signal: its bandwidth, amplitude range, required resolution, and timing relations.

## Worked examples

**Example 1 — Aliasing.** A vibration signal contains components up to 400 Hz, plus 5.0 kHz interference from nearby equipment. Sampling at 1000 samples per second gives Nyquist frequency 500 Hz. The 5.0 kHz interference aliases to 5000 − 5 × 1000 = 0 Hz, a false steady offset, and any slight drift of the interference frequency becomes a false slow wander. An anti-alias filter cutting off near 400 Hz, or sampling at 20 kS/s with digital filtering, prevents the impersonation.

**Example 2 — Resolution and range.** A 16-bit ADC spans 0 to 10 V, step 10/65536 ≈ 0.153 mV. A sensor signal of 0 to 100 mV occupies only about 650 levels, roughly 9.3 bits of the converter. Amplifying the signal by gain 50 before conversion maps it to 0 to 5.0 V, about 32768 levels, and the quantisation step referred to the sensor falls to about 3.1 μV. Amplifier noise and offset then set the real limit, as they should.

**Example 3 — Data volume and triggering.** Four channels sampled at 100 kS/s, two bytes per sample, produce 4 × 100000 × 2 = 800,000 bytes per second, about 2.9 GB per hour. If the phenomenon is a 10 ms event occurring once per minute, triggered recording of 20 ms windows captures it in 4 × 2000 × 2 = 16 kB per event. Triggering converts an unmanageable stream into a curated archive, provided the trigger cannot miss the event.

## Exercises

1. A signal contains frequencies up to 2.0 kHz. What minimum sample rate does the Nyquist criterion require, and what rate would you choose in practice with a real anti-alias filter? Justify briefly.
2. A 60 Hz interference component is sampled at 50 samples per second without filtering. At what frequency does it appear?
3. A 12-bit ADC spans ±2.5 V. Find the step size and the quantisation noise root-mean-square, step/√12.
4. How many levels does a 24-bit converter have, and what step size over a 10 V span? Why is effective resolution in practice lower?
5. Two channels are multiplexed with 5.0 μs skew. What phase error results at 10 kHz? At what frequency does the skew cause 1.0 degree error?
6. A counting system has dead time 2.0 μs. Estimate fractional loss at true rates of 10,000 and 100,000 counts per second using observed = true/(1 + true × τ).

### Solutions

1. Nyquist requires fs above 4.0 kS/s. In practice 10 to 20 kS/s leaves room for a realisable anti-alias filter transition band between 2.0 kHz and the Nyquist frequency.
2. Alias frequency = |60 − 50| = 10 Hz. Line interference masquerades as a 10 Hz signal, a classic artefact.
3. Span is 5.0 V over 4096 levels: step ≈ 1.22 mV. Quantisation noise ≈ 1.22/3.46 ≈ 0.35 mV root-mean-square.
4. Levels = 2²⁴ = 16,777,216. Step = 10/16,777,216 ≈ 0.60 μV. Thermal and amplifier noise, nonlinearity, and clock jitter exceed this step, so effective bits fall short of 24.
5. Phase error = 360 × 10000 × 5.0 × 10⁻⁶ = 18 degrees. One degree occurs at f = 1/(360 × 5.0 × 10⁻⁶) ≈ 556 Hz.
6. At 10,000 per second, true × τ = 0.020, observed fraction = 1/1.020 ≈ 0.980, loss about 2.0 percent. At 100,000 per second, true × τ = 0.20, fraction = 1/1.20 ≈ 0.833, loss about 17 percent.

## Essay prompts

1. Explain aliasing from first principles, why it cannot be undone after sampling, and how anti-alias filtering and oversampling each prevent it. Include a numerical example in which interference impersonates signal.
2. Design a data acquisition chain for a multi-channel experiment of your choice: specify bandwidth, sample rate, resolution, simultaneity, timing, storage, and metadata, justifying each from the physics of the signal.
