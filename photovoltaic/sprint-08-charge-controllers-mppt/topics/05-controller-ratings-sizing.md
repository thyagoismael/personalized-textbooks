# Topic 5 — Controller Ratings and Sizing

A charge controller datasheet is a list of limits, and sizing means checking every limit against worst-case conditions, not typical ones. The limits are maximum array open-circuit voltage, maximum array short-circuit current, maximum charging (output) current, battery voltage range, maximum array power, operating temperature and derating, and sometimes maximum load-terminal current. Exceeding voltage limits destroys equipment instantly; exceeding current limits overheats it slowly; exceeding power limits merely clips, if the manufacturer permits oversizing at all.

## Voltage rating: the cold-morning check

Maximum input voltage is absolute. Array V_{oc} is highest at the lowest cell temperature, typically at dawn on a cold clear morning when cells sit near ambient and irradiance rises quickly. The design calculation multiplies module V_{oc} by series count and corrects to the site's record low temperature using the module coefficient, commonly −0.27 to −0.35 percent/°C. Example: 3 modules of V_{oc} = 49.8 V give 149.4 V at 25 °C; at −10 °C with −0.30 percent/°C, voltage rises 10.5 percent to about 165 V, destroying a 150 V controller. Standard controller classes — 100, 150, 200, 250, 450 V — exist so strings can be designed with margin. Margin of at least 10 percent beyond the cold calculation is prudent because coefficients vary and records break.

The opposite bound is minimum operating voltage: hot-string V_{mp} must exceed battery charging voltage plus headroom (Topic 3). Both bounds together fix string length, sometimes to exactly one value. Bifacial modules, high-altitude irradiance, and snow reflection raise current and slightly voltage; altitude and cold climates need explicit allowances.

## Current ratings: input, output, and short circuit

Maximum array short-circuit current protects input semiconductors and terminals against fault and cloud-edge conditions. Design current is array I_{sc} multiplied by a safety factor, conventionally 1.25, to cover irradiance above 1000 W/m² and measurement tolerance. Maximum charging current is the output limit that sets clipping: charging power ceiling ≈ output current × battery voltage. A 60 A controller therefore caps at about 780 W on a 12 V battery (13 V charging), 1560 W on 24 V, and 3120 W on 48 V. Choosing battery voltage and controller together is unavoidable; the same array needs four times the controller current at 12 V as at 48 V.

Load terminals, where fitted, carry their own lower rating and low-voltage disconnect logic. Running large loads through them because the terminals exist is a common error; inverter loads connect to the battery through their own protection, not through the controller.

## Temperature derating and environment

Ratings assume stated ambient temperature, often 25 or 40 °C, with derating above. A controller delivering full current at 25 °C may derate to 70 percent at 50 °C enclosure temperature. Mounting vertically with clearance for convection, out of direct sun, and away from battery heat is part of meeting the rating. Ingress protection, corrosion class, and altitude derating (thin air cools poorly) complete the environmental specification. Self-consumption, conversion efficiency curve, and tracking efficiency belong in energy calculations, as earlier topics established.

## Worked sizing procedure

Given array, battery, and site extremes: (1) choose series count satisfying cold V_{oc} and hot V_{mp} bounds; (2) compute array I_{sc} with 1.25 factor against input rating; (3) compute peak charging current, array peak power divided by minimum battery charging voltage, against output rating, deciding acceptable clipping; (4) check derating at enclosure temperature; (5) verify charge-profile settings exist for the battery chemistry, including temperature compensation or low-temperature cutoff; (6) confirm protection: battery fuse, disconnects, cable sizes. A controller passing all six is sized; passing five is a failure scheduled.

Parallel controllers on one battery are permitted by many manufacturers with synchronised settings, a way to scale beyond single-unit current. Unsynchronised units fight over stage transitions, one holding absorption while another floats, so communication or identical configuration with shared voltage sensing is required. Splitting the array among controllers also splits shading and orientation, often beneficially.

Documentation is part of sizing. The design record should show cold-voltage and hot-voltage calculations, current checks, derating assumptions, and profile settings, so that later array expansion rechecks limits instead of assuming headroom. Most controller destruction in expanded systems traces to additions that were never checked against the original voltage calculation. A labelled maximum array configuration inside the enclosure door prevents the error at negligible cost.

Spare capacity decisions belong in the same record. Choosing the next controller size up costs little at installation and preserves expansion options; choosing exactly to the limit saves money only if expansion is genuinely excluded. The economic comparison includes revisit labour, which usually dominates component price differences in small systems.

