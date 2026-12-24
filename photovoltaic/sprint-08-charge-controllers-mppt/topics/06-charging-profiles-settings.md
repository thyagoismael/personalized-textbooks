# Topic 6 — Battery Charging Profiles and Controller Settings

The controller's charge profile is where electrochemistry becomes configuration. Setpoints chosen in a menu decide whether a battery lives two years or ten, and defaults are compromises that may match no actual battery. This topic translates the charging stages of the previous sprint into settings: absorption and float voltages, absorption duration and termination, equalisation, temperature compensation, current limits, and low-voltage disconnect, for lead-acid and lithium profiles.

## Lead-acid settings

For a 12 V flooded battery at 25 °C, typical absorption is 14.4–14.8 V, float 13.5–13.8 V, equalisation 15.5–16.2 V, scaled by battery voltage class (double for 24 V, quadruple for 48 V). AGM absorption is usually 14.2–14.6 V with no equalisation beyond manufacturer allowance; gel is lower still, about 14.0–14.2 V, and intolerant of overvoltage. The battery manufacturer's datasheet overrides generic tables; two flooded batteries from different makers can differ by 0.2 V in recommended absorption, which over years decides water consumption and corrosion rates.

Absorption duration is the setting most often wrong. Fixed timers of one or two hours suit shallow daily cycling; deep discharge needs longer, and tail-current termination (ending absorption when current falls below about 1–2 percent of capacity) adapts automatically. Controllers offering adaptive absorption estimate required duration from morning battery voltage or bulk time. Too short: chronic undercharge and sulfation. Too long: water loss, grid corrosion, wasted harvest. Temperature compensation of about −3 to −4 mV/°C per cell requires a sensor on the battery; without one, hot enclosures overcharge and cold batteries undercharge by the amounts calculated in the previous sprint.

Charge current limit protects small banks from oversized arrays: lead-acid bulk acceptance around 0.1–0.2C means a 200 Ah bank should rarely be offered more than 20–40 A, and the controller limit enforces it even when the array could deliver more to daytime loads. Coordinating that limit with load supply matters: limiting total controller output starves loads, while battery-current sensing limits only what enters the battery.

## Lithium settings

LFP profiles use absorption around 3.45–3.55 V per cell (13.8–14.2 V for 12.8 V, 55.2–56.8 V for 51.2 V), short or zero absorption duration once voltage is reached and current tapers, float off or near 3.35 V per cell, equalisation disabled absolutely, and temperature compensation disabled. Low-temperature charge cutoff at 0 °C (or reduced current below 5–10 °C) must be active, whether enforced by controller, BMS, or both. Charge current limits follow BMS and cell ratings, commonly 0.5C. Where the BMS communicates with the controller or inverter, dynamic limits replace static settings: the battery itself requests maximum charge voltage and current, and the controller obeys. That closed loop is the modern architecture and removes most manual-profile risk, provided communication failure defaults to safe values rather than unlimited charging.

Re-bulk or restart thresholds decide when a full battery that has supplied loads returns to bulk charging. Set too sensitive, the system micro-cycles at high state of charge; too lax, afternoon harvest is wasted while the battery sits partly discharged. Hysteresis of a few tenths of a volt (12 V scale) is typical.

## Load disconnect and system settings

Low-voltage disconnect (LVD) thresholds protect lead-acid at about 11.5–12.0 V under load (12 V scale), with reconnect around 12.6–13.0 V to prevent chatter. For LFP, voltage-based LVD is nearly useless across the flat curve; state-of-charge-based control or BMS limits govern. Generator-start and auxiliary relay settings, data-logging intervals, and alarm thresholds complete the configuration record. Every setting should be documented at commissioning with battery model and datasheet revision, because the next technician inherits the menu, not the reasoning.

Settings errors have signatures. Rapid water loss and hot batteries indicate excessive absorption voltage or duration, or missing temperature compensation. Falling capacity with low specific gravity indicates undercharge. Lithium packs disconnecting at midday indicate absorption above BMS limits or balancing failure. Reading those signatures backwards to settings is routine diagnostic work.

Firmware updates can reset profiles to defaults, so settings must be verified after any update, controller replacement, or battery change, and the verified values recorded with date and battery model. Commissioning includes forcing each stage where practical — observing bulk current, absorption voltage at the battery terminals with a meter, float transition, and temperature-compensation response — because a correct menu entry with a miswired sensor still charges wrongly. Measurement at the battery, not trust in the display, is the verification standard.

