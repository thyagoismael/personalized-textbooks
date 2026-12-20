# 4. Standing Waves, Nodes, and Antinodes

Touch a guitar string lightly at its midpoint and pluck: a clear, bell-like tone an octave up sounds, and the midpoint stays still while the two halves vibrate. That still point is a node. Standing waves — patterns that oscillate in place instead of travelling — are what instruments, microwave cavities, and laser resonators actually use. They are not a new kind of wave. They are two travelling waves, equal amplitude, opposite directions, added. Superposition does all the work.

## Adding two opposite waves

Take y₁ = A cos(kx − ωt) travelling right and y₂ = A cos(kx + ωt) travelling left, same A, k, ω. Sum, using cos(P) + cos(Q) = 2 cos((P+Q)/2) cos((P−Q)/2):

$$y = y₁ + y₂ = 2A cos(kx) cos(ωt)$$

The result factorizes: a spatial envelope 2A cos(kx) times a time oscillation cos(ωt). Every point oscillates at frequency ω, in phase or exactly antiphase with its neighbours — no phase progression along x, hence no travelling pattern. Points where cos(kx) = 0 never move: **nodes**, at kx = π/2, 3π/2, …, spaced λ/2 apart. Points where |cos(kx)| = 1 oscillate with maximum amplitude 2A: **antinodes**, also spaced λ/2, offset λ/4 from nodes. Between node and antinode, amplitude grows smoothly as |2A cos(kx)|.

Check energy: at t = 0, cos(ωt) = 1, displacement max, velocity zero everywhere; energy is all potential, stored in slope, concentrated near nodes where slope is steepest. A quarter period later displacement is zero everywhere, velocity max at antinodes; energy is all kinetic. Energy sloshes between slope-near-nodes and motion-at-antinodes, twice per cycle, with no net transport. A pure standing wave carries no average power. That is why a resonant string can store large energy from small input: energy accumulates instead of leaving.

## Phase structure

In a travelling wave phase advances steadily with x. In a standing wave all points between two adjacent nodes move together, same sign; across a node the sign flips. The string looks like a row of segments, each swinging as a unit, neighbours opposite. Photographs of vibrating strings show exactly this: blurred envelopes pinched to zero at nodes. If you touch a node lightly, you remove almost no energy because that point was not moving — the guitarist's harmonic trick. Touch an antinode and the tone dies instantly.

Worked example 1. Standing wave y = 0.040 cos(5.0x) cos(100t) metres. Amplitude envelope max 4.0 cm at antinodes. k = 5.0 rad/m, λ = 1.26 m, node spacing λ/2 = 0.63 m. Nodes where 5x = π/2 + nπ: x = 0.314, 0.942, 1.571 m, … Antinodes at x = 0, 0.628, 1.257 m, … ω = 100 rad/s, f = 15.9 Hz, and underlying travelling waves had v = ω/k = 20 m/s, amplitude 2.0 cm each. Max particle speed at antinode: 0.040 × 100 = 4.0 m/s.

Worked example 2. A string vibrates in a pattern with nodes 0.40 m apart, wave speed on string 160 m/s. λ = 0.80 m, f = v/λ = 200 Hz. If this is the fundamental of a string fixed at both ends, length L = λ/2 = 0.40 m. Node spacing equals L for the fundamental — one segment, nodes only at the ends.

## Unequal amplitudes: partial standing waves

If the leftward wave is weaker, say amplitude rA with r < 1, the sum is a standing wave plus a leftover travelling wave. Minima no longer reach zero; they dip to A(1 − r) while maxima reach A(1 + r). The ratio max/min is the **standing wave ratio**, SWR = (1 + r)/(1 − r), a daily number in radio engineering: SWR = 1 means pure travelling wave, perfect match, no reflection; SWR large means strong reflection and wasted, possibly damaging, power. Topic 6 derives r from impedance mismatch. For now: perfect nodes mean perfect reflection; shallow minima mean partial reflection. Measuring node depth measures reflection without touching the far end.

Numbers: r = 0.5 gives max 1.5A, min 0.5A, SWR = 3. r = 0.9 gives SWR = 19. r = 0 gives SWR = 1. On a string tied to a wall, r ≈ 1 and nodes are deep. On a string ending in a heavy damper, r ≈ 0 and the wave just leaves.

> **Misconception:** "Standing waves are not real waves; nothing moves." Points move plenty — antinodes at 2A — and energy converts between kinetic and potential twice per cycle. What does not move is the envelope and the net energy flow. Also wrong: "nodes are where the two waves cancel permanently, so no energy is there." At maximum displacement, slope and potential energy density peak at nodes. Cancellation of displacement is not absence of energy.

## Standing waves beyond strings

