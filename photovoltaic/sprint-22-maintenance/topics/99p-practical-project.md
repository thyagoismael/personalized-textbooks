# Practical Project — PV-022 Soiling and Inspection Log for a Small Ground-Level Panel

Optional, for interest only: not an assignment, not evaluated or graded, does not unlock the next sprint, not fed back unless you discuss it.

## Goal

Measure soiling loss and practise structured inspection on a small ground-level panel (or, if none is available, a glass sample and a light meter/phone lux app as a transmission proxy), producing a dated log that quantifies accumulation rate and cleaning recovery.

## Physics used

Soiling loss % = 1 − output_dirty/output_clean at similar irradiance; average loss over an accumulation period ≈ half the end loss if accumulation is linear; recovered energy is the triangle of restoration decaying as soiling returns; performance ratio normalises output by irradiation where measurable. A small panel's short-circuit current is roughly proportional to irradiance and transmission, which is what makes the comparison work.

## Materials

Small panel (roughly 5–50 W) on a ground-level stand, or a clean glass sheet plus lux meter; multimeter for the small panel only; soft brush, water, notebook/spreadsheet, camera/phone for dated photographs.

## Estimated cost and time

R$ 0–150 if a small panel must be bought (generic teaching range; borrow if possible); 30 minutes setup, then 10 minutes per measurement session over 2–4 weeks.

## Safety limits

LOW-VOLTAGE ONLY: small panel at ground level, open-circuit voltage below about 25 V, no roof work, no mains, no opening sealed equipment, no string measurements. Treat even a small panel as a live source in sun: avoid shorting it except momentarily through the meter's current range as the meter manual allows, keep connections dry, and stop if the panel is cracked or cables are damaged. This project never involves a rooftop array or household wiring.

## Procedure

1. Baseline: clean the panel, photograph it, and on a clear day record short-circuit current (or lux behind glass) at several times, noting time, sky condition, and panel temperature by touch category (cool/warm/hot). Repeat after re-cleaning to estimate measurement repeatability.
2. Exposure: leave the panel outdoors at a fixed tilt, uncleaned, for 2–4 weeks. Photograph weekly from the same viewpoint; note rain, dust events, and fouling pattern.
3. Paired measurement: on a clear day, measure dirty output, then clean half the panel (or clean fully after dirty measurement) and re-measure within minutes under the same sky. Compute soiling loss %. Repeat the pair on another day if possible.
4. Inspection log: complete a written checklist — glass, frame, cable, connector, stand, shading, fouling pattern — with dated photographs, as in Topic 3.
5. Economics: scale the measured loss to a hypothetical 6 kWp system yielding 800 kWh/month at R$ 0.85/kWh effective value. Compute monthly loss value and cleaning break-even using the triangle model with your measured accumulation period.

## Observe and record

Baseline and dirty measurements with sky conditions, soiling loss %, accumulation period, rain events, inspection checklist and photographs, and the scaled break-even calculation. Note measurement uncertainty from repeatability.

## Expected results

Measurable loss after weeks outdoors, larger after dry dusty periods and partly reset by rain; uneven fouling visible in photographs; break-even cleaning cost for the hypothetical rooftop system modest enough to explain infrequent residential cleaning in rainy climates.

## Troubleshooting

Readings jump between measurements: clouds or changing sun angle — measure dirty/clean pairs within minutes and repeat. Current near zero: check meter range, lead sockets, and shading. Loss near zero after rain: rain cleaned the panel; extend exposure or record rain as the cleaning event it is.

## Harder variation

Run two panels or glass samples side by side, one cleaned weekly and one never, and plot cumulative transmission difference over a month. Fit an accumulation rate (%/week) and predict the cleaning interval that maximises recovered value at a stated cleaning cost.
