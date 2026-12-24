# Topic 4 — Maximum-Power-Point Tracking Algorithms

The maximum-power point moves. Irradiance changes it minute by minute, temperature drifts it through the day, and partial shading can split the power–voltage curve into several local peaks. The tracking algorithm is the controller's method for finding and holding the peak using only measured voltage and current. Algorithms differ in speed, oscillation around the peak, behaviour under shading, and complexity; all of them are compromises between hunting fast and sitting still.

## The shape of the problem

Array power P = V × I rises from zero at short circuit, peaks at V_{mp}, and falls to zero at V_{oc}. At the peak, dP/dV = 0. Near the peak the curve is flat: operating 2 percent away in voltage costs well under 1 percent of power. That flatness is forgiving — a mediocre tracker loses little in steady sun — and it also means measurements near the peak are noise-dominated, so aggressive algorithms oscillate and waste what they seek. Under partial shading with bypass diodes, the curve develops steps and multiple local maxima; a tracker settled on a local peak may miss the global peak by 10–30 percent until something forces a wider search.

## Perturb and observe

Perturb-and-observe (P&O) is the classical algorithm: step the operating voltage by a small increment, measure power, keep stepping the same direction if power rose, reverse if it fell. It needs no array model and works with any source. Its costs are steady-state oscillation around the peak (typically a few tenths of a percent of energy) and confusion under rapidly changing irradiance: if a cloud edge raises irradiance during a step, power rises regardless of step direction, and the algorithm may walk the wrong way for several cycles. Step size trades speed against oscillation: large steps track fast but oscillate widely; small steps sit quietly but lag moving peaks. Adaptive variants scale step size with distance from the peak, estimated from |dP/dV|.

## Incremental conductance

Incremental conductance uses the peak condition directly. Since P = VI,

$$ dP/dV = I + V dI/dV = 0 \quad\Rightarrow\quad dI/dV = −I/V $$

at the maximum. Left of the peak dI/dV > −I/V; right of it, dI/dV < −I/V. Measuring incremental conductance dI/dV and comparing with instantaneous conductance I/V tells the controller which side it is on without deliberate perturbation, and in principle it can sit still at the peak. In practice measurement noise, quantisation, and converter ripple force filtering and a deadband, so real implementations behave like refined P&O. The method's advantage is cleaner behaviour under changing irradiance, since it uses slope information rather than power comparisons across time.

## Global search and practical behaviour

Neither basic algorithm escapes local maxima. Practical controllers add periodic global sweeps: every few minutes, or when power drops suspiciously, the operating point scans a wide voltage range, records the best region, then resumes fine tracking. A sweep costs a fraction of a second of suboptimal operation; done every 10 minutes it costs negligible energy and recovers shading losses. Sweep range and frequency are design choices visible in behaviour: a controller that audibly or visibly cycles power periodically is likely sweeping.

Tracking interacts with battery regulation. When the battery reaches absorption, the controller must leave the peak and curtail; algorithm state must not wind up fighting the voltage limit. When loads switch, battery voltage steps, and the tracker sees a disturbance unrelated to irradiance. Well-designed firmware separates the fast inner converter loop, the tracking loop, and the slower charge-stage logic so each operates at its natural timescale.

Quantitatively, tracking efficiency in steady conditions is 99 percent or better for competent implementations; dynamic efficiency under standardised irradiance ramps distinguishes better algorithms by a few percent. For most stationary systems, array orientation, shading, and sizing dominate annual yield far more than algorithm choice — but a tracker trapped on a local peak under daily partial shading is a real and diagnosable loss.

Sensor quality bounds algorithm quality. Voltage and current measurement offsets shift the apparent peak; ripple from the converter aliases into slope estimates unless sampling is synchronised with the switching cycle. Firmware filters measurements over milliseconds to seconds, trading responsiveness for stability, and the chosen time constants decide behaviour under the fast irradiance ramps of broken-cloud days. Laboratory dynamic-efficiency tests exist precisely because steady-state tracking figures hide these differences, and datasheets quoting only a single tracking-efficiency number should be read sceptically.

Battery-side events also perturb tracking. A large load switching on pulls battery voltage down; the converter responds, array operating point shifts, and the algorithm must not interpret the transient as an irradiance change. Coordinated systems, where inverter and controller share data, can feed load information forward and avoid the confusion. Uncoordinated systems rely on timescale separation: converter loop fastest, tracker slower, charge-stage logic slowest, each ignoring disturbances faster than its own bandwidth.

