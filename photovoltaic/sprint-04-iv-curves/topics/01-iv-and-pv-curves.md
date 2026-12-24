# Topic 1 — I–V and P–V Curves: Reading the Knee

The current–voltage curve is the complete electrical portrait of a cell or module under stated irradiance and temperature. Current is plotted against voltage from short circuit (V = 0, I = I_sc) to open circuit (I = 0, V = V_oc). Between them the curve stays near I_sc while voltage rises, then bends sharply at the knee and falls to zero at V_oc. The power–voltage curve P = V × I rises from zero, peaks at the maximum-power point (V_mp, I_mp, P_mp), and returns to zero at V_oc. Sign conventions vary: generator convention plots delivered current as positive, as here; diode convention plots the same curve in the fourth quadrant. Stating the convention avoids sign errors when curves are fitted to models.

Key ratios locate the knee. For crystalline silicon, V_mp/V_oc is typically 0.80–0.86 and I_mp/I_sc 0.92–0.97, their product being the fill factor (PV-003 Topic 6). A module with V_oc = 49.7 V, I_sc = 13.9 A, V_mp = 42.5 V, I_mp = 13.4 A has ratios 0.855 and 0.964, whose product is FF = 0.825. Checking ratios against plausibility catches datasheet transcription errors and misread curves. The slopes at the ends carry resistance information: near I_sc the curve's slope dV/dI approximates −R_sh (shunt), near V_oc it approximates −R_s (series), the subject of Topics 3 and 4. A healthy curve is flat near I_sc and steep near V_oc; tilts at either end diagnose the corresponding resistance.

Curve shape encodes the diode exponential. Current stays near I_sc until forward bias becomes large enough for the diode term J_0 exp(V/V_T) to rival the photocurrent; then net current collapses over a voltage interval of a few V_T per cell — about 60 mV per decade of diode current. For a 72-cell module the knee width scales by 72: the transition occupies volts, not millivolts. This sharpness is why maximum-power tracking must hold voltage within a percent or two of V_mp to capture full power, and why operating a module directly into a fixed-voltage load such as a battery wastes energy unless voltages happen to match. It also explains the P–V curve's asymmetry: power falls gently on the low-voltage side of the peak and steeply on the high-voltage side, so trackers err slightly low in voltage when uncertain.

Partial shading and mismatch distort curves characteristically. A shaded cell in a string, bypassed by its diode, produces steps in the module I–V curve and multiple peaks in the P–V curve (PV-005). A tracker that hill-climbs from open circuit may settle on a local peak and surrender the global one; modern inverters periodically sweep the full curve to find the global maximum. Cracked cells, failed bypass diodes and hot spots each leave curve signatures, making I–V curve tracing a primary field diagnostic for strings: compare measured curve, corrected to reference irradiance and temperature, against the expected curve, and classify the deviation by shape — current loss, voltage loss, fill-factor loss, or steps.

Irradiance and temperature move the whole curve (Topics 5 and 6): irradiance mainly scales current, temperature mainly shifts voltage. A family of curves at several irradiances fans out from near a common V_oc region; a family at several temperatures slides along the voltage axis. Datasheets print these families, and reading them correctly — which curve, which condition, cell or module temperature — is a basic professional skill. The curve is always conditional: an I–V curve without irradiance, spectrum and temperature stated is a shape without a scale.

Measurement sweeps voltage or current and records pairs. Capacitive effects in large modules, sweep speed, and irradiance stability during the sweep all affect accuracy; flash testers sweep in milliseconds, field tracers in fractions of a second to seconds, during which clouds can distort the trace. Four-wire sensing removes lead resistance from the voltage reading. These measurement details return in Topic 8; the reading skill comes first: endpoints, knee, slopes, steps, and the plausibility ratios.

Curve families add the third dimension: conditions. A datasheet family at several irradiances shows current scaling with nearly common voltage; a family at several temperatures shows voltage sliding with nearly common current. Reading the wrong curve of a family — taking the 1000 W/m² curve for a 600 W/m² expectation — is a elementary but common sizing error. Field tracers overlay measured and expected curves after translation, and the eye is trained to classify deviation by where the curves separate: separation along the current axis at low voltage means irradiance, soiling or current loss; separation along the voltage axis near open circuit means temperature, cell count or voltage loss; separation only at the knee means resistance or mismatch. That visual classification, backed by endpoint numbers, is faster and often more reliable than any single parameter.

