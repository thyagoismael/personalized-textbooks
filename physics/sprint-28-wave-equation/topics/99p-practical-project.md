# Practical Project — PHYS-028 Measuring Wave Speed on a Stretched Cord

This project is optional interest and embodiment only. It is not an assignment, is not evaluated or graded, does not unlock the next sprint, and is not fed back into your course unless you voluntarily discuss it.

## Goal

Build a simple stretched-cord rig, send pulses and standing waves along it, and test whether the measured wave speed matches v = √(T/μ), where T is tension and μ is mass per unit length.

## Physics used

Travelling waves carry a disturbance at speed v = fλ. On a string, v = √(T/μ). Fixed ends reflect pulses inverted, and only wavelengths fitting an integer number of half-wavelengths survive as standing waves, giving harmonics fₙ = n·v/(2L). Changing tension changes speed and pitch; changing length changes pitch but not speed.

## Materials

- Nylon clothesline, fishing line, or elastic cord, about 3 m (R$5–15 at a hardware or variety local store)
- Two chairs, a door frame, or a bed frame as anchors; cloth padding to protect furniture
- Kitchen scale (borrowed is fine) and tape measure or ruler
- Plastic bottle filled with water or sand as a hanging mass, plus a bucket
- Phone with slow-motion video and a free tuner or spectrum app
- Marker, masking tape, notebook

## Estimated cost and time

R$0–20 if you already own a scale and phone. About 60–90 minutes: 15 to set up, 45 to measure, 15 to compare with theory.

## Safety limits

Battery and phone only; no live mains anywhere near the rig, and keep water away from sockets and chargers. Keep tension modest: a snapping cord or falling bottle can sting skin and eyes, so wear glasses or sunglasses, keep your face out of the line of the cord, and never stand under the hanging mass. Pad anchor points so furniture is not damaged. Stop if knots slip or the cord frays.

## Steps

1. Weigh a known length of cord, ideally 2–3 m, and compute μ in kg/m.
2. Tie one end to a fixed anchor. Run the cord horizontally, about 2 m between anchors, and hang the filled bottle over the other end or tie it so its weight sets the tension. Record bottle mass; T = mg with g ≈ 9.8 m/s².
3. Mark the vibrating length L between anchors with tape. Pluck the middle and film in slow motion. Count frames for a pulse to travel to the end and back, or count complete oscillations over a known time to get f.
4. Find the fundamental by plucking gently and reading the tuner app, then touch the midpoint lightly and pluck to excite the second harmonic. Record f₁ and f₂.
5. Compute v two ways: v = 2Lf₁ from the standing wave, and v = √(T/μ) from tension. Compare.
6. Repeat with roughly double the hanging mass, then with a shorter length at the original tension. Keep μ the same throughout.
7. Optionally, send one sharp sideways flick and watch the reflection: at a fixed end the pulse returns inverted.

## What to observe and record

Record L, cord mass and μ, hanging mass, T, f₁, f₂, pulse round-trip time from video frames, and both computed speeds for each configuration. Note where nodes sit for the second harmonic, how quickly amplitude decays, and whether the reflected pulse flips sign.

## Expected results

For nylon cord with μ ≈ 0.010 kg/m and a 2 kg bottle, T ≈ 19.6 N and v = √(19.6/0.010) ≈ 44 m/s. With L = 2.0 m, f₁ = v/(2L) ≈ 11 Hz — too low for most tuner apps, so use lighter line or higher tension: fishing line at μ ≈ 0.001 kg/m under 1 kg gives v ≈ 99 m/s and f₁ ≈ 25 Hz, still low. Shortening to L = 0.50 m raises f₁ to about 50 Hz, which apps read well. Doubling tension should raise v and f₁ by √2 ≈ 1.41, not by 2. Agreement within 10–20% is good; knots, stretch, and anchor flex explain most of the gap.

## Troubleshooting

If the tuner reads double or half the expected frequency, it is locking onto a harmonic; pluck near the middle to favour the fundamental. If the cord sags, tension is uneven and speed varies along it; raise tension or shorten the span. If anchors move, the effective length is longer than measured; brace chairs against a wall. If slow-motion timing is blurry, use a bright background and a contrasting tape flag on the cord.

## Harder variation

Measure wave speed on two different cords at the same tension and test the μ dependence directly. Or hang masses to get four tensions, plot f₁² against T, and check for a straight line through the origin, extracting μ from the slope. A further step: estimate the cord's impedance Z = √(Tμ) and predict how much of a pulse reflects at a join between a light and a heavy cord, then test it.
