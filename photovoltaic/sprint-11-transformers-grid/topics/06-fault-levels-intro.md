# Topic 6 — Fault Levels: An Introduction

A fault is an unintended low-impedance path: a short circuit between conductors or to earth. The current that flows is set by source voltage divided by total impedance to the fault, and at low voltage near a distribution transformer it reaches kiloamperes. Protection exists to detect and interrupt that current before conductors overheat, arcs sustain, or people are endangered. Photovoltaic inverters complicate the picture because they are current-limited electronic sources that contribute little fault current, while the grid contributes a great deal. Awareness of fault levels is essential; designing protection for fixed installations is work for qualified professionals under NR-10 and applicable standards.

## Prospective fault current

Prospective (available) fault current is the current that would flow into a bolted fault at a stated point, calculated from Thévenin voltage and impedance: I_f = V_th/|Z_total|. It is largest at the transformer terminals and falls with cable impedance toward the end of a feeder. A 75 kVA transformer with 4 percent impedance can deliver roughly 25 times rated current at its low-voltage terminals — kiloamperes at 220 V — while at the end of a long service cable the figure may be only a few hundred amperes. Both numbers matter: equipment must withstand and interrupt the maximum, while protection must still detect and clear the minimum fault at the far end quickly enough. Fault level is often quoted as short-circuit MVA, S_sc = √3 V_L I_f three-phase, the same stiffness quantity met earlier, now read as a hazard and duty parameter.

## Thermal and mechanical effects

Fault current heats conductors as I²t: the energy let through before protection clears determines temperature rise. A conductor's short-circuit withstand is commonly expressed as k²S² ≥ I²t, where S is cross-section and k depends on material and insulation temperature limits. Mechanical forces between conductors scale with current squared as well; busbars and cable cleats must withstand peak asymmetric current, which can exceed the symmetrical rms value depending on X/R and switching instant. Arcs add a further hazard: an electric arc in air can reach thousands of kelvin, eject molten metal, and sustain itself at currents below bolted-fault values, which is why arc-flash assessment and appropriate protective equipment are part of NR-10 practice for qualified workers. None of this is do-it-yourself territory; the point here is to read ratings intelligently.

## Breaking capacity and let-through

Every fuse and breaker has a rated breaking (interrupting) capacity: the maximum prospective fault current it can safely interrupt at its rated voltage. Installing a device whose breaking capacity is below the prospective fault current at its location is a serious defect, even if its nominal current rating looks correct. Current-limiting fuses additionally restrict peak let-through current and I²t, protecting downstream equipment. Coordination (selectivity) aims for the device nearest the fault to clear first, leaving the rest of the installation alive; achieving it across fuse and breaker curves is a design exercise with manufacturer data. For photovoltaic DC circuits, fault behaviour differs again: a string's short-circuit current is only modestly above its operating current, so overcurrent devices may never trip on array faults alone — a fact that shapes DC protection design in the next sprint.

## Inverter fault contribution and anti-islanding

A grid-connected inverter limits its output current electronically, typically to around rated current or modestly above, and ceases energising when grid voltage or frequency leaves permitted windows (anti-islanding and grid-code protection). Its contribution to fault current is therefore small compared with the grid's kiloamperes, and protection design generally cannot rely on inverter current to operate fuses. Conversely, during a grid fault the inverter must not keep an isolated section alive, endangering line workers who expect a dead feeder. These behaviours are certified functions, tested to standards; the installer's duty is correct selection, settings per utility requirement, and documentation, not improvisation. Battery inverters in island mode are a separate case: they form voltage themselves and their fault current, still limited, must be considered for the backup circuits they supply.

The governing estimates are:

$$ I_f ≈ V_{th}/|Z_{total}|,     S_{sc} = √3\,V_L I_f \ (three-phase),     I^2 t ≤ k^2 S^2 \ (conductor withstand) $$

A feel for scale: at 220 V, total fault-loop impedance 0.05 Ω gives I_f ≈ 4,400 A; 0.5 Ω gives 440 A; 2 Ω gives 110 A. A 32 A breaker with magnetic trip at, say, 5–10 times rated current needs 160–320 A to trip instantaneously, so the last case may rely on slower thermal tripping — acceptable only if conductor withstand and shock-protection disconnection times are still met, which is a design verification, not an assumption. Earth-fault loop impedance and residual-current devices enter the same calculation for faults to earth.

