# Topic 2 — PWM Charge Controllers

Pulse-width modulation (PWM) control regulates charging by switching the array connection on and off rapidly, varying the duty cycle — the fraction of each cycle spent connected. At 100 percent duty cycle the array is effectively hard-wired to the battery; at 50 percent, average charging current halves. Switching frequencies are typically tens to hundreds of hertz for simple PWM controllers (some use kilohertz), fast enough that battery voltage barely ripples, slow enough that switching losses stay small. PWM is simple, cheap, rugged, and electrically quiet. Its limitation is fundamental: when connected, the array operates at battery voltage, so the operating-point mismatch of Topic 1 remains.

## How PWM regulation works

During bulk charging, duty cycle is 100 percent and the battery receives full array current at battery voltage. As voltage approaches the absorption setpoint, the controller reduces duty cycle to hold average voltage at the setpoint; current tapers as the battery fills, exactly as a staged profile requires. Float follows at a lower setpoint. Because the battery is a stiff voltage source, the switched current pulses charge it in bursts; average current is duty cycle times array current at battery voltage. A 10 A array at 30 percent duty cycle delivers about 3 A average.

The array must be voltage-matched to the battery: nominal 12 V modules (V_{mp} ≈ 17–19 V) for 12 V batteries, 24 V modules or pairs for 24 V, and so on. V_{mp} must exceed the highest charging voltage (absorption, plus temperature effects: hot modules lose voltage) with margin, or charging stalls before full. A module with V_{mp} = 18 V at 25 °C may fall to about 16 V at a cell temperature of 60 °C (coefficient near −0.4 percent/°C for V_{mp}), still above a 14.4 V absorption setpoint. A nominal 12 V module cannot charge a 24 V battery through PWM at all; the battery voltage exceeds what the module can push against, and current falls to zero. Series strings of high-voltage modules are therefore incompatible with PWM unless the string voltage matches the battery class.

## Efficiency and the mismatch penalty

PWM conversion itself is efficient — a MOSFET switch drops millivolts — but system efficiency includes mismatch. Using Topic 1 numbers, a 160 W module charging a 12 V battery delivers 118–128 W, an effective 74–80 percent. The penalty shrinks when battery voltage is high (absorption) and grows when the battery is discharged and voltage low, precisely when energy is most wanted. Cold bright weather raises module V_{mp} and worsens mismatch; hot weather lowers V_{mp} toward battery voltage and improves it. Annual energy yield comparisons between PWM and MPPT typically show MPPT ahead by 10–30 percent depending on climate, battery voltage, and array configuration, with the largest gains in cold conditions and with higher-voltage arrays.

PWM retains real advantages. Cost per ampere is low. There is no high-frequency conversion stage to fail or to generate radio interference. Current rating scales simply. For small systems — lighting, fencing, telemetry, a few hundred watts — where modules are already voltage-matched and energy is plentiful relative to load, PWM's simplicity wins. The engineering question is never which technology is better in abstract, but whether recovered energy justifies MPPT cost at the system's scale: recovering 20 percent of 200 W is 40 W, cheaper bought as extra module; recovering 20 percent of 5 kW is 1 kW, cheaper bought as electronics.

## Ratings and protection

PWM controllers are rated by maximum array voltage, maximum charge current, and battery voltage class, often auto-sensing 12/24 V. Array short-circuit current must not exceed the controller rating, with margin for irradiance above standard test conditions (cloud-edge enhancement can push current 10–25 percent above nameplate briefly). Reverse-current blocking, over-temperature derating, and load low-voltage disconnect are standard. Because PWM connects array to battery directly when on, a failed-short switch exposes the battery to unregulated array current; quality units include redundant protection and fusing. Battery-side fusing remains the installer's responsibility, close to the terminal, as Topic 8 of the previous sprint established.

PWM behaviour under partial shading is comparatively benign: the array operates at battery voltage on the current plateau, so a shaded module reduces current roughly in proportion to its shading, with bypass diodes limiting the damage. There is no tracker to trap on a local peak. This predictability, plus low cost, keeps PWM in street lighting, signage, agricultural fencing, and telemetry, where loads are small, modules are matched, and electronics must survive years unattended. Designers still check hot-day voltage headroom and cold-day open-circuit limits; simplicity removes the converter, not the physics.

Battery voltage class auto-detection deserves caution. A controller that senses 12 or 24 V at first connection can misread a deeply discharged 24 V battery as 12 V and apply wrong setpoints thereafter. Manual configuration, recorded at commissioning, removes that failure mode. Similarly, load-terminal low-voltage disconnect thresholds must match chemistry: a threshold safe for lead-acid may over-discharge lithium or, conversely, disconnect loads while a lithium battery still holds most of its charge, because the voltage curves differ so greatly.

