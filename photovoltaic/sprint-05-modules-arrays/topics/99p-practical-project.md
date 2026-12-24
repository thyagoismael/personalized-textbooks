# Practical Project — PV-005 Modules, Strings and Arrays

Optional, for interest only: not an assignment, not evaluated or graded, does not unlock the next sprint, and is not fed back unless discussed.

## Goal

Demonstrate series and parallel behaviour, mismatch and bypass action at safe low voltage using two or three small cells or mini-modules: voltages add in series, currents add in parallel, one shaded unit throttles a series pair, and a bypass diode across the shaded unit restores most output.

## Physics used

Series: voltage adds, current shared and limited by weakest unit. Parallel: current adds, voltage shared. Bypass diode conducts when its unit is driven reverse, sacrificing that unit's voltage to preserve string current. P = V × I at a resistive load near maximum power.

## Materials

Two or three identical small cells or mini-modules (each under about 12 V open circuit; total series voltage under 24 V); multimeter; load resistors with adequate power rating (several watts); one Schottky or silicon diode rated above unit short-circuit current (for example 3 A class for small modules); opaque card for shading; connecting leads with clips; notebook. Estimated cost: R$60–180 if mini-modules must be bought. Time: about 2 hours.

## Estimated cost and time

R$60–180; about 2 hours.

## Safety limits

Low-voltage only: small isolated units, total open-circuit voltage under 24 V, disconnected from any installation, battery or mains. No roof work and no work on installed strings — that requires NR-10-qualified professionals. Resistors and the bypass diode dissipate real power: check ratings, connect briefly, keep from flammable material, stop if hot. Never concentrate sunlight with mirrors or lenses. Do not look directly at the Sun. Observe diode polarity before connecting; a reversed bypass diode across a unit will short it.

## Procedure

1. Characterise each unit alone in steady Sun: V_oc, I_sc, and power into a load resistor near V_mp/I_mp. Confirm units are similar.
2. Series: connect two units in series aiding. Measure V_oc (expect near sum), I_sc (expect near single-unit value), load power with resistance scaled for doubled voltage.
3. Parallel: connect the two units in parallel, positive to positive. Measure V_oc (near single), I_sc (near sum), load power with resistance scaled for doubled current.
4. Series mismatch: reconnect in series, shade one unit fully with the card. Measure load current and power; compare with unshaded series power. Note the collapse toward the shaded unit's capability.
5. Bypass: connect the diode across the shaded unit, anode to unit negative, cathode to unit positive (reverse-biased in normal operation). Repeat the shaded measurement; record recovered current and the voltage loss (one unit plus diode drop).
6. Parallel mismatch: reconnect in parallel, shade one unit, measure load power; compare loss fraction with the series case.
7. Optional: shade half of one unit in series, with and without bypass, and compare.

## What to observe and record

Each configuration's V_oc, I_sc, load V, I and P; shading state; diode presence and polarity; sky stability checks (repeat single-unit V_oc between configurations); resistor/diode heating.

## Expected results

Series V_oc doubles, I_sc unchanged; parallel I_sc doubles, V_oc unchanged. Shading one series unit without bypass cuts power by roughly half or more; with bypass, power recovers to roughly one unit's power minus diode loss. Shading one parallel unit loses roughly that unit's share only. Numbers vary with load choice; ratios are the result.

## Troubleshooting

Series V_oc near zero: units connected opposing; reverse one. Parallel I_sc not doubling: one unit shaded, faulty lead, or meter range. Bypass gives no recovery: diode polarity wrong, diode current rating exceeded and heating, or load resistance unsuited to reduced voltage — rescale load. Results drift: clouds; repeat baseline between configurations. Diode hot: stop, use higher-rated diode or smaller units.

## Harder variation

Use three units in series with a bypass diode across each, shade units one at a time and in combinations, and tabulate voltage steps; then plot load power against load voltage for the one-shaded case at several resistances to reveal two power peaks, identifying which peak a tracker should choose.
