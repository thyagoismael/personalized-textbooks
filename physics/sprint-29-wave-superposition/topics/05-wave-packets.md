# 5. Wave packets

A pure sinusoid extends forever, in space and time. It carries a perfectly defined frequency and no information: it never starts, never stops, never changes. Real signals are finite. A spoken syllable, a radar pulse, a click of a switch: each occupies a limited stretch of time and space. Building something finite out of infinite sinusoids requires adding many of them, arranged so they reinforce in one region and cancel outside it. That localised sum is a **wave packet**, and the price of localisation is a spread of frequencies. This trade-off is one of the deepest in physics; it reappears as the uncertainty principle.

## 5.1 From two waves to many

Start with beats (Topic 3): two frequencies give an envelope that pulses forever, localising nothing; the loud regions repeat endlessly. Add a third frequency, then a fourth, evenly spaced, with suitable phases. The envelope sharpens: one main peak grows, side peaks shrink relative to it. With a continuous spread of wavenumbers between k₀ − Δk/2 and k₀ + Δk/2, the sum becomes a single **packet**: a carrier oscillation at k₀ inside an envelope of width Δx, travelling as a unit if the medium is non-dispersive.

The mechanism is interference with a budget. Inside the packet, components are roughly in phase and add. Outside, their phases are spread around the circle and cancel. To cancel over a shorter distance, phases must spread faster with x, which requires a wider spread of k. Quantitatively, for any packet,

$$ Δx · Δk ≈ 1 $$

to order of magnitude, where Δx is packet width and Δk is the spread of wavenumbers. Precise constants depend on how width is defined. For a Gaussian packet with root-mean-square widths, Δx·Δk = 1/2 exactly, the minimum possible. Other definitions give constants of order unity. The content is the inverse relation, not the constant: narrow in space means broad in k, and vice versa. A pure sinusoid is the extreme: Δk = 0, Δx infinite.

The time version is identical, with frequency spread Δf and duration Δt:

$$ Δt · Δf ≈ 1 $$

A 1 ms click has frequency spread of order 1 kHz. A tone lasting 1 s can have its frequency defined to order 1 Hz. This is why a short drum hit has no definite pitch and a long organ note does, and why measuring frequency precisely takes time: the signal itself does not contain sharper information until it has lasted long enough.

Worked example. An ultrasound pulse for medical imaging lasts 2.0 µs (2.0 × 10⁻⁶ s) at centre frequency 5 MHz. Frequency spread Δf ≈ 1/Δt = 0.50 MHz, ten percent of centre. Spatial length in tissue, sound speed about 1,540 m/s: Δx ≈ vΔt ≈ 3.1 mm. Two reflectors closer than roughly half that merge into one echo. Check: shorter pulse, better resolution, broader bandwidth required from the transducer. That trade is the design problem of every pulsed instrument.

## 5.2 Anatomy of a packet

Name the parts. The **carrier** is the fast oscillation inside, wavenumber k₀, frequency f₀. The **envelope** is the slow outline, width Δx, which is where the energy and the information live. A receiver does not care about individual carrier crests; it detects the envelope arriving. Radar measures distance by envelope arrival time. A radio demodulator extracts the envelope (or its phase and frequency variations). When Topic 6 distinguishes group velocity from phase velocity, it is exactly envelope speed versus crest speed.

Phases matter as much as amplitudes. Components with random phases sum to noise, not a packet, even with the same frequency spread. A packet is a coordinated sum: phases aligned at the packet centre. Fourier synthesis (Topic 7) is the bookkeeping of those amplitudes and phases.

> **Misconception:** "A packet is a small piece cut out of a sine wave." Cutting is multiplication by a window in time, which in frequency is convolution with a broad function: the cut piece contains many frequencies, not one. A gated 440 Hz tone lasting 10 ms has spectral width of order 100 Hz. It is a packet centred at 440 Hz, not a pure tone with edges.

## 5.3 Packets in dispersive media spread out

In a non-dispersive medium (ideal string, sound in air to good approximation, light in vacuum) all components travel at the same speed, and the packet keeps its shape. In a **dispersive** medium, speed depends on frequency, components drift apart, and the packet spreads and distorts as it travels. Ocean swell sorts itself by wavelength over long distances, long waves arriving first. An optical pulse in a glass fibre spreads because colours travel at slightly different speeds, limiting data rate over distance; engineers fight this with dispersion compensation. A packet that spreads is not losing energy; its energy occupies more space and time, peak amplitude falling accordingly.

Spreading is also why the Δx·Δk relation is a minimum, not a permanent state. A packet can start at the minimum and grow. It cannot start below the minimum. Remember that asymmetry when quantum mechanics states the same bound for position and momentum, with Δx·Δp ≥ ħ/2 following from Δk = Δp/ħ. The wave mathematics you are learning now is the machinery underneath.

