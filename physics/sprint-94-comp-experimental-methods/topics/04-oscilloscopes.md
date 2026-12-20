# Topic 4 — Oscilloscopes

The oscilloscope is the instrument of time-domain truth. Where a meter reports a number, a scope shows a waveform: its shape, timing, ringing, glitches, and relation to other signals. Most modern oscilloscopes are digital: they sample the input voltage with an analogue-to-digital converter, store samples in memory, and draw the reconstructed waveform. The older analogue scope deflected an electron beam directly, but the concepts — vertical scale, timebase, trigger, bandwidth, probe — carry over unchanged, and skill with them separates diagnosis from guesswork.

## Scales, trigger, and bandwidth

The vertical scale, in volts per division, sets how much voltage one grid square represents. The horizontal timebase, in seconds per division, sets the time window. A signal of 2.0 V peak-to-peak on a 0.50 V per division scale spans four divisions. A 10 kHz sine wave has period 100 μs; on a 25 μs per division timebase, one period spans four divisions. Choosing scales so the signal fills much of the screen without clipping is not cosmetics: it maximises resolution against noise and quantisation, exactly as gain choice did in Topic 2.

The **trigger** decides when acquisition starts, typically when the signal crosses a chosen level in a chosen direction. Without a stable trigger, successive sweeps start at random phases and the display smears. Trigger level, slope, source, and holdoff are diagnostic tools: triggering on a second channel reveals relative timing; triggering on a rare glitch, with appropriate conditions, captures events that averaging would hide. A waveform that will not trigger stably is itself information — the signal may be noisy, intermittent, amplitude-modulated, or not periodic at all.

**Bandwidth** is the frequency at which response falls to about 71 percent, the −3 dB point. A scope of 100 MHz bandwidth displays a 100 MHz sine at reduced amplitude and rounds fast edges. The relation between bandwidth and fastest faithfully displayed rise time is approximately

$$ tr ≈ 0.35 / bandwidth $$

A 100 MHz scope has rise time near 3.5 ns; a 20 MHz scope, near 17.5 ns. Measuring a 5 ns edge with a 20 MHz scope mostly measures the scope. For accurate amplitude measurement of a sine wave, bandwidth several times the signal frequency is wanted; for edge timing, the scope rise time should be well below the signal rise time, since measured and true rise times combine roughly in quadrature.

## Probes: the forgotten half of the instrument

A probe connects circuit to scope, and its properties enter every measurement. A standard **10× probe** attenuates by a factor of ten, presenting about 10 MΩ resistance and roughly 10–15 pF capacitance to the circuit, instead of the scope input's 1 MΩ and higher capacitance. The attenuation must be accounted for in scaling, which modern scopes detect automatically, but the loading remains: 12 pF at 100 MHz has reactance 1/(2πfC) ≈ 133 Ω, a heavy load on a high-impedance node. Probes must be **compensated**: an adjustable capacitor in the probe is trimmed against the scope's calibration square wave until edges are flat, neither rounded nor peaked. An uncompensated probe distorts every fast waveform it touches.

The probe ground lead is a notorious artefact source. A long ground lead adds inductance, which with probe capacitance rings at high frequency, decorating clean edges with oscillation that belongs to the measurement, not the circuit. Short ground springs, probing directly at the point of interest with ground nearby, and awareness of loop area cure most phantom ringing. **Differential probes** measure the difference between two points while rejecting common-mode voltage, and are mandatory where neither point is at earth potential. An ordinary probe ground clip is connected to earth; clipping it to a non-earth point can short the circuit through the scope. That single fact causes more damaged equipment, and more danger, than any other scope error.

## Sampling, aliasing, and memory

A digital scope samples at a finite **sample rate**. To represent a signal faithfully, the sample rate must exceed twice the highest frequency present, the Nyquist criterion of Topic 5, and in practice five to ten samples per period are needed to see shape. A 1 GS/s scope sampling a 200 MHz sine gets five samples per cycle, adequate with interpolation; sampling a 600 MHz signal aliases it into a false lower frequency that looks perfectly plausible. Bandwidth limiting, which deliberately reduces front-end bandwidth, is therefore a feature: it prevents high-frequency noise and interference from aliasing into the displayed band and improves resolution for slow signals.

Memory depth determines how long a record lasts at a given sample rate. A scope with 10 million points sampling at 1 GS/s records 10 ms. Capturing a brief glitch within a long slow process forces a choice between sample rate and record length, resolved by segmented memory, trigger conditions that capture only events of interest, or a second instrument. Vertical resolution is typically 8 bits, 256 levels, in a general-purpose scope: a signal filling the screen is resolved to about 0.4 percent of full scale per step. High-resolution modes average or filter to gain effective bits at reduced bandwidth. A scope is thus a superb waveform instrument and a mediocre precision voltmeter; using it for the latter, when a meter would serve, wastes its strengths and inherits its limits.

## Measurements and cursors