Seasonal adjustment is occasionally justified: absorption duration may need lengthening in winter when days are short and discharge deeper, and opportunity-load thresholds may move with heating demand. Each adjustment should be deliberate, recorded, and reverted or reviewed, rather than accumulating as undocumented drift in the configuration.

The quantitative habit to retain is checking the operating point actually achieved against the operating point available, at the temperature, state of charge, and load condition of the moment, rather than comparing nameplate figures measured under unrelated conditions.

Alarm thresholds deserve the same care as charge setpoints: a low-voltage alarm that triggers nightly trains operators to ignore it, while one set below the damage threshold warns too late. Thresholds should mark decisions, not decorate menus.

> **Misconception:** Factory default profiles are safe for any battery of the right voltage. Defaults are guesses spanning chemistries whose correct setpoints differ by volts at bank scale. Equalisation enabled on lithium, gel charged at flooded voltages, or lead-acid floated without temperature compensation in a hot room each destroy batteries under a display reading normal. The datasheet, not the default, is the setting.

## Worked examples

**Example 1 — Scaling setpoints.** A 48 V flooded bank: absorption 2.45 V/cell × 24 = 58.8 V; float 2.27 × 24 ≈ 54.5 V; equalisation 2.62 × 24 ≈ 62.9 V. Inverter and load maximum voltage ratings must tolerate 62.9 V during equalisation, or loads must disconnect — a system check often missed.

**Example 2 — Tail-current termination.** A 48 V, 300 Ah bank terminates absorption at 1.5 percent of capacity: 4.5 A. On a day when loads draw 10 A from the bus, controller output at termination is 14.5 A. A controller measuring only its own output with a 4.5 A threshold would never terminate; battery-current sensing or timer backup is required.

**Example 3 — Current limit coordination.** Array can deliver 70 A; battery is 200 Ah lead-acid with 0.15C limit, 30 A; daytime loads draw 25 A. Ideal controller behaviour: total output 55 A, battery receives 30 A. A simple total-output limit set to 30 A starves loads and wastes 25 A of harvest; battery-current sensing recovers it.

## Exercises

1. Give absorption, float, and equalisation voltages for a 24 V flooded bank using 2.42, 2.27, and 2.60 V per cell.
2. An LFP bank has 16 cells; absorption 3.50 V/cell, float 3.35 V/cell, maximum 3.65 V/cell. Find pack voltages. A lead-acid equalisation of 62 V is accidentally applied: find volts per cell and comment.
3. Tail-current termination at 2 percent for a 150 Ah bank: find threshold. Absorption timer backup is 3 hours; when does each criterion matter?
4. Temperature compensation −24 mV/°C (12 V battery) with sensor failed reading 25 °C while battery is at 40 °C and absorption set 14.4 V. Find correct voltage and error.
5. LVD disconnects at 11.6 V and reconnects at 12.8 V. A load draws voltage from 12.4 V rested to 11.5 V under load. Explain the chatter the hysteresis prevents.
6. A 100 Ah LFP battery has BMS charge limit 0.5C and controller limit set to 80 A. Array can deliver 70 A. What limits charging, and what should the controller setting be?

## Solutions

1. Absorption 29.0 V, float 27.2 V, equalisation 31.2 V (12 cells).
2. Absorption 56.0 V, float 53.6 V, maximum 58.4 V. Equalisation gives 62/16 ≈ 3.88 V per cell, beyond the 3.65 V maximum: BMS disconnect at best, cell damage or fire risk at worst. Equalisation must be disabled for lithium.
3. Threshold 3 A. Tail current ends absorption when the battery is actually full on normal days; the timer caps duration on abnormal days when loads or faults keep current high.
4. Correct absorption = 14.4 − 0.024 × 15 = 14.04 V. The failed sensor causes 0.36 V overcharge, with gassing and water loss.
5. Without hysteresis, disconnecting the load lets voltage rebound above the threshold, reconnecting the load, which pulls it down again — rapid cycling. The 1.2 V gap requires genuine recharge before reconnecting.
6. The BMS limit of 50 A governs; the controller should be set to 50 A or below so the BMS is a protection of last resort, not the routine regulator.

## Essay prompts

1. Translate lead-acid and LFP charging requirements into complete controller settings, including termination, temperature handling, and current limits. Which settings are safety-critical, which are lifetime-critical, and which are merely economic?
2. Closed-loop BMS communication replaces static profiles. Analyse benefits, failure modes, and fallback behaviour, and what commissioning verification remains necessary.