## 5.4 Bandwidth is a resource

Every communication system spends bandwidth to buy localisation in time, which is data rate. A channel of bandwidth B can carry symbols of duration roughly 1/B, hence of order B symbols per second. FM radio uses about 200 kHz per station; a voice telephone channel about 4 kHz; fibre links use terahertz of optical bandwidth. The Δt·Δf ≈ 1 relation is the root of those numbers. Conversely, a system that must reject interference narrows its bandwidth and accepts slow response, the same trade as the high-Q resonator in earlier sprints: selectivity versus speed, one Fourier trade in many costumes.

Worked check. A Morse code signal with dots of 50 ms duration needs bandwidth of order 1/0.050 = 20 Hz. A filter narrower than that smears dots into dashes. If a calculation claims clean 50 ms signalling through a 2 Hz filter, it is wrong regardless of amplifier quality. The packet relation is a feasibility check before any design work.

## Summary

Finite signals are packets: many sinusoids reinforcing in a region and cancelling outside. Localisation costs frequency spread, Δx·Δk ≈ 1 and Δt·Δf ≈ 1, with constants of order unity set by definitions. The envelope carries energy and information; in dispersive media packets spread. Bandwidth buys time resolution.

**What you can now do:** estimate frequency spread from duration and spatial width from wavenumber spread, explain pitch definition versus click, judge feasibility of signalling through a given bandwidth, and predict packet spreading in dispersive media.

**Used later in:** group velocity next topic, acoustics and ultrasound, telecommunications, optics, and quantum mechanics, where particles are packets and the same trade-off becomes uncertainty.

## Calculation exercises

1. A tone burst lasts 5.0 ms. Estimate its frequency spread. If centred at 1,000 Hz, is pitch well defined?
2. A packet in a string has width Δx = 0.20 m. Estimate Δk and the corresponding wavelength spread around λ₀ = 0.50 m (k₀ = 2π/λ₀; Δλ/λ ≈ Δk/k).
3. Radar pulse duration 0.10 µs, c = 3.0 × 10⁸ m/s. Pulse length in space? Two aircraft separated along the beam by 10 m: separate echoes or merged?
4. Gaussian packet, rms Δx = 1.0 mm. Minimum rms Δk? Corresponding Δp in quantum terms is ħΔk; you need not evaluate ħ, just state the relation and units.
5. A channel bandwidth is 10 kHz. Shortest symbol duration, order of magnitude? Symbols per second?
6. A click lasts 0.10 ms. Frequency spread? Why does it sound like a click and not a note?
7. Ocean packet: components 100 m and 120 m wavelength travel at speeds proportional to √λ (deep water). Ratio of speeds? Which arrives first at a distant beach?
8. A filter bandwidth is 100 Hz. A pulse of duration 1.0 ms enters. What happens to its duration at output, roughly, and why?

## Solutions

1. Δf ≈ 1/0.0050 = **200 Hz**, twenty percent of 1,000 Hz. Pitch is **poorly defined**; it sounds like a short thock with a pitch hint.
2. Δk ≈ 1/Δx = **5.0 rad/m**. k₀ = 2π/0.50 ≈ 12.6 rad/m. Δk/k ≈ 0.40, so Δλ ≈ 0.40 × 0.50 = **0.20 m**. A short packet is spectrally very broad.
3. Length = cΔt = 3.0 × 10⁸ × 1.0 × 10⁻⁷ = **30 m**. Separation 10 m is less than pulse length: echoes **merge**. Resolution needs shorter pulses or pulse compression.
4. Δk = 1/(2Δx) = **500 m⁻¹** (rms Gaussian). Δp = ħΔk, units kg·m/s, since ħ has units J·s. The packet bound becomes the uncertainty bound.
5. Δt ≈ 1/B = **0.10 ms**; of order **10,000 symbols/s**. Bandwidth is rate.
6. Δf ≈ 1/10⁻⁴ = **10 kHz**, spread across the audible range. No single pitch dominates; the ear reports a click.
7. Speed ratio √(120/100) ≈ **1.095**. Longer wavelength is about 9.5% faster and **arrives first**; swell sorts itself by period.
8. Output duration becomes of order 1/B = **10 ms**. The filter removes frequency components needed for a 1 ms edge; what remains cannot change faster than its bandwidth allows. Pulse is smeared tenfold.

## Essay prompts

1. Explain why a very short sound has no definite pitch, using Δt·Δf ≈ 1 and a numerical example. Why is this a property of the signal, not a defect of the ear?
2. A salesman claims a filter with 10 Hz bandwidth that passes 1 ms pulses unchanged. Refute him with the packet relation, and state what the filter actually does to the pulse.
3. Compare a wave packet with a pure sinusoid as carriers of information. What does each define sharply, what does each leave undefined, and why must communication use packets?
