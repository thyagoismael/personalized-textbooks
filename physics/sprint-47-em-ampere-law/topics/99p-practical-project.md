# Practical Project — PHYS-047 Solenoid Electromagnet and Ampère's Law

This project is optional, for interest and embodiment only. It is not an assignment, is not evaluated or graded, does not unlock the next sprint, and is not fed back unless you voluntarily discuss it.

## Goal

Wind a solenoid on an iron bolt, power it from batteries, and measure the field near its pole with your phone magnetometer plus the mass it can lift. Then test Ampère's law: field inside a long solenoid, B ≈ μ₀ n I, depends on turns per metre and current, not diameter. This is electromagnet design, as in relays and electric locks.

## Physics used

Ampère's law, ∫ B · dl = μ₀ I enclosed, applied to a loop through a long solenoid gives B = μ₀ n I inside and near zero outside, where n = N ÷ L. An iron core multiplies the field by the relative permeability, often hundreds of times, until saturation near 1–1.5 T. Lift force on a flat plate against a pole is roughly F ≈ B² A ÷ (2 μ₀), so doubling current can quadruple pull until saturation or heating intervenes. A single straight wire instead gives B = μ₀ I ÷ (2 π r), falling as 1 ÷ r.

## Materials

- Enamelled copper wire, 0.4–0.8 mm, 10–20 m (scavenged from a dead motor, or R$ 10–20)
- Large iron bolt or nail, 8–12 cm, plus washers or a flat steel plate to lift (shop scrap, R$ 0–5)
- 2–4 AA cells or a 6 V lantern battery; never a mains supply
- Multimeter, tape, string, kitchen scale or known masses
- Phone with a magnetometer app showing field in μT

## Estimated cost and time

R$ 0–25 depending on scavenging. About 60–90 minutes, mostly neat winding, which is itself the skill.

## Safety limits

Low-voltage battery only, absolutely no live mains. A short solenoid draws several amperes, so energise for a few seconds per measurement and stop if insulation smells or softens. Disconnecting induces a voltage spike that can spark; pull the lead away from your body and do not hold both bare ends. Keep the energised magnet from bank cards and watches. Pinch risk: washers snap in fast, so keep fingertips clear of the pole face.

## Steps

1. Insulate the bolt shaft with tape or a cardboard sleeve so enamel cannot short on sharp threads.
2. Wind 200 turns in neat layers over about 8 cm, counting in groups of 50, leaving 15 cm tails. Compute n = 200 ÷ 0.08 = 2500 turns per metre.
3. Connect to 3 V through the multimeter on its 10 A range. Record current I and predict B = μ₀ n I before measuring anything.
4. Hold the phone 2 cm from the pole, fixed position and orientation. Record field off, then on, and subtract to remove Earth's 25–50 μT. Repeat at 1.5 V and 4.5 V if cells allow.
5. Hang washers from the pole and add mass until it drops. Record maximum lifted mass at each voltage, energising only briefly.
6. Add another 200 turns over the same length and repeat. Resistance rose too, so current fell; the honest comparison is n I, not voltage alone.
7. Optional: run 2–3 A through one straight wire and record phone field at 1, 2, and 4 cm.

## What to observe and record

For each configuration record N, length, n, voltage, current, predicted μ₀ n I, measured field change at fixed distance, and maximum lifted mass. Note coil warmth and current drift as it heats. Keep phone position identical throughout; a magnetometer reads a vector, and rotating the phone changes readings as much as changing current.

## Expected results

With n = 2500 m⁻¹ and I = 1 A, air-core prediction is B = 4π × 10⁻⁷ × 2500 ≈ 3.1 mT inside, about 60 times Earth's field. The iron core should push pole field far higher, typically tens of millitesla at the face, lifting roughly 0.2–2 kg depending on bolt size, contact flatness, and current. Doubling n I should about double field and up to quadruple lift, until saturation or battery sag flattens gains. Current will fall within seconds as copper warms and battery voltage sags; that drift is real physics. The straight wire at 3 A gives about 60 μT at 1 cm, 30 μT at 2 cm, 15 μT at 4 cm.

## Troubleshooting

Weak lift: rusty, painted, or curved contact face, too few ampere-turns, or a stainless bolt with low permeability — test with a fridge magnet first. Current far below expectation: enamel left on tails, or battery collapsing under load; measure voltage while connected. Phone readings jump: too close and saturating the sensor, or steel table distorting the field; use wood and more distance. Coil too hot: stop, cool, shorten energised time.

## Harder variation

Wind two solenoids with the same n I but different diameters, on a thin nail and a fat bolt, and compare pole field and lift per unit pole area. Then swap core materials — iron, aluminium, wood, ferrite from a radio — at fixed current and rank them by lift, tying the ranking to magnetisation and permeability.
