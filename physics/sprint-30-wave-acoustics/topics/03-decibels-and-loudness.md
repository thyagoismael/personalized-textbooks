# Topic 3 — Decibels and Loudness

A whisper and a jet engine differ in intensity by a factor of about 10¹⁴. No one can think in such ratios directly, and the ear itself responds roughly logarithmically: equal *ratios* of intensity feel like roughly equal *steps* of loudness. The decibel is the engineering answer — a logarithmic ratio scale. It is also the most misused unit in everyday life, because a decibel number without a reference and without saying what quantity (intensity or pressure) is meaningless.

## Definitions

The **sound intensity level** in decibels is

$$β = 10 log₁₀(I/I₀)   dB,    I₀ = 10⁻¹² W/m²$$

I₀ is the conventional threshold of hearing at 1 kHz. Because I ∝ (Δp)², the **sound pressure level** (SPL), what meters actually measure, is

$$SPL = 20 log₁₀(Δp_rms/p₀)   dB,    p₀ = 20 µPa = 2 × 10⁻⁵ Pa$$

The 10 versus 20 is not a convention to memorise blindly; it is the square in I ∝ p² passing through the logarithm. For a plane wave in air the two numbers agree, which is why people say just "dB". Rules that follow immediately:

- Intensity ×10 → +10 dB. Intensity ×2 → +3.0 dB. Intensity ×100 → +20 dB.
- Pressure ×2 → +6.0 dB. Pressure ×10 → +20 dB.
- Distance ×2 in free field → intensity ÷4 → −6.0 dB.
- Two equal incoherent sources → intensity ×2 → +3 dB, not double the dB number.

| Sound | Level (dB) | Intensity (W/m²) |
|---|---|---|
| Threshold of hearing | 0 | 10⁻¹² |
| Quiet room, night | 30 | 10⁻⁹ |
| Conversation, 1 m | 60 | 10⁻⁶ |
| Vacuum cleaner, 1 m | 75 | 3 × 10⁻⁵ |
| Busy street | 85 | 3 × 10⁻⁴ |
| Chainsaw, 1 m | 110 | 10⁻¹ |
| Jet takeoff, 30 m | 130 | 10 |
| Threshold of pain | about 120–130 | 1–10 |

> **Misconception:** "90 dB is only a bit more than 60 dB, and two 60 dB machines make 120 dB." Both wrong, and dangerously so. 90 dB is 1000 times the intensity of 60 dB. Two 60 dB incoherent sources make 63 dB. Decibels add by converting back to intensity, adding, and converting again: β_total = 10 log₁₀(10^(β₁/10) + 10^(β₂/10)). A useful consequence: a source 10 dB below another adds only 0.4 dB to the total — in noise control, always attack the loudest source first; silencing the quiet ones accomplishes almost nothing.

## Loudness is not intensity

**Loudness** is perception; intensity and SPL are physics. Three gaps matter. First, frequency: the ear is most sensitive near 3–4 kHz (ear-canal resonance, Topic 8) and far less at 50 Hz or 15 kHz. A 50 Hz tone needs about 40 dB more SPL than a 1 kHz tone to sound equally loud at low levels. Sound-level meters therefore use **A-weighting**, a filter mimicking this sensitivity, reported as dBA — the unit in nearly all noise regulations. A bass-heavy source can measure modest dBA yet thump through walls, because A-weighting discounts the bass that the wall also fails to block.

Second, the doubling rule: about +10 dB (intensity ×10) is judged "twice as loud" by most listeners at mid frequencies. So +3 dB (double intensity) is clearly noticeable but nowhere near twice as loud; +1 dB is barely detectable. Third, duration and character: impulsive, tonal, or intermittent sounds annoy and damage differently from steady noise at the same average level, which is why regulations use time-averaged equivalent level, Leq, with penalties.

**Worked check 1 — adding sources.** Machines at 80 dB and 77 dB at a worker. Intensities relative: 10⁸ and 10^7.7 = 5.0 × 10⁷. Sum = 1.50 × 10⁸ → β = 10 log₁₀(1.50 × 10⁸) = 81.8 dB. Check bounds: must lie between 80 (louder alone) and 83 (two equal 80s). 81.8 is inside. Removing the 77 dB machine saves only 1.8 dB.

**Worked check 2 — distance.** A generator measures 92 dBA at 2 m. At 8 m in free field: distance ×4, level −20 log₁₀(4) = −12 dB, so 80 dBA. At 32 m: 68 dBA. Each doubling of distance buys 6 dB — distance is the cheapest noise control there is, until reflections and background noise floor it.

**Worked check 3 — pressure.** SPL = 94 dB is a standard calibration level. Δp_rms = p₀ × 10^(94/20) = 2 × 10⁻⁵ × 10^4.7 = 2 × 10⁻⁵ × 50,100 ≈ 1.0 Pa. Nice anchor: 94 dB ≈ 1 Pa rms. Then 74 dB ≈ 0.1 Pa, 114 dB ≈ 10 Pa. Even at the pain threshold, pressure swings are about 0.01% of atmospheric pressure.

