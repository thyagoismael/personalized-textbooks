# Practical Project — PHYS-085 Diode and Transistor Bench Measurements

Optional, for interest only: not an assignment, not evaluated or graded, does not unlock the next sprint, not fed back unless you discuss it.

## Goal

Measure a real diode's exponential current–voltage curve, an LED's forward voltage, and a bipolar transistor's current gain and switching action, using only batteries and current-limiting resistors, and compare each result with the equations of Topics 5 and 6.

## Physics used

Diode: I = I_S[exp(V/(nV_T)) − 1], V_T ≈ 25.85 mV at 300 K, current decade per about 60 mV for n = 1. LED forward voltage near E_g/e. Transistor: I_C = βI_B in active mode, saturation when driven hard, V_{CE(sat)} a few tenths of a volt.

## Materials

Breadboard, jumpers; 3 AA cells (about 4.5 V) or 9 V battery; multimeter; silicon diode (1N4148 type); red LED; small NPN transistor (2N3904/BC547 type); resistors 220 Ω to 220 kΩ (quarter-watt or better); notebook or spreadsheet.

## Estimated cost and time

Under about $15 for all parts; 1–2 hours.

## Safety limits

Battery power only: no mains, no adapters, no household wiring. Every circuit includes a series resistor limiting current even if the device is shorted or reversed. Limits: diode at most 10 mA, LED at most 15 mA, collector at most 50 mA, base at most 2 mA. On 4.5 V, 470 Ω limits any short to under 10 mA; never connect a junction directly across the battery. Resistor heating stays under 50 mW. Check polarity before power; if anything warms, disconnect and find the error. Never short the battery.

## Procedure

1. Diode curve: connect battery positive through a resistor R to the diode anode, cathode to battery negative. For R = 100 kΩ, 10 kΩ, 1 kΩ, and 470 Ω in turn, measure diode voltage V and resistor voltage V_R; current is I = V_R/R. With 4.5 V and R = 470 Ω, diode current is about (4.5 − 0.7)/470 ≈ 8 mA, within the 10 mA limit; if a 9 V battery is used instead, make the smallest resistor 1 kΩ, giving about 8 mA. Record V and I for each resistor; add intermediate values with the potentiometer in series if available, keeping total series resistance at least 470 Ω on 4.5 V (1 kΩ on 9 V).
2. Plot ln(I) against V, or I on a logarithmic axis. Fit a straight line to the middle points: slope gives 1/(nV_T), intercept gives I_S. Note where the curve bends at high current (series resistance) and at low current (recombination, n approaching 2, or meter limits).
3. Reverse the diode with R = 10 kΩ in series and measure voltage across R. Confirm reverse current is below your meter's resolution or in the nanoampere range; do not apply more than the battery voltage in reverse.
4. LED: connect the LED with a 330 Ω series resistor (current roughly (4.5 − 2)/330 ≈ 7.6 mA). Measure LED voltage and current. Try 1 kΩ and 220 Ω (the smallest value here, giving about 11 mA, within the 15 mA limit; on a 9 V battery use 470 Ω as the smallest, giving about 15 mA) and record how little LED voltage changes while current and brightness change severalfold.
5. Transistor gain: emitter to battery negative; collector through 330 Ω to battery positive (maximum collector current about 13 mA); base through 100 kΩ to battery positive (base current about (4.5 − 0.7)/100 kΩ ≈ 38 μA). Measure V_{BE}, voltage across the collector resistor (hence I_C), and compute β = I_C/I_B, estimating I_B from the base resistor voltage. Repeat with 47 kΩ and 220 kΩ base resistors if available.
6. Transistor switch: replace the collector resistor with the LED plus 330 Ω resistor. Drive the base through 10 kΩ (I_B ≈ 0.38 mA). Measure V_{CE} with base driven and with base disconnected. Confirm the LED switches fully on and off and V_{CE(sat)} is a few tenths of a volt.

## Observe and record

Diode V–I table and semi-log plot, fitted n and I_S; LED voltage at several currents; transistor β at several collector currents; V_{BE} and V_{CE(sat)}; any heating, unexpected voltages, or meter-resolution limits.

## Expected results

Silicon diode: about 0.55–0.75 V across the measured current range, roughly a decade of current per 60–80 mV. Red LED: about 1.8–2.2 V, weakly dependent on current. Transistor: V_{BE} about 0.65–0.75 V, β typically 100–300 for small-signal types, varying with I_C; saturated V_{CE} below about 0.3 V with the LED fully lit, and LED off with leakage invisible when base drive is removed.

## Troubleshooting

No current: check polarity (LED longer lead usually anode), breadboard rows, battery voltage. Excess current: resistor omitted or wrong; disconnect. Implausible β: leads swapped (pinouts vary; check datasheet) or V_{BE} not subtracted. Curved diode plot at extremes is expected; fit the middle decades.

## Harder variation

Reverse-bias the LED through 100 kΩ, illuminate it, and measure photocurrent; or warm the diode with fingers at fixed current and estimate the roughly −2 mV/K coefficient. Keep the battery-only and current limits.