The P-V curve deserves equal attention because trackers live on it. Its peak is broad on the low-voltage side and steep on the high-voltage side, so small voltage errors below V_mp cost little while errors above cost rapidly. Multiple peaks from bypass action are visible on P-V while barely suggested on I-V. Plotting both curves for every diagnostic measurement, rather than reporting endpoints alone, preserves information that endpoints discard. Storage of full curve data, not just extracted parameters, allows reanalysis years later with better models — a data practice worth the trivial storage cost.

Curve data also feed degradation science. Repeated traces of the same string across years, translated consistently, show whether ageing arrives as current loss, voltage loss or fill-factor loss, each pointing to different mechanisms. A single trace is a snapshot; a trace archive is a medical record. Plants that commission with archived curves and repeat them at intervals can separate normal degradation from defects while warranties and insurance still respond. The reading skill of this topic is therefore an operations skill, not only a design skill.

> **Misconception:** The maximum-power point is at half of V_oc and half of I_sc, like a linear source. A solar cell is a near-current-source with a sharp knee; maximum power sits near 0.83 V_oc and 0.95 I_sc, and load matching rules from linear circuits do not apply.

## Worked examples

1. **Ratios and FF.** V_oc = 41.0 V, I_sc = 13.5 A, V_mp = 34.2 V, I_mp = 12.9 A. Ratios: 34.2/41.0 = 0.834; 12.9/13.5 = 0.956. FF = 0.797. P_mp = 34.2 × 12.9 = 441 W.
2. **Slope near V_oc.** Near open circuit, current falls from 4 A to 0 as voltage rises 48.9 to 49.7 V. Slope resistance ≈ ΔV/ΔI = 0.8/4 = 0.20 Ω, an estimate of module R_s plus diode dynamic resistance.
3. **Slope near I_sc.** Current falls from 13.9 A at 0 V to 13.7 A at 20 V. R_sh ≈ ΔV/ΔI = 20/0.2 = 100 Ω for the module.

## Exercises

1. V_oc = 49.7 V, I_sc = 13.9 A, FF = 0.825. Find P_mp. If V_mp = 42.5 V find I_mp and both ratios.
2. A curve shows I falling from 13.8 A at 0 V to 13.0 A at 30 V. Estimate R_sh and state whether it is healthy for a module (healthy R_sh typically hundreds of ohms).
3. Near V_oc, I falls 6 A to 0 while V rises 47.8 to 49.6 V. Estimate slope resistance.
4. P–V data: at V = 38, 40, 41.5, 43, 45 V, I = 13.4, 13.3, 13.15, 12.8, 11.9 A. Compute powers and identify V_mp among samples.
5. A 60-cell module has V_oc = 41.4 V. Find mean cell V_oc and knee transition width estimate using 60 mV/decade per cell over two decades.
6. A string curve shows two P–V peaks. State the likely cause and the tracker behaviour required.

## Solutions

1. P_mp = 0.825 × 49.7 × 13.9 = 570 W. I_mp = 570/42.5 = 13.4 A. Ratios: V 42.5/49.7 = 0.855; I 13.4/13.9 = 0.964; product 0.825, consistent.
2. R_sh ≈ 30/0.8 = 37.5 Ω — low for a module, indicating shunting or a measurement artefact.
3. ΔV/ΔI = 1.8/6 = 0.30 Ω.
4. P = 509, 532, 546, 550, 536 W. Sample maximum at 43 V (550 W); true V_mp near 42–43 V.
5. Cell V_oc = 41.4/60 = 0.69 V. Two decades × 60 mV × 60 cells = 7.2 V transition width.
6. Partial shading with bypass-diode conduction creating steps; tracker must perform periodic global sweeps, not only local hill-climbing.

## Essay prompts

1. Describe the I–V and P–V curves of a healthy module, locating endpoints, knee, slopes and ratios, and state what each feature diagnoses.
2. Curve shape as fault language: classify current loss, voltage loss, fill-factor loss and stepped curves by likely causes and confirming tests.