Hearing-damage rules use the exchange rate: occupational limits commonly allow 85 dBA for 8 hours, halving allowed time per +3 dB (equal-energy rule). So 88 dBA → 4 h, 91 → 2 h, 100 dBA → 15 minutes. The physics is Topic 2's energy; the biology is Topic 8.

## Averaging, peaks, and honest reporting

Because decibels are logarithms, averaging them arithmetically is wrong. Two periods at 80 dBA and 60 dBA do not average to 70 dBA; the energy average, Leq, is 10 log₁₀((10⁸ + 10⁶)/2) ≈ 77 dBA, dominated by the loud period. This is not pedantry: a factory that is quiet half the shift and loud the other half has an exposure set almost entirely by the loud half, and a report averaging decibel readings understates dose. Peak level is a separate quantity again: a hammer blow may peak at 130 dB for a millisecond while contributing little to Leq, yet peaks above about 140 dB damage ears directly. A complete noise report therefore states Leq with its period, peak level, weighting, microphone position, and calibration — five items, without which a decibel number is an anecdote. The same discipline applies to audio specifications: sensitivity, maximum SPL, and signal-to-noise ratio are all decibel ratios, and each is meaningless until its reference and conditions are named. Train the reflex now: every dB gets asked "relative to what, of what quantity, measured how?"

## Exercises — calculation

1. I = 10⁻⁵ W/m². Level in dB? I = 5 × 10⁻⁷ W/m²?
2. A sound rises from 50 dB to 80 dB. Intensity ratio? Pressure ratio? Roughly how many times louder perceived?
3. Two incoherent sources: 70 dB and 70 dB. Total? Three sources of 70 dB? Ten?
4. Sources of 90 dB and 80 dB together. Total? What if the 80 dB source is removed?
5. A siren is 110 dB at 5 m. Level at 20 m and at 80 m (free field)?
6. Δp_rms = 0.050 Pa. SPL? Intensity?
7. A worker is exposed to 94 dBA. Using 85 dBA/8 h with 3 dB exchange, allowed time? At 82 dBA?
8. A speaker produces 95 dB at 1 m on axis. What acoustic power does that imply if it radiated isotropically? (I from dB, then P = I × 4πr².) Comment on the isotropy assumption.

## Solutions

1. 10 log₁₀(10⁷) = 70 dB. 10 log₁₀(5 × 10⁵) = 10 × 5.70 = 57 dB.
2. Δβ = 30 dB → intensity ×10³ = 1000, pressure ×10^1.5 ≈ 31.6, perceived roughly 2³ = 8 times louder (10 dB per doubling).
3. Two: 73.0 dB. Three: 70 + 10 log₁₀3 = 74.8 dB. Ten: 80 dB. Each doubling of source count adds 3 dB.
4. 10 log₁₀(10⁹ + 10⁸) = 10 log₁₀(1.1 × 10⁹) = 90.4 dB. Removing the quieter source saves 0.4 dB — attack the loud one.
5. 5 → 20 m is ×4: −12 dB → 98 dB. 5 → 80 m is ×16: −24 dB → 86 dB.
6. SPL = 20 log₁₀(0.050/2 × 10⁻⁵) = 20 log₁₀(2500) = 20 × 3.40 = 68 dB. I = (0.050)²/412 = 6.1 × 10⁻⁶ W/m². Cross-check: 68 dB → I = 10⁻¹² × 10^6.8 = 6.3 × 10⁻⁶. Agreement (rounding).
7. 94 is 9 dB over 85, three halvings: 8 h → 1 h. 82 dBA is 3 dB under: 16 h allowed, i.e. a full shift is fine by this rule.
8. I = 10⁻¹² × 10^9.5 = 3.16 × 10⁻³ W/m². P = 3.16 × 10⁻³ × 4π × 1 = 0.040 W. Real speakers are directional, so true total power is less than this isotropic estimate — on-axis level overstates total power.

## Exercises — essay

1. Explain to a shopkeeper why his neighbour's complaint about a 65 dBA generator is not answered by "it is only 5 dB more than conversation," using intensity ratios and the doubling-of-loudness rule.
2. Two factories each claim their machine is "only 3 dB louder" than a competitor's. What does 3 dB mean in intensity, in pressure, and in perceived loudness? When is the claim honest but misleading?
3. Why do regulations use dBA and time-averaged Leq instead of raw peak SPL? Give a case where each correction changes the verdict.

## Summary

β = 10 log₁₀(I/I₀), SPL = 20 log₁₀(p_rms/p₀); +3 dB doubles intensity, +6 dB doubles pressure or halves distance effect, +10 dB sounds about twice as loud. Sources add in intensity, never in dB. A-weighting and Leq adapt physics to the ear and to exposure time.

**What you can now do:** convert dB ↔ intensity ↔ pressure, add sources correctly, predict level versus distance, and apply the 85 dBA/3 dB exchange rule.

**Forward:** Topics 4–5 put sound in pipes and on strings, where boundary conditions select discrete resonant frequencies — the physics inside every wind and string instrument.