Some controllers offer user-selectable sweep intervals and tracking modes, and misconfiguration shows up as periodic power dips or sluggish response after shading changes. Commissioning should observe behaviour through a shading transition where one exists, confirming the tracker finds the global peak within a sweep cycle. That five-minute observation validates more than any datasheet tracking-efficiency claim.

> **Misconception:** The tracker finds the maximum once in the morning and holds it, and any power oscillation means a faulty controller. The peak moves continuously with irradiance and temperature, P&O oscillates by design around it, and periodic sweeps deliberately leave the peak to check for a better one under shading. Small oscillation is the signature of tracking, not failure; large sustained loss is the fault to hunt.

## Worked examples

**Example 1 — Flatness near the peak.** Near maximum, model power as P ≈ P_{max}[1 − 2.5((V − V_{mp})/V_{mp})²], a teaching approximation. Operating 4 percent off in voltage costs 2.5 × 0.0016 = 0.4 percent of power. Operating 10 percent off costs 2.5 percent. P&O oscillation of ±1 percent in voltage costs about 0.025 percent — negligible, which is why simple algorithms suffice in steady sun.

**Example 2 — Incremental conductance test.** Operating point V = 90 V, I = 10 A, so I/V = 0.111 S. A small perturbation gives dI/dV = −0.080 S. Since −0.080 > −0.111, the point is left of the peak; voltage should rise. If dI/dV = −0.150 S, the point is right of the peak; voltage should fall.

**Example 3 — Local peak loss.** Partial shading creates peaks of 1400 W at 60 V and 1750 W at 95 V. A tracker settled at 60 V loses 350 W, 20 percent of available power. Over 3 shaded hours daily that is about 1.05 kWh/day. A global sweep every 10 minutes, costing 0.5 s at half power, loses about 1750 × 0.5 × 0.5/600 ≈ 0.7 W average — trivial against the recovery.

## Exercises

1. Using the quadratic model of Example 1, find power loss at voltage offsets of 2, 6, and 15 percent.
2. Operating point V = 72 V, I = 8 A; measured dI/dV = −0.09 S. Which side of the peak, and what should the controller do? Compute I/V first.
3. P&O steps 0.5 V every 0.2 s on a string with V_{mp} near 90 V. How long to move the operating point 10 V? What goes wrong if irradiance ramps during those steps?
4. A sweep takes 1 s at an average of 60 percent of peak power, repeated every 5 minutes. Find the fractional energy cost. Compare with a 15 percent local-peak loss during 2 hours of shading in a 6-hour solar day.
5. Irradiance rises 20 percent in 1 s while P&O steps voltage away from the peak, reducing power 1 percent by the step. What does the algorithm conclude, and what happens next?
6. Battery reaches absorption and charging current must taper, but the tracker keeps seeking maximum power. Describe the correct control hierarchy and the symptom if it is wrong.

## Solutions

1. Losses: 2.5 × 0.0004 = 0.1 percent; 2.5 × 0.0036 = 0.9 percent; 2.5 × 0.0225 ≈ 5.6 percent.
2. I/V = 8/72 ≈ 0.111 S. dI/dV = −0.09 > −0.111, so the point is left of the peak; raise voltage.
3. Twenty steps × 0.2 s = 4 s. During a ramp, power changes from irradiance mask the step effect, and P&O may continue in the wrong direction until the ramp ends.
4. Sweep cost: 0.4 × 1/300 ≈ 0.13 percent of energy. Local-peak loss: 15 percent for 2 of 6 hours ≈ 5 percent of daily energy. Sweeping wins by a wide margin.
5. Net measured power rises about 19 percent, so the algorithm credits its wrong step and continues away from the peak until irradiance stabilises and power comparisons become truthful again.
6. Charge-stage voltage regulation must override tracking: the operating point moves toward V_{oc} to curtail. If tracking wins, battery voltage overshoots absorption, causing gassing in lead-acid or BMS disconnect in lithium.

## Essay prompts

1. Compare perturb-and-observe and incremental conductance: principle, oscillation, behaviour under ramps and noise, and implementation cost. Why does peak flatness forgive simple algorithms?
2. Partial shading creates multiple peaks. Explain the curve shape, global sweep strategies and their energy cost, and how an operator can diagnose a tracker trapped on a local peak.
