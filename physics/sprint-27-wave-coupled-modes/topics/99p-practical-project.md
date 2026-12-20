# Practical Project — PHYS-027 Coupled Pendulums: Normal Modes and Energy Beats

This project is optional and exists only for interest and embodiment. It is not an assignment, it is not evaluated or graded, it does not unlock the next sprint, and nothing from it is fed back into later material unless you voluntarily choose to discuss it.

## Goal

Build two identical pendulums coupled by a weak spring, excite each normal mode cleanly, then watch energy beat between them when only one is displaced. This is the mechanical picture behind coupled circuits, molecular vibrations, and mode splitting in optics, visible on a tabletop. Few exhibits explain themselves as clearly as one pendulum stopping dead while its twin takes over.

## Physics used

Two identical pendulums of length L, natural frequency ω0 = √(g/L), coupled by a spring of stiffness k attached at distance a below the pivots, have two normal modes. In the symmetric mode both swing together, the spring never stretches, and frequency stays ω0. In the antisymmetric mode they swing in opposition, the spring stretches maximally, and frequency rises to about √(ω0² + 2ka²/(mL²)). Displacing one pendulum excites both modes equally; superposition gives beats, energy transferring completely after time π/(ω_antisym − ω_sym), then returning. Detuning the lengths spoils complete transfer, which is why real coupled systems must be tuned.

## Materials

- Two identical bobs of 100–200 g: matching nuts, washers, or filled bottles (R$5–15)
- String or fishing line, two 0.50 m lengths; rigid support bar clamped across chairs or a shelf (R$0–10)
- Weak coupling spring or elastic cord, 10–20 cm, stretching visibly under a few newtons (R$3–10)
- Small clamps, tape, or hooks to attach the spring at equal heights
- Ruler, tape measure, stopwatch, phone slow-motion video
- Optional third identical pendulum and spring for the extension

## Estimated cost and time

About R$10–35, less if bobs and support come from the shop. Allow 40 minutes to build and tune, 40 minutes for mode and beat measurements, and 20 minutes for the detuning test.

## Safety limits

Mechanical only: no electricity in the build and no live mains. Clamp the support bar so it cannot slide or topple, keep bobs below head height, and keep the swing plane clear of phone and bystanders. Attach the spring securely so it cannot snap toward an eye, stretch elastic gently after inspecting for cracks, and use eye protection if you cut or drill anything.

## Steps

1. Hang both pendulums 20–30 cm apart, lengths matched within 2 mm from pivot to bob centre. Swing each alone, spring detached, and confirm periods match within about 1% over 20 oscillations. Adjust until they do; this tuning is the whole game.
2. Attach the spring between the strings at equal height, about two thirds down, just taut at rest without pulling bobs inward.
3. Symmetric mode: displace both bobs equally, same direction, about 10°, release together, time 20 oscillations, and confirm spring length barely changes.
4. Antisymmetric mode: displace equally in opposite directions and release. Time 20 oscillations; period should be shorter and the spring should stretch visibly.
5. Displace only one bob about 15°, hold the other at rest, release both together. Watch the first amplitude shrink to near zero as the second grows, then energy return. Time the full beat cycle over as many returns as friction allows.
6. Check beat period against 1/(f_antisym − f_sym) from your mode frequencies. Then lengthen one pendulum by 2 cm and repeat step 5, observing incomplete transfer.

## What to observe and record

Record lengths, masses, spring attachment height, and all timings. Record mode frequencies, beat period, and how completely the first pendulum stops at maximum transfer. Note how many beat cycles stay visible before friction blurs the pattern. For the detuned case, record residual amplitude at minimum as a fraction of the start.

## Expected results

For L = 0.50 m, the symmetric mode has period near 1.42 s, f ≈ 0.70 Hz. With a soft spring, antisymmetric frequency runs 5–15% higher, roughly 0.75–0.80 Hz, giving beat period about 10–20 s and first complete transfer at half that, 5–10 s after release. Measured beat period should match 1/(Δf) within about 10%. Detuning by 2 cm, about 4%, should make transfer visibly incomplete: the first pendulum keeps perhaps a third or more of its amplitude at minimum, and beating quickens.

## Troubleshooting

Incomplete transfer when supposedly tuned means mismatched lengths or an asymmetric spring pull; re-measure lengths under load and centre the spring. Impure modes mean unequal releases; set both bobs against a straight edge before letting go. Beating too fast to follow calls for weaker coupling: softer spring, or attach it nearer the pivots. Out-of-plane twisting means pivots and bobs are not aligned in one vertical plane.

## Harder variation

Add a third identical pendulum coupled to its neighbours and hunt its three normal modes, predicting the frequency pattern before measuring. Or simulate the system in Python with detuning and damping, fitting your measured beat envelope to extract coupling strength and Q from a single run.