> **Misconception:** PWM controllers waste energy as heat in the switch, and a higher-voltage array charges faster through them. The switch loss is tiny; the loss is operating-point mismatch, energy never converted. And a higher-voltage array through PWM delivers only its current at battery voltage — a 60 V, 10 A array (600 W) charging a 12 V battery delivers about 12 × 10 = 120 W, discarding 80 percent. Voltage headroom without conversion is worthless.

## Worked examples

**Example 1 — Duty cycle in absorption.** Array current at battery voltage is 18 A; the battery in absorption accepts 4 A average. Required duty cycle ≈ 4/18 ≈ 22 percent. At 100 Hz switching, each 10 ms period is on for 2.2 ms. Average power into a 14.4 V battery is 14.4 × 4 ≈ 58 W, although the array could produce several hundred watts at its maximum-power point; the surplus is curtailed.

**Example 2 — Voltage matching check.** A 24 V battery needs absorption at 28.8 V. Modules have V_{mp} = 17.5 V at 25 °C, coefficient −0.40 percent/°C. Two in series: 35 V at 25 °C. At cell temperature 65 °C, V_{mp} falls by 40 × 0.40 = 16 percent to about 29.4 V — barely above absorption, so late-stage charging will be weak on hot afternoons. Three in series would give 44 V hot, but mismatch loss grows and cold V_{oc} must be checked against controller rating.

**Example 3 — PWM versus extra module.** A 400 W array with PWM yields effectively 320 W in bulk conditions. An MPPT controller costing R$ 700 (teaching figure) recovers most of the 80 W difference. An extra 100 W module costing R$ 250 recovers similar energy if roof space and controller current headroom allow. At this scale the module may win; at 4 kW the arithmetic reverses.

## Exercises

1. Array current at battery voltage is 25 A. Find duty cycle for average charging currents of 25 A, 10 A, and 2.5 A.
2. A 12 V battery charges at absorption 14.4 V. Module V_{mp} = 18.0 V at 25 °C, coefficient −0.40 percent/°C. Find V_{mp} at cell temperature 70 °C and state whether absorption can be held.
3. A 36 V, 8 A (maximum-power) array feeds a 12 V battery at 13 V through PWM. Estimate delivered power and percentage of available power used. Assume current at 13 V is 8.4 A.
4. Controller rating is 30 A. Array I_{sc} totals 27 A at standard conditions. With 20 percent cloud-edge enhancement, find peak current and comment.
5. A PWM system harvests 1.2 kWh/day. MPPT would recover 18 percent more. Find extra daily and annual energy. At a teaching value of R$ 1.00/kWh, what is the annual value?
6. Why does PWM mismatch loss decrease on hot days and increase on cold bright days? Quantify with V_{mp} = 18 V at 25 °C, coefficient −0.40 percent/°C, battery at 13 V, comparing cell temperatures 60 °C and 0 °C, assuming current roughly constant.

## Solutions

1. Duty cycles 100 percent, 40 percent, and 10 percent.
2. ΔT = 45 °C, fall 18 percent: V_{mp} ≈ 18.0 × 0.82 ≈ 14.8 V. Absorption at 14.4 V can just be held, with almost no margin; current near the knee will be reduced.
3. Delivered ≈ 13 × 8.4 ≈ 109 W. Available = 36 × 8 = 288 W. Used fraction ≈ 38 percent.
4. Peak ≈ 27 × 1.20 = 32.4 A, exceeding the 30 A rating. The array is too large for the controller or the rating needs margin; nuisance heating or failure may follow.
5. Extra = 0.18 × 1.2 = 0.216 kWh/day; annual ≈ 79 kWh, worth about R$ 79/year at the teaching value — payback on an MPPT upgrade is slow at this scale.
6. Hot: V_{mp} = 18 × (1 − 0.004 × 35) ≈ 15.5 V, closer to 13 V battery, mismatch smaller. Cold: V_{mp} = 18 × 1.10 = 19.8 V, further above battery voltage, more power discarded. Delivered power is set by battery voltage × current in both cases; available power rises in the cold while delivered barely changes.

## Essay prompts

1. Explain PWM regulation stage by stage, the voltage-matching constraint, and why its loss is mismatch rather than conversion heat. When is PWM the correct engineering choice?
2. Compare PWM and MPPT on annual energy, cost, reliability, and array-design freedom at 200 W, 2 kW, and 10 kW scales. Where do the crossovers lie and what moves them?
