# Practical Project — PHYS-048 Shake Generator That Lights an LED

This project is optional, for interest and embodiment only. It is not an assignment, is not evaluated or graded, does not unlock the next sprint, and is not fed back unless you voluntarily discuss it.

## Goal

Build a shake generator — a magnet sliding inside a coil, wired to LEDs — and measure how induced EMF depends on turns and shaking speed, verifying Faraday's law. This is the same physics as every generator and hydroelectric turbine in Brazil; only the prime mover changes, here your arm.

## Physics used

Faraday's law: EMF = −N dΦ ÷ dt, with flux Φ = B A cos θ through one turn. The sliding magnet changes Φ rapidly, so EMF spikes each pass and reverses with direction; the output is alternating, which is why two opposed LEDs flash alternately. Lenz's law: induced current opposes the change, so a connected load brakes the magnet as it crosses the coil. That extra effort is your mechanical work becoming electrical energy. Generators, motional EMF, inductance, and transformers are this same flux rule in different geometry.

## Materials

- Enamelled copper wire, 0.3–0.6 mm, 20–40 m (scavenged or R$ 10–20)
- Strong cylindrical or bar magnet sliding freely in a tube; neodymium best (R$ 10–25)
- Cardboard or PVC tube slightly wider than the magnet, 15–25 cm (scrap, R$ 0–5)
- Two LEDs, different colours, plus a spare (R$ 1–3 each)
- Multimeter with AC voltage range, tape, foam or cork end caps

## Estimated cost and time

R$ 5–35, dominated by the magnet if bought. About 60 minutes to build, 30 to measure.

## Safety limits

Output is only a few volts and must stay that way: never connect the coil to live mains, a wall socket, or any mains transformer primary. Strong magnets pinch skin at tube ends and can shatter against steel; pad end caps with foam and keep fingers off the openings while shaking. The opposed LED pair protects each LED from reverse voltage. Keep the magnet away from bank cards and phone compass.

## Steps

1. Cap one tube end with foam. Mark a winding zone about 4 cm long at the centre.
2. Wind 500 turns neatly there, counting in groups of 50. Tape the winding and leave 20 cm tails; scrape their enamel.
3. Connect the LEDs in parallel but opposite polarity, then connect that pair across the coil.
4. Insert the magnet, cap the tube, and shake along its axis so the magnet shoots through the coil. Note which colour flashes on which stroke.
5. Swap LEDs for the multimeter on AC volts. Shake at a counted steady rate, say 2 cycles per second by phone metronome, and record typical readings. Repeat at 3 cycles per second.
6. Reconnect LEDs and compare brightness at both rates. Add a second 500 turns in series aiding and repeat voltage and brightness at the same shake rate.
7. Feel Lenz braking: shake with coil open, then LED-loaded, then shorted by a plain wire, comparing effort and magnet speed.

## What to observe and record

Record turns, shake frequency, AC readings, which LED flashes per stroke, brightness ranking, and felt braking in open, loaded, and shorted states. A cheap multimeter averages and samples slowly, so it under-reads short pulses; treat readings as comparisons at equal shake rate, not true peaks.

## Expected results

A neodymium magnet gives B ≈ 0.2–0.5 T over a tube area near 3 × 10⁻⁴ m², so flux per turn changes by about 1 × 10⁻⁴ Wb in roughly 0.02 s. Then dΦ ÷ dt ≈ 5 × 10⁻³ Wb/s per turn, and 500 turns give EMF peaks around 2–3 V — above the roughly 2 V an LED needs, so flashes should show clearly in a dim room. Doubling to 1000 turns roughly doubles peak voltage but also coil resistance, so brightness rises less than twofold. Faster shaking raises voltage and flash rate together. Short-circuit gives strongest braking, open circuit none: Lenz's law in your hand.

## Troubleshooting

No light: enamel on tails, both LEDs facing the same way, magnet too weak, tube too wide so flux change is small, or shaking across the axis so the magnet never crosses the coil. Dim: add turns, stronger magnet, narrower tube, faster shaking; red LEDs light at lower voltage than white or blue, so test red first. One colour only: the other LED is wrongly oriented or dead. Magnet sticks: bent tube or magnet flipping sideways; use a longer magnet or narrower tube. Near-zero meter reading: you are on DC range; output is AC.

## Harder variation

Add a four-diode bridge rectifier and a capacitor of 470 μF or more. Shake for one minute, measure stored voltage, compute energy ½ C V², then discharge through an LED and time the glow, comparing energy per shake with effort. Or mount the coil beside a bicycle wheel with spoke magnets — still strictly low-voltage, off any mains — and measure EMF against wheel speed, reproducing a hub dynamo and, at scale, a power station.