## Quantitative checks and limits

Quantitative work on prospective fault current at a point in the network should always carry its assumptions in the open. The calculation above assumes bolted fault and linear source impedance. Relaxing that assumption does not make the calculation useless; it tells the reader which correction to add next and roughly how large it is. A second check is dimensional: every term added together must share units, and every percentage must name its base, because 5 percent of rated power, of nominal voltage, and of annual energy are three different quantities. A third check is the energy or charge balance over a stated interval: power multiplied by time is energy, current multiplied by time is charge, and neither can appear from nowhere. When those three checks — assumptions, dimensions, balance — are written beside the headline number, another engineer can reproduce, challenge, or update the result without guessing what was meant.

> **Misconception:** A bigger breaker is safer because it trips less. Protection safety is about clearing faults fast enough and interrupting the prospective current, not about avoiding trips. An oversized or under-rated-breaking-capacity device can leave conductors to overheat or fail violently on fault. Nominal current, trip characteristic, and breaking capacity are three separate ratings, all of which must fit the location.

## Worked examples

**Example 1 — Fault current versus distance.** At transformer terminals, fault-loop impedance is 0.04 Ω at 220 V: I_f ≈ 220/0.04 = 5500 A. Adding a service cable loop of 0.20 Ω gives total 0.24 Ω and I_f ≈ 917 A. The same installation therefore needs high breaking capacity at the origin and sensitive detection at the far end. Both checks use the same Ohm's law with different impedances.

**Example 2 — Conductor withstand check.** A 6 mm² copper conductor with PVC insulation has k ≈ 115 (teaching value), so k²S² = 115² × 36 ≈ 4.76e+05 A²s. A fault of 2,000 A cleared in 0.1 s gives I²t = 4e+05 A²s, within withstand. The same fault cleared in 1 s gives 4e+06 A²s, exceeding it. Clearing time is as important as fault magnitude.

**Example 3 — Inverter contribution scale.** A 5 kW inverter at 220 V has rated current about 22.7 A; even at 1.5 times rated during a fault it contributes roughly 34 A, against a grid contribution of several kiloamperes at the same point. Protection coordination that assumed inverter current would blow a fuse would fail; the grid clears grid faults, and the inverter disconnects.

## Exercises

1. Fault-loop impedance at a point is 0.11 Ω at 220 V. Find prospective fault current.
2. A breaker has breaking capacity 6 kA; prospective fault current at its location is 8.5 kA. State the problem and the remedy in principle.
3. Using k = 115, find k²S² for S = 10 mm². What clearing time is allowed at I_f = 3,000 A?
4. Three-phase fault level at 380 V is S_sc = 2.0 MVA. Find fault current per line.
5. A 16 A breaker magnetic trip is at 8 × rated. Find the current needed for instantaneous trip and the maximum fault-loop impedance at 220 V that achieves it.
6. A photovoltaic string has short-circuit current 13 A and operating current 12 A. Explain numerically why a 20 A fuse in series may never operate on a string fault.

## Solutions

1. I_f = 220/0.11 = 2000 A.
2. Breaking capacity is below prospective fault current: the device may fail to interrupt safely. Remedy in principle: select a device with breaking capacity above the prospective value (or verified current-limiting backup protection), by a qualified professional; do not install as-is.
3. k²S² = 115² × 100 = 1.32e+06 A²s. t_max = 1.32e+06/3000² ≈ 0.15 s.
4. I_f = S_sc/(√3 V_L) = 2,000,000/(√3 × 380) ≈ 3039 A.
5. Trip current = 8 × 16 = 128 A. Maximum loop impedance = 220/128 ≈ 1.72 Ω.
6. Fault current from the string alone is at most about 13 A, below the 20 A fuse rating, so the fuse does not operate. Array protection must consider parallel-string backfeed and other means; a single string cannot blow an oversized fuse. (Ratio I_sc/I_mp ≈ 1.08, unlike a grid source.)

## Essay prompts

1. Explain prospective fault current, breaking capacity, conductor I²t withstand, and selectivity as one protection-design problem. Why must both maximum and minimum fault currents be checked?
2. Contrast fault behaviour of the grid, a photovoltaic array, and a battery inverter in island mode. What follows for protection and for anti-islanding requirements?
