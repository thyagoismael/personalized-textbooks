# Appendix — Data Analysis in Engineering

Curiosity reading, not evaluated. One subsection per topic.

## A.1 Error budgets in instruments

Every serious instrument ships with an uncertainty budget: calibration accuracy, drift per degree, noise floor, resolution. A digital multimeter specified at ±(0.05 percent of reading + 3 digits) is stating a systematic limit; averaging its readings cannot beat that limit. Engineers design so the dominant term is the cheapest to reduce, exactly the quadrature logic of Topic 1.

## A.2 Statistics in quality control

Manufacturing uses mean and standard deviation as control signals. A process with output standard deviation σ is kept centred so specification limits sit at least 3σ away, giving defect rates near 0.27 percent; Six Sigma programmes push limits to 6σ, about 3.4 defects per million after allowing for drift. Control charts plot sample means with standard-error limits to detect drift before defects occur.

## A.3 Propagation in tolerance design

Mechanical tolerances stack up through assemblies just as errors propagate. Worst-case design adds tolerances linearly; statistical tolerancing adds them in quadrature, assuming independent variation, and can halve required part precision. Safety-critical joints use worst-case; mass-produced consumer goods use statistical stack-up with process monitoring to keep the independence assumption honest.

## A.4 Combining sensors

Navigation systems fuse many sensors — satellite positioning, inertial units, wheel encoders — by inverse-variance weighting generalised to correlated errors: the Kalman filter. Each sensor contributes according to its current uncertainty, and shared error sources are modelled explicitly, because treating correlated sensors as independent is how fused estimates become confidently wrong.

## A.5 Calibration curves

Sensor calibration is least-squares fitting in production: known inputs, measured outputs, a fitted line or polynomial stored in firmware. Slope and intercept uncertainties become part of every later measurement made with that sensor. Recalibration intervals are set by drift rates so systematic error stays within budget between calibrations.

## A.6 Model selection in practice

Choosing between a linear and quadratic sensor model, or between one and two exponentials in a battery discharge curve, is model comparison with costs attached: extra parameters need extra calibration data and can behave badly outside the fitted range. Information criteria and cross-validation are used to keep models as simple as the data justify.

## A.7 Hypothesis tests in industry

A/B tests, acceptance sampling, and clinical trials are hypothesis testing with money or health at stake. Sample sizes are computed in advance from required power; stopping early because results look significant inflates false positives exactly as the look-elsewhere effect predicts. Pre-registered analysis plans exist to keep p-values meaningful.

## A.8 Dashboards and honest display

Engineering dashboards fail the same way paper plots do: truncated axes exaggerate, missing uncertainty hides risk, and averaged curves conceal outliers that signal faults. Good monitoring displays show raw points, control limits, and residuals from expected behaviour, so anomalies are visible rather than smoothed away.

## Closing note

Data analysis is where measurement becomes knowledge. The mathematics is modest; the discipline — honest uncertainties, checked models, disclosed choices — is the whole craft, in the laboratory and everywhere else numbers are used to decide.
