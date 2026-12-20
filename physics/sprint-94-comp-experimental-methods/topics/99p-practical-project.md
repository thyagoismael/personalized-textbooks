# Practical Project — PHYS-094 Characterising a Temperature Sensor

Optional, for interest only: not an assignment, not evaluated or graded, does not unlock the next sprint, not fed back unless you discuss it.

## Goal

Calibrate a low-voltage temperature sensor against reference points, measure its sensitivity, offset, noise, resolution, and response time, and write an uncertainty budget for a temperature measurement made with it. The project exercises Topics 1, 2, 3, 5, and 8 with battery-powered equipment only.

## Physics used

Sensitivity is output change per kelvin; offset is output at a reference temperature. Noise-equivalent temperature is output noise divided by sensitivity. A first-order sensor approaches a step exponentially with time constant τ, reaching about 63 percent in one τ. Averaging N independent readings reduces random noise by √N. Calibration against known temperatures converts output to temperature and exposes nonlinearity and drift.

## Materials

Battery-powered digital multimeter or battery-powered data logger; a low-voltage temperature sensor module or thermistor with a battery supply of at most 9 V; a reference thermometer; containers of water at several temperatures, including a stirred ice-and-water mixture; a notebook or spreadsheet. No mains-powered equipment is needed or permitted for this project.

## Estimated cost and time

Low cost if a multimeter is already available; otherwise the cost of a basic battery-powered meter and sensor. About 2 hours, including calibration and analysis.

## Safety limits

Battery power only, at most 9 V; do not connect any part of the circuit to mains electricity, mains-powered chargers, or a computer connected to mains power while handling the sensor in water. Keep batteries and electronics dry; only the sealed sensor probe enters water. Use warm water below 60 °C to avoid scalding; no boiling water, no heating elements, no glass thermometers containing mercury. Stop if any battery or component becomes hot, swollen, or damaged, and dispose of damaged batteries through an appropriate collection route.

## Procedure

1. Record the sensor output in a stirred ice-and-water mixture, taken as 0 °C, waiting for a stable reading. Record at least 30 readings at regular intervals to estimate noise.
2. Repeat in water baths at roughly 10 °C intervals up to about 50 °C, measuring bath temperature with the reference thermometer, stirring gently, and waiting for stability at each point. Record mean output and scatter at each temperature.
3. Plot output against reference temperature. Fit a straight line; report sensitivity, offset, and residuals. Note any systematic curvature.
4. From the scatter at fixed temperature, compute noise-equivalent temperature for a single reading and for the average of 30 readings.
5. Move the sensor rapidly between two baths differing by about 20 K and record output against time. Estimate the time constant τ from the time to complete about 63 percent of the total change, and compare heating and cooling.
6. Repeat the ice-point measurement at the end. Any change is drift over the session; include it in the uncertainty budget.
7. Write the budget: calibration residuals, reference thermometer uncertainty, noise, drift, and bath uniformity. State the total uncertainty of a single temperature measurement near room temperature.

## Observe and record

Sensitivity and offset with units; residuals from linearity; noise and its reduction under averaging; response time in both directions; drift between first and last ice-point readings.

## Expected results

A roughly linear calibration over the range, with residuals revealing the sensor's true accuracy. Single-reading resolution set by noise divided by sensitivity, improving as √N under averaging until drift dominates. Response time of seconds to tens of seconds depending on probe mass and stirring, usually faster in stirred liquid than in air.

## Troubleshooting

Readings wandering with bath temperature stable: check stirring, probe immersion depth, and electrical connections before blaming the sensor. Large offset drift: check battery voltage. Slow response: the probe sheath, not the sensing element, may dominate; compare stirred and still water. Curved residuals: fit a quadratic and report the improvement honestly rather than forcing a line.

## Harder variation

Repeat the noise measurement with the sensor in air and in water, and with different averaging counts, to find where averaging stops helping because drift takes over. Compare the measured noise floor with the thermal-noise estimate for the sensor resistance and measurement bandwidth, and account for any large discrepancy.
