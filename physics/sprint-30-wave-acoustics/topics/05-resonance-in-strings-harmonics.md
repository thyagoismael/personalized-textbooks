# Topic 5 — Resonance in Strings, Harmonics

Pluck a guitar string and it does not vibrate in one simple shape. It vibrates in all its allowed shapes at once — the fundamental that names the note, plus harmonics at 2, 3, 4... times that frequency, each with its own amplitude and decay. The recipe of harmonic amplitudes is why a guitar, a piano, and a violin playing the same written pitch are instantly distinguishable. This topic derives the allowed frequencies, then explains what sets the recipe.

## Standing waves on a string

A string fixed at both ends has displacement nodes at both ends (contrast Topic 4's open pipe). The wave speed on the string is not the speed of sound; it is set by tension T (newtons) and linear mass density µ (kg/m):

$$v_string = √(T/µ)$$

Fitting integer half-wavelengths into length L, exactly as for the open pipe:

$$f_n = n v_string/(2L) = (n/(2L)) √(T/µ),    n = 1, 2, 3, ...$$

Three controls, three musical actions. Shorten L (finger on a fret) → f rises as 1/L; halving L doubles f, the octave, which is why the 12th fret sits at the string's midpoint. Raise tension T (tuning peg) → f rises as √T; doubling f needs four times the tension, which is why strings break when tuned a few semitones sharp. Raise µ (thicker, wound bass strings) → f falls as 1/√µ, letting a short instrument reach low notes. A piano's bass strings are wound with copper precisely to add µ without impossible length or tension.

**Harmonics** (also called overtones; the nth harmonic is the (n−1)th overtone — a naming trap, use "harmonic n" with the number) are the modes n ≥ 2. Touching a string lightly at its midpoint suppresses odd modes (they have an antinode there) and lets the second harmonic ring: the bell-like "harmonic" guitarists play. Touch at L/3 and the third harmonic speaks. The node positions are mode filters you can operate with a fingertip.

> **Misconception:** "The string vibrates at one frequency; harmonics are added by the instrument body." The string itself supports all modes simultaneously, and the pluck position decides their initial amplitudes: plucking at the midpoint cannot excite even harmonics (they have a node there), giving a hollow tone; plucking near the bridge excites many high harmonics, giving a bright, nasal tone. The body then radiates some frequencies better than others, but the harmonic recipe starts at the pluck point. Test it: same string, pluck at centre versus near bridge, and hear the timbre change with no change in pitch.

## Worked checks

**Worked check 1 — guitar A string.** L = 0.65 m, f₁ = 110 Hz. v_string = 2Lf₁ = 2 × 0.65 × 110 = 143 m/s. If µ = 0.0030 kg/m, tension T = µv² = 0.0030 × 20,449 ≈ 61 N, about 6.2 kg of pull. Six strings: total neck load of order 400 N. Units: (kg/m)(m/s)² = kg·m/s² = N. Correct.

**Worked check 2 — fretting.** To raise pitch by one semitone, f × 2^(1/12) = 1.0595, so L must shrink by factor 1/1.0595 = 0.9439. From the nut, first fret sits at 0.65 × (1 − 0.9439) = 0.0365 m. Each successive fret spacing shrinks by the same factor — the visible crowding of frets toward the body is exponential spacing, equal ratios for equal musical steps. This is the same logarithmic perception as decibels: pitch, like loudness, is judged in ratios.

**Worked check 3 — tuning sensitivity.** A string is 1% flat in frequency. Since f ∝ √T, tension must rise by about 2% (1.01² = 1.0201). Small peg turns, big tension changes: tuning is a stiff control, and temperature or humidity moving the wood by fractions of a millimetre detunes audibly. Conversely, a string that has stretched and gone flat has lost tension, not length in any important amount.

Beats connect here: two strings at 110 and 112 Hz produce 2 beats per second (wave-superposition). Tuners exploit this — tune until beats vanish. A piano tuner deliberately leaves slight beats in octaves (stretch tuning) because stiff real strings have harmonics slightly sharp of exact integer multiples (inharmonicity), so matching fundamentals exactly makes harmonics clash. Real strings are not perfectly flexible; bending stiffness adds a small extra restoring force that grows with mode number. The ideal formula is the baseline; inharmonicity is the measured correction.

Energy and decay: each mode decays at its own rate, higher harmonics usually faster (more air and internal loss per cycle), so a plucked note mellows as it dies — bright attack, warm sustain. The soundboard's job is impedance matching: a bare string moves little air (thin, small area) and would be nearly silent; the bridge drives a large wooden plate that radiates efficiently, at the price of draining the string's energy faster. Loudness versus sustain is that trade-off, and a solid-body electric guitar chooses sustain and lets an amplifier supply the loudness.

## Real strings: stiffness, damping, and coupling

The ideal string is perfectly flexible; real strings resist bending, and that stiffness raises higher harmonics progressively sharp of exact integer multiples — inharmonicity, worst for short, thick strings. Piano tuners stretch octaves to match the sharp harmonics the ear actually compares, and the effect is measurable: a low piano string's tenth harmonic can sit tens of cents sharp. Damping is also mode-dependent: internal friction, air drag, and energy leakage through the bridge drain high harmonics fastest, which is why the spectrum mellows over a note's life (Topic 7). Coupling matters too: strings sharing a soundboard exchange energy, so undamped neighbouring strings ring sympathetically — the halo around a piano chord with the pedal down, and the reason a guitar's open strings colour fretted notes. None of this invalidates f_n = (n/2L)√(T/µ); it defines the formula's jurisdiction. Use it for pitch, tension, and design; add stiffness, damping, and coupling when the question is about tuning precision, decay, or tone. Knowing which corrections a question needs is most of applied physics.

## Exercises — calculation

1. String L = 0.60 m, T = 80 N, µ = 0.0020 kg/m. v_string and f₁, f₂, f₃?
2. The string of Exercise 1 is fingered to L = 0.40 m. New f₁? Interval ratio versus open?
3. A violin A string: L = 0.33 m, f₁ = 440 Hz, µ = 0.00060 kg/m. Tension?
4. How much must tension increase, in percent, to raise pitch by a semitone (5.95%)? By an octave?
5. A bass string must reach f₁ = 41 Hz (E1) with L = 0.86 m and T = 90 N. Required µ? Compare with Exercise 1's µ and explain winding.
6. Two strings sound 196 Hz and 199 Hz together. Beat frequency and period? One is then tightened until beats slow to 1 Hz: its new frequency (two possibilities)?
7. Plucking at L/4 from one end suppresses which harmonics? (Modes with a node at the pluck point cannot be excited.)
8. A piano string L = 1.20 m, f₁ = 110 Hz. If a shorter piano uses L = 0.90 m for the same note at the same tension, what µ ratio is needed?

## Solutions

1. v = √(80/0.0020) = √40,000 = 200 m/s. f₁ = 200/(2 × 0.60) = 167 Hz; f₂ = 333 Hz; f₃ = 500 Hz.
2. f₁ = 200/(0.80) = 250 Hz. Ratio 250/167 = 1.50, a perfect fifth.
3. v = 2Lf = 2 × 0.33 × 440 = 290 m/s. T = µv² = 0.00060 × 84,300 ≈ 51 N.
4. Semitone: T factor 1.0595² = 1.122, +12.2%. Octave: f ×2 needs T ×4, +300% — strings snap long before.
5. v = 2Lf = 2 × 0.86 × 41 = 70.5 m/s. µ = T/v² = 90/4970 = 0.0181 kg/m, nine times Exercise 1's µ. A solid string that heavy would be stiff and inharmonic; winding adds mass around a flexible core.
6. Beats at 3 Hz, period 0.33 s. Slowing to 1 Hz means the tightened string reached 198 Hz (approaching 199 from below, if it was the 196) — or overshot to 200 Hz. Direction of change disambiguates.
7. Modes with node at L/4: n = 4, 8, 12, ... (multiples of 4). Those harmonics are absent; the tone loses that component of brightness.
8. f fixed, T fixed: f ∝ 1/(L√µ), so µ ∝ 1/L². Ratio µ_short/µ_long = (1.20/0.90)² = 1.78. Shorter pianos need much heavier bass strings, hence their muddier bass (more inharmonicity).

## Exercises — essay

1. Explain to a shopkeeper why guitar frets crowd together toward the body and why the 12th fret is at the midpoint, using ratios rather than differences.
2. "Thicker strings are louder because they are heavier." Untangle what µ, T, and the soundboard each contribute to pitch, loudness, and sustain.
3. A guitarist plucks near the bridge for a bright sound and over the soundhole for a mellow one, same note. Explain with mode nodes, and predict the effect of plucking exactly at the midpoint.

## Summary

v_string = √(T/µ); f_n = (n/2L)√(T/µ), all harmonics. Length, tension, and mass density are the three pitch controls, acting as 1/L, √T, 1/√µ. Pluck position filters harmonics; beats and inharmonicity are the practical tuning corrections.

**What you can now do:** size string tension/length/density for a target pitch, compute fret positions, predict suppressed harmonics from pluck position, and use beats quantitatively.

**Forward:** Topic 6 moves the source or listener: the Doppler effect, where motion shifts received frequency — and where sound, unlike light, has a medium that makes source-motion and observer-motion different.