Any confined wave forms standing patterns: sound in an organ pipe (pressure nodes/antinodes, Topic 5), microwaves in an oven cavity (hot spots at antinodes, spacing about half the 12 cm wavelength — hence the rotating turntable), light in a laser cavity (mirrors enforce nodes, selecting wavelengths), water sloshing in a tank (seiche), electrons in an atom in the old Bohr picture (standing de Broglie wave around the nucleus — historically fruitful, superseded by quantum mechanics, but the node idea survives in orbitals). Whenever a wave is trapped between boundaries, expect discrete allowed patterns. That discreteness, from classical strings to quantum states, is one of physics' recurring themes.

Microwave check: oven frequency 2.45 GHz, λ = 12.2 cm in air, antinode spacing 6.1 cm. Food heats unevenly on that scale; turntable and mode stirrer move food through antinodes. In food, wavelength shortens (high permittivity), spacing shrinks further. The physics is Topic 4 with k set by the medium.

## Resonance connection

Drive a string at one end with small sinusoidal force. Response is large only when drive frequency matches a standing-wave pattern that fits the boundaries — resonance, from the damped-driven sprint, now with spatial structure. Off resonance, reflections cancel the input; on resonance they reinforce cycle after cycle until damping losses balance input. Q factor from earlier sprints measures sharpness. A guitar string's long ring, a wine glass singing at one pitch, a bridge deck responding to rhythmic wind: all are standing-wave resonances with different damping.

Worked example 3. String L = 1.0 m, v = 200 m/s, fixed both ends. Patterns that fit: λ = 2L/n, f = nv/(2L) = 100, 200, 300 Hz, … Drive at 150 Hz: no pattern fits, response small. Drive at 200 Hz: second harmonic builds up. Topic 5 derives this properly with boundary conditions; here note the discreteness is already visible.

## Exercises

1. y = 0.020 cos(4.0x) cos(80t). Find node positions (first three, x ≥ 0), antinode amplitude, λ, f, travelling-wave amplitude and speed.
2. Two waves A = 3.0 mm each, opposite directions, λ = 0.60 m. Antinode amplitude? Node spacing?
3. Standing wave minima 1.0 mm, maxima 9.0 mm. Find r and SWR.
4. Nodes 0.25 m apart on a string, v = 120 m/s. Find f.
5. Microwave oven 2.45 GHz. Antinode spacing in air? Why does a turntable help?
6. At what fraction of period is standing-wave energy all kinetic? All potential? Where is potential energy concentrated spatially?
7. A string pattern has 5 nodes including both ends, L = 0.80 m, v = 320 m/s. Which harmonic, what f, what λ?
8. r = 0.20 reflection. SWR? Min/max amplitude ratio?

## Solutions

1. Nodes: 4x = π/2 + nπ, x = 0.393, 1.178, 1.963 m. Antinode amplitude 2.0 cm (envelope max as written). λ = 2π/4 = 1.57 m. f = 80/2π = 12.7 Hz. Travelling amplitude 1.0 cm each, v = 80/4 = 20 m/s.
2. Antinode 6.0 mm. Node spacing λ/2 = 0.30 m.
3. Max/min = 9 = SWR. (1 + r)/(1 − r) = 9 gives r = 0.80. Check: max ∝ 1.8, min ∝ 0.2, ratio 9.
4. λ = 0.50 m, f = 120/0.50 = 240 Hz.
5. λ = 12.2 cm, spacing 6.1 cm. Turntable moves each part of food through antinodes and nodes, averaging heating.
6. All kinetic at t = T/4, 3T/4 (displacement zero). All potential at t = 0, T/2 (velocity zero). Potential concentrated near nodes where slope is max.
7. Nodes including ends = 5 means 4 segments: fourth harmonic, n = 4. λ = 2L/4 = 0.40 m. f = 320/0.40 = 800 Hz.
8. SWR = 1.2/0.8 = 1.5. Min/max = 0.8/1.2 = 0.67.

## Essay prompts

1. Explain standing waves as superposition, not a new phenomenon. Include energy flow: why zero net transport but nonzero stored energy?
2. A guitarist touches the midpoint to get the octave. Explain with nodes, and predict what touching at one-third of the length does.
3. Partial standing waves: how would you measure reflection strength on a cable or string using only node depth? What limits the method?

## Summary

Equal opposite travelling waves sum to y = 2A cos(kx) cos(ωt): nodes every λ/2, antinodes between, energy sloshing in place, no net power flow. Unequal amplitudes give partial standing waves; SWR measures reflection.

What you can now do: extract nodes, antinodes, λ, f from a standing-wave expression; compute SWR from r or from max/min; recognize standing patterns in cavities and pipes.

Forward link: Topic 5 imposes boundary conditions and gets the discrete harmonic series of real strings and pipes (wave-equation).
