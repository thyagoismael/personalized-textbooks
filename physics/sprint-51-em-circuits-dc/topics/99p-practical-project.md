# Practical Project — PHYS-051 Map a Real Battery and Build an LED Lamp

This project is optional, for interest and embodiment only. It is not an assignment, is not evaluated or graded, does not unlock the next sprint, and is not fed back unless you voluntarily discuss it.

## Goal

Characterise a real battery — EMF and internal resistance — by loading it with known resistors, verify Kirchhoff's rules and series-parallel combinations, then design an LED lamp running at a chosen current. Every torch and emergency lamp starts with this calculation.

## Physics used

Ohm's law V = I R, power P = V I = I² R, and a real battery as ideal EMF E in series with internal resistance r, giving terminal voltage V = E − I r. Kirchhoff's junction rule conserves charge; the loop rule conserves energy. Series resistances add; parallel reciprocals add. An LED is not ohmic: it holds roughly constant voltage, about 2 V red and 3 V white, so a series resistor sets current, R = (E − V LED) ÷ I target. RC charging follows an exponential with time constant τ = R C.

## Materials

- Cheap multimeter (R$ 30–60 if buying, worth it for all future electrical work)
- AA cells, fresh and one tired, plus holder (R$ 5–15)
- Resistors 10 Ω to 10 kΩ, at least 100 Ω, 220 Ω, 470 Ω, 1 kΩ (R$ 5–10 kit)
- Red and white LEDs (R$ 1–3 each), wire, tape or breadboard, notebook
- Optional 470–1000 μF capacitor for RC timing (R$ 2–5)

## Estimated cost and time

R$ 10–30 assuming a meter is available. About 75–105 minutes for measurements plus lamp build.

## Safety limits

Low-voltage battery only, 1.5–6 V, absolutely no live mains, no opening wall adapters, no measuring household sockets; household safety stays theory until proper training such as NR-10. Compute P = I² R before connecting small resistors to low resistances; above about 0.25 W they overheat. Never short a battery to measure current — always include a load. Mind electrolytic capacitor polarity; reversed, it can vent. Design LEDs for 10–20 mA; above roughly 30 mA they die quickly.

## Steps

1. Measure open-circuit voltage of a fresh AA cell; this approximates E. Repeat for the tired cell.
2. Load with 100 Ω, measure terminal voltage V, compute I = V ÷ R. Repeat with 47 Ω, 22 Ω, and 10 Ω if power ratings allow, connections brief.
3. Plot V against I: intercept is E, slope magnitude is r. Repeat for the tired cell.
4. Verify series and parallel: measure two resistors, predict combinations, measure them. Build a two-branch parallel circuit and check branch currents sum to total, and loop voltages sum to zero.
5. Design the lamp: two AA cells, E ≈ 3 V, red LED at 2 V, target 15 mA gives R = (3.0 − 2.0) ÷ 0.015 ≈ 67 Ω. Pick 68 Ω or 100 Ω; predict current, resistor power, and life from nominal 2000 mAh.
6. Build it; measure LED voltage, resistor voltage, and current against predictions. Adjust R if current is far off.
7. Optional RC check: charge 1000 μF through 10 kΩ from 3 V, timing the rise; τ ≈ 10 s, reaching 63 percent of final voltage near t = τ.

## What to observe and record

Record E, each load, V, I, fitted r for both cells, series-parallel predictions against measurements, Kirchhoff sums with residuals, and lamp design against measured values. Note resistor heating and brightness against current.

## Expected results

A fresh AA shows E ≈ 1.55–1.6 V and r ≈ 0.1–0.3 Ω, so a 10 Ω load at about 0.15 A drops terminal voltage only a few hundredths of a volt; small loads are needed to see the slope. A tired cell may read 1.3 V open-circuit yet show r of 1 Ω or more, collapsing under load — open-circuit voltage alone lies about battery health. Series and parallel predictions should match within about 5 percent tolerance. The lamp at 15 mA runs roughly 2000 ÷ 15 ≈ 130 hours in theory, realistically 60–100 hours of useful light, dissipating about 15 mW in the resistor and 30 mW in the LED. RC voltage should reach about 1.9 V near 10 s.

## Troubleshooting

Voltage collapses under load: wiring short or dead cell; disconnect and check continuity unpowered. Current reads zero but LED lit: leads in voltage sockets or blown meter fuse — check the manual before blaming the circuit. LED dark: polarity reversed (longer leg is anode), resistor too large, or LED killed by an earlier unprotected test. Absurd r: V and I taken at different battery states; repeat in one quick sequence. Resistor too hot: rating exceeded; use larger value or wattage.

## Harder variation

Build a two-LED parallel lamp with a resistor per LED, then share one resistor between both and watch unequal brightness and current hogging — why real designs avoid shared ballast. Add a potentiometer dimmer, measure efficiency as LED power over battery power across settings, and compare resistive dimming with pulse-width modulation, which the same parts can demonstrate against a phone flashlight app as timing reference.