The quantitative habit to retain is checking the operating point actually achieved against the operating point available, at the temperature, state of charge, and load condition of the moment, rather than comparing nameplate figures measured under unrelated conditions.

Altitude, humidity, and corrosive atmospheres derate electronics and terminals beyond temperature alone; coastal and agricultural installations need conformal coating, sealed enclosures, and terminal materials chosen for the environment, or ratings achieved in the laboratory will not survive the field.

> **Misconception:** Sizing means matching controller amperes to array amperes. Array current, output charging current, and short-circuit current are three different numbers, and voltage limits — cold V_{oc} above, hot V_{mp} below — kill more controllers than current ever does. A controller can be simultaneously oversized in current and destroyed by voltage on the first cold morning.

## Worked examples

**Example 1 — Full check.** Array: 6 modules, V_{mp} = 34 V, V_{oc} = 41 V, I_{mp} = 11 A, I_{sc} = 11.7 A, peak 2244 W, arranged 3 series × 2 parallel. Battery 48 V, absorption 57.6 V. Site: cold −5 °C, hot cell 65 °C. Coefficients −0.30 and −0.40 percent/°C. Cold string V_{oc} = 3 × 41 × 1.09 ≈ 134 V: a 150 V controller passes with 11 percent margin. Hot string V_{mp} = 3 × 34 × 0.84 ≈ 85.7 V, above 57.6 V plus headroom: passes. Array I_{sc} = 23.4 A, × 1.25 ≈ 29.3 A input design current. Peak charging current ≈ 2244/50 ≈ 44.9 A at low battery voltage: a 50 A output controller passes without clipping; 40 A clips slightly at peak.

**Example 2 — Battery voltage drives controller size.** A 2 kW array charges at about 13, 26, or 52 V depending on battery class. Peak currents are about 154, 77, and 38 A. The 12 V version needs multiple large controllers and heavy cable; the 48 V version needs one modest unit. This is the quantitative reason storage systems above about 1 kW abandon 12 V.

**Example 3 — Derating.** A 60 A controller derates linearly from full at 40 °C to 60 percent at 60 °C. In a 55 °C enclosure it delivers 60 × (1 − 0.4 × 15/20) = 60 × 0.70 = 42 A. An array expecting 55 A charging clips every hot afternoon until ventilation improves.

## Exercises

1. Modules V_{oc} = 45 V, coefficient −0.32 percent/°C, site low −15 °C. Find cold V_{oc} per module and maximum series count for 200 V and 250 V controllers, keeping 5 percent margin.
2. Array I_{sc} = 36 A. Apply the 1.25 factor and state minimum input short-circuit rating.
3. A 45 A controller charges 24 V and 48 V batteries at about 27 V and 54 V. Find peak charging power in each case. Array peak is 2.6 kW; where does clipping occur?
4. Hot string V_{mp} = 62 V, absorption 57.6 V, required headroom 4 V. Does the design pass? What if cell temperature rises a further 10 °C with coefficient −0.40 percent/°C?
5. Controller derates from 100 percent at 35 °C to 50 percent at 65 °C. Rated 80 A. Find available current at 50 °C enclosure temperature.
6. Two controllers share one battery, one set to absorption 57.6 V, the other 56.8 V. Describe the conflict and the remedy.

## Solutions

1. Cold factor: ΔT = −40 °C, rise 12.8 percent, V_{oc} ≈ 50.8 V per module. For 200 V with 5 percent margin, limit 190 V: at most 3 modules (152 V). For 250 V, limit 237.5 V: at most 4 modules (203 V).
2. Design current = 45 A; input rating must be at least 45 A short-circuit.
3. At 27 V: 1215 W. At 54 V: 2430 W. A 2.6 kW array clips heavily on 24 V and slightly at peak on 48 V.
4. Required minimum 61.6 V; 62 V passes barely. Further 10 °C cuts V_{mp} by 4 percent to about 59.5 V: fails, charging stalls before absorption completes on the hottest days.
5. Fraction = 1 − 0.5 × (15/30) = 0.75; available = 60 A.
6. The higher-setpoint unit keeps charging while the other curtails or floats; stages desynchronise and the battery may be held at absorption too long. Remedy: identical settings, shared voltage sensing, or manufacturer synchronisation link.

## Essay prompts

1. Present the complete controller sizing procedure with worst-case reasoning for each limit. Which limit is most often violated in practice, and why?
2. Battery voltage class, controller current, cable size, and array string length form one design problem. Show the couplings quantitatively from 500 W to 10 kW.
