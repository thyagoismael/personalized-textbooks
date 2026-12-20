# Topic 1 — Sensors and Transducers

Every measurement begins with a conversion. A temperature, a pressure, a displacement, or a flux of light must become something an instrument can record, usually a voltage, a current, a resistance, or a count of pulses. A **sensor** is the element that responds to the physical quantity of interest, the **measurand**. A **transducer** converts energy or information from one form to another. In practice the words overlap: a thermocouple senses temperature and transduces it into a voltage; a photodiode senses light and transduces it into a current. The physics of an experiment often lives or dies at this first interface, because no later amplifier, filter, or computer can recover information the sensor never captured, and none can easily remove a systematic error the sensor introduced.

## Sensitivity, range, and resolution

The central specification is **sensitivity**, the change in output per unit change in input. If a pressure sensor produces 2.0 mV per kilopascal, then a pressure change of 0.50 kPa produces 1.0 mV. Sensitivity may depend on the operating point: many sensors are linear only over a restricted **range**, saturate outside it, and may be damaged beyond a still wider limit. A good experiment chooses a sensor whose range covers the expected signal with headroom, but not so much headroom that the signal occupies a tiny fraction of the output span.

$$ S = Δ(output) / Δ(input) $$

**Resolution** is the smallest change that can be distinguished. It is set not by the number of digits displayed but by noise, drift, and digitisation. A thermometer displaying 0.001 K whose reading wanders by 0.05 K has a resolution nearer 0.05 K for most purposes. **Accuracy** is closeness to the true value and requires calibration against a reference. **Precision** or repeatability is closeness of repeated readings to each other. A precise but inaccurate instrument gives the same wrong answer every time; an accurate-on-average but imprecise one scatters around the truth. Confusing these is a perennial source of false confidence.

Other specifications matter as soon as conditions change. **Offset** is output at zero input. **Drift** is slow change of offset or sensitivity with time or temperature. **Hysteresis** means the output for a given input depends on whether that input was approached from above or below, as in some pressure and magnetic sensors. **Cross-sensitivity** is response to the wrong quantity: a strain gauge also responds to temperature, a photodiode to temperature through its dark current, a microphone to vibration. Naming the unwanted sensitivities is the first step to controlling them, by shielding, compensation, differential measurement, or calibration over the actual operating conditions.

## Active and passive sensors

**Passive sensors** modulate an externally supplied excitation. A resistance thermometer, strain gauge, or capacitive displacement sensor produces no signal by itself; a circuit must supply current or voltage and detect the change. **Active sensors** generate their own electrical signal from the measurand: a thermocouple generates a voltage from a temperature difference, a piezoelectric crystal generates charge under force, a photodiode generates current under illumination. Active does not mean better. Passive devices can be extremely stable and linear; active devices can be fast and need no excitation power at the sensing point, but their small signals may demand careful amplification.

Temperature illustrates the trade-offs. A platinum resistance thermometer exploits the predictable increase of platinum resistance with temperature, about 0.385 percent per kelvin near room temperature for a common 100 Ω device: roughly 0.385 Ω per kelvin. It is stable and accurate but needs a measuring current, and that current heats the sensor itself. A thermistor, a semiconductor resistor, changes resistance much more strongly and nonlinearly, giving high sensitivity over a narrow range at low cost. A thermocouple gives only tens of microvolts per kelvin — a common type gives about 41 μV per kelvin — but works over a very wide range, is rugged, and responds quickly because the junction can be tiny. Choosing among them is choosing which error you prefer to fight: self-heating, nonlinearity, or microvolt noise.

## Loading and back-action

A sensor does not observe a system from outside physics. It exchanges energy with it. A thermometer must reach thermal equilibrium with the object, so a massive thermometer changes the temperature of a small sample. A voltmeter draws some current; an ammeter drops some voltage. A pressure sensor adds dead volume; an accelerometer adds mass to a vibrating structure and shifts its resonance. This **loading** or back-action must be estimated, not merely lamented. The question is quantitative: is the disturbance small compared with the effect being measured, and can it be corrected?

Electrical loading has a simple model. A source with open-circuit voltage Vs and internal resistance Rs connected to a load RL delivers

$$ V = Vs × RL / (Rs + RL) $$

If RL is one hundred times Rs, the measured voltage is about 99 percent of Vs, a 1 percent error. If RL equals Rs, only half the voltage appears. Hence the rule that a voltage-measuring instrument should present a high input impedance compared with the source, while a current-measuring instrument should present a low impedance in series. Impedance is frequency-dependent: a cable capacitance that is harmless for a steady voltage can load a fast or high-resistance source severely. A sensor with 10 MΩ source resistance and 100 pF of cable capacitance has a time constant of 1.0 ms, limiting faithful response to roughly 160 Hz and below, however fast the sensor itself may be.

## Calibration and traceability