Automatic measurements — frequency, period, peak-to-peak and root-mean-square voltage, rise time, duty cycle — are computed from the acquired samples and inherit every error of scaling, bandwidth, aliasing, and noise. Root-mean-square of a noisy signal includes the noise power. Peak-to-peak over a long record captures the most extreme noise excursion, growing with record length. Cursors placed by eye on a clean, well-scaled waveform often beat automatic numbers on a poor one. The professional habit is to state how a number was obtained: which channel, scale, bandwidth limit, and whether averaging was on. Averaging many triggered acquisitions reduces random noise beautifully for repetitive signals and erases exactly the jitter, intermittency, and single-shot behaviour that may be the point of the investigation. Envelope or persistence display, which accumulates many acquisitions, shows variation instead of hiding it.

Two further habits repay cultivation. First, verify the measurement chain with a known signal, the scope calibration output or a trusted generator, whenever results surprise. Second, record settings with any saved waveform: scales, coupling, bandwidth limit, probe attenuation, and trigger conditions are part of the data, and a screenshot without them is an anecdote.

> **Misconception:** The oscilloscope shows what the signal is, full stop. It shows what survives the probe loading, ground lead inductance, front-end bandwidth, sampling, and display processing. Ringing may be the ground lead; a smooth sine may be an alias; a clean averaged trace may conceal violent jitter. Every surprising waveform deserves the question: is this the circuit, or is this the measurement?

## Worked examples

**Example 1 — Rise time and bandwidth.** A signal edge has true rise time 10 ns. Measured with a 100 MHz scope of rise time 3.5 ns, the displayed rise time is about √(10² + 3.5²) = √112 ≈ 10.6 ns, a 6 percent overestimate. With a 20 MHz scope, rise time 17.5 ns, the display shows √(100 + 306) ≈ 20 ns, double the truth. Bandwidth choice is error budgeting.

**Example 2 — Probe loading.** A node has source resistance 10 kΩ and is probed with a 10× probe of 12 pF capacitance. The resistance-capacitance time constant is 10000 × 12 × 10⁻¹² = 1.2 × 10⁻⁷ s, or 120 ns, corresponding to bandwidth near 1/(2π × 120 ns) ≈ 1.3 MHz at that node. Fast signals there are slowed by the act of probing; a low-capacitance active probe is the remedy.

**Example 3 — Sampling and record length.** A scope samples at 2.0 GS/s with 20 million points of memory. Record duration is 20 × 10⁶/2.0 × 10⁹ = 0.010 s, or 10 ms. To capture a 1.0 s process in one record, sample rate must fall to 20 MS/s, giving Nyquist frequency 10 MHz and faithful shape only well below that. The trade is unavoidable; trigger strategy decides what is kept.

## Exercises

1. A sine wave spans 6.0 divisions peak-to-peak at 0.20 V per division, and one period spans 5.0 divisions at 2.0 μs per division. Find peak-to-peak voltage, period, and frequency.
2. Estimate the rise time of scopes with bandwidths 50 MHz and 500 MHz.
3. A 10× probe presents 10 MΩ and 15 pF. What is the capacitive reactance at 10 MHz and at 100 MHz? At which frequency does it equal 10 kΩ?
4. A digital scope samples at 250 MS/s. What is the Nyquist frequency? A 180 MHz sine is applied; at what apparent frequency does it alias, assuming it reaches the sampler?
5. An 8-bit scope displays a signal filling half of full scale. Roughly how many quantisation levels span the signal, and what percentage of the signal is one step?
6. Why does clipping a standard probe ground lead onto a point at 5 V relative to earth damage equipment, and what probe type should be used instead?

### Solutions

1. Peak-to-peak voltage = 6.0 × 0.20 = 1.2 V. Period = 5.0 × 2.0 = 10 μs. Frequency = 1/10 μs = 100 kHz.
2. Rise time ≈ 0.35/bandwidth: 0.35/50 MHz = 7.0 ns; 0.35/500 MHz = 0.70 ns.
3. Reactance = 1/(2πfC). At 10 MHz: 1/(2π × 10⁷ × 15 × 10⁻¹²) ≈ 1060 Ω. At 100 MHz: about 106 Ω. Reactance equals 10 kΩ when f = 1/(2π × 10000 × 15 × 10⁻¹²) ≈ 1.06 MHz. Above roughly a megahertz, capacitance dominates the loading.
4. Nyquist frequency is half the sample rate, 125 MHz. A 180 MHz signal aliases to 250 − 180 = 70 MHz, a convincing false waveform.
5. Half of 256 levels is 128 levels. One step is about 1/128 ≈ 0.78 percent of the signal. Filling the screen halves that percentage.
6. The ground lead is connected through the scope to earth, so clipping it to a 5 V point short-circuits that point to earth through a low-resistance path, with current limited only by the circuit. A differential probe, or an isolated measurement, measures between two non-earth points without imposing earth on either.

## Essay prompts

1. A colleague reports ringing on a fast digital edge. Describe how you would determine whether the ringing is in the circuit or created by probing, bandwidth, or sampling, and what changes would test each hypothesis.
2. Compare the oscilloscope with a voltmeter and a spectrum analyser as measurement instruments: what question does each answer well, and what characteristic error does each invite?