Calibration is comparison with a reference whose value is known better than the accuracy claimed. A two-point calibration fixes offset and sensitivity if linearity is assumed; more points test linearity. Calibration is valid only over the range and conditions covered: calibrating a force sensor with hanging masses at room temperature does not guarantee its behaviour hot, vibrating, or loaded sideways. **Traceability** means an unbroken chain of comparisons back to a national standard or to a definition of the unit, each link with stated uncertainty. For most laboratory work the practical content is simpler: record what reference was used, when, over what range, and what residuals remained. A calibration curve without residuals is an advertisement, not data.

Dynamic response completes the picture. A sensor that is accurate for steady inputs may lag, ring, or attenuate rapid changes. A first-order sensor approaches a step change exponentially with time constant τ, reaching about 63 percent in one τ and 95 percent in three τ. Its bandwidth, the frequency at which response falls to about 71 percent, is approximately 1/(2πτ). Matching sensor bandwidth to the phenomenon — fast enough to follow it, not so fast that it admits needless noise — recurs throughout this sprint.

> **Misconception:** A sensor with more digits, a larger sensitivity, or a higher price is automatically more accurate. Digits may only display noise. Sensitivity amplifies cross-sensitivities and drift along with signal. Accuracy comes from calibration, stability, and control of loading and environment; an inexpensive sensor calibrated in place often beats a premium sensor used outside its specified conditions. A related error is treating the sensor output as the measurand itself, forgetting offset, nonlinearity, hysteresis, and the disturbance the sensor causes.

## Worked examples

**Example 1 — Sensitivity and resolution.** A displacement sensor gives 0.80 V per millimetre and its output noise is 0.40 mV root-mean-square. The noise-equivalent displacement is 0.40 mV divided by 0.80 V per millimetre, which is 0.00050 mm, or 0.50 μm. Displacements well below about a micrometre cannot be resolved in a single reading, however many digits the readout shows. Averaging many independent readings can improve this, at the cost of time resolution.

**Example 2 — Loading error.** A source has open-circuit voltage 5.00 V and internal resistance 10 kΩ. A meter of input resistance 1.0 MΩ reads V = 5.00 × 1000/(1010) ≈ 4.95 V, about 1.0 percent low. A meter of 10 MΩ reads 5.00 × 10000/10010 ≈ 4.995 V, about 0.10 percent low. The source did not change; the act of measurement divided the voltage.

**Example 3 — Self-heating.** A 100 Ω resistance thermometer is measured with 1.0 mA. The dissipated power is I²R = (0.0010)² × 100 = 1.0 × 10⁻⁴ W, or 0.10 mW. If the thermal resistance to the surroundings is 200 K per watt, the sensor sits 0.020 K above the sample. Doubling the current quadruples the heating to 0.080 K while only doubling the signal voltage, so excitation current is a compromise between electrical noise and thermal error.

## Exercises

1. A force sensor has sensitivity 12 mV per newton and offset 3.0 mV. What output is expected at 2.5 N, and what force does an output of 27 mV imply?
2. A 100 Ω platinum thermometer changes by about 0.385 Ω per kelvin. A resistance measurement resolves 0.010 Ω. What temperature resolution does that imply, ignoring noise and drift?
3. A thermocouple gives 41 μV per kelvin. The measuring circuit has 2.0 μV of noise. Estimate the temperature resolution of a single reading.
4. A source of internal resistance 50 kΩ is measured by an instrument of input resistance 950 kΩ. What fraction of the open-circuit voltage is recorded, and what is the percentage error?
5. A first-order temperature sensor has time constant 2.0 s. After a sudden 10 K step, how large is the remaining error after 2.0 s and after 6.0 s? What is its approximate bandwidth?
6. A strain gauge of 350 Ω is excited so that 5.0 V appears across it. How much power does it dissipate, and why might that matter on a thin sample?

### Solutions

1. Output = 3.0 + 12 × 2.5 = 33 mV. An output of 27 mV implies (27 − 3.0)/12 = 2.0 N. Offset must be subtracted before dividing by sensitivity.
2. Resolution = 0.010/0.385 ≈ 0.026 K. Real resolution will be worse if lead resistance, self-heating, or drift contribute.
3. Resolution ≈ 2.0/41 ≈ 0.049 K, about 0.05 K. Averaging or lower-noise amplification is needed for finer resolution.
4. Fraction = 950/(950 + 50) = 0.95. The reading is 5.0 percent low, purely from loading.
5. Error decays as 10 × exp(−t/τ) kelvin. At t = 2.0 s, error ≈ 10 × 0.368 = 3.7 K. At t = 6.0 s, three time constants, error ≈ 10 × 0.050 = 0.50 K. Bandwidth ≈ 1/(2π × 2.0) ≈ 0.080 Hz.
6. Power = V²/R = 25/350 ≈ 0.071 W, or 71 mW. On a thin or poorly conducting sample this heats the gauge and the surface beneath it, producing apparent strain through thermal expansion and resistance change.

## Essay prompts

1. Accuracy, precision, resolution, and sensitivity are often conflated. Define each, give a sensor example in which each is the limiting factor, and explain what experimental action improves each one.
2. Every sensor disturbs what it measures. Discuss loading and back-action for one thermal, one electrical, and one mechanical measurement, estimating magnitudes and stating when correction is possible and when redesign is required.
