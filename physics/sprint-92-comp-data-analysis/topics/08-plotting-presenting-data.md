# Topic 8 — Plotting and Presenting Data

Analysis is not finished when the numbers are computed. It is finished when another person can see what was measured, how well, what was concluded, and why the conclusion follows — and can check it. Presentation is therefore part of the science, not decoration after it. A plot can reveal in one glance the curvature, outlier, or drift that a table of numbers conceals; it can also lie, through truncated axes, hidden error bars, and cherry-picked ranges. This final topic covers honest plotting, significant figures, and reporting results so that they can be reused.

## What a good plot shows

Every data plot should have labelled axes with units, a scale that shows the data without exaggerating or hiding variation, and error bars whose meaning is stated. Points should be distinguishable from model curves: markers for data, a line for the fit, and ideally a band or stated uncertainties for the fit parameters. If error bars are smaller than the markers, say so in the caption rather than omitting them silently.

Choose scales deliberately. Linear scales suit most relationships; logarithmic scales suit quantities spanning orders of magnitude and turn power laws into straight lines and exponentials into lines on a semi-log plot. A logarithmic axis cannot show zero or negative values, and error bars on it become asymmetric — correctly so, since equal relative errors are equal distances on a log scale. Bar charts should start at zero, because bar length encodes value; line and scatter plots may start elsewhere when the variation of interest is small compared with the mean, but the axis limits must then be clearly visible, since a truncated axis can make a 1 percent wiggle look like a collapse.

Never connect measured points with straight line segments unless interpolation between them is physically meaningful; the segments invent data between points and the eye follows them as if they were a model. Show the fitted model as the line instead. When several datasets share a plot, use distinct markers as well as colours, so the figure survives black-and-white printing and colour-vision differences.

## Residual plots

The single most informative companion to any fit is a residual plot: normalised residuals (y_i − f_i)/σ_i against x_i, with a horizontal line at zero and guides at ±1 and ±2. Good fits show structureless scatter with typical magnitude 1. Curvature reveals a wrong model shape; a slope reveals a missing trend; a funnel reveals uncertainties that grow with y but were treated as constant; a single point at 5 reveals an outlier demanding investigation. Plotting residuals on the same x scale directly beneath the main plot, sharing the axis, is standard practice in careful work. A fit reported without residuals asks for trust; a fit with residuals earns it.

Histograms deserve the same care. Bin width is a choice that shapes appearance: too wide hides structure, too narrow amplifies noise. Counts in bins carry Poisson uncertainties √count, which should be shown when bins are compared with a model. For comparing a histogram with a smooth model, plot the model as a curve normalised to the same total, and consider a residual panel beneath.

## Significant figures and rounding

Uncertainty decides how many digits a result may carry. The convention: quote the uncertainty to one significant figure, or two when its leading digit is 1 or when the extra digit matters for further calculation, and round the value to the same decimal place. Thus 9.832 ± 0.016 m/s², not 9.83194 ± 0.01579. The extra digits are not precision; they are noise dressed as precision, and they mislead every downstream user. During calculation, keep extra digits to avoid rounding error, and round only at the end.

Scientific notation removes ambiguity: 1.20 × 10³ has three significant figures, while 1200 might have two, three, or four. Units belong with every number, in tables in the column heading, and a value without units is an unfinished measurement. When results are compared, state differences in both absolute terms and standard deviations: "0.20 ± 0.07 higher, a 2.8σ tension" carries more information than either half alone.

## Reporting a result completely

A reusable result states: the value and uncertainty, with random and systematic components separated when both matter; what the uncertainty means, for example one standard deviation or a 95 percent interval; the number of measurements and the method; the model fitted, with χ² and degrees of freedom; and any data excluded, with reasons. Example: "From 40 timings, g = 9.81 ± 0.01 (random) ± 0.02 (systematic) m/s², where the systematic is dominated by length calibration; a linear fit of T² against L gave χ² = 6.2 for 6 degrees of freedom; no data were excluded." A reader can combine that with other work, challenge it, or reproduce it. Compare "g was found to be about 9.81", which can only be believed or ignored.

Tables should carry the same discipline: column headings with units, uncertainties aligned with values, and enough digits to reproduce the analysis but no more. Raw data should be preserved and, where possible, shared in machine-readable form with the analysis code. Reproducibility is not bureaucratic overhead; it is how errors — including one's own — get found.

## Avoiding misleading presentation

The catalogue of graphical sins is short and worth memorising. Truncated bar-chart axes exaggerate differences. Dual axes with arbitrary scales manufacture correlations. Smoothing data before plotting hides scatter and invents trends. Selecting the time window, energy range, or subset that looks cleanest, without disclosure, is cherry-picking. Omitting error bars, or showing standard errors where standard deviations belong (Topic 2), inflates apparent consistency. Each sin has the same structure: a choice, invisible to the reader, that steers the conclusion. The antidote is disclosure: state choices, show all the data, and let the figure argue honestly. A useful self-test is to ask whether the plot would look the same if the result had come out against your hopes. If not, presentation is doing work that evidence should do.

Colour and design serve clarity or they serve nothing. Use colour to distinguish datasets, not to decorate; keep backgrounds plain; make fonts large enough to read at final size; and ensure the figure stands alone with its caption, since readers often meet figures before text.

> **Misconception:** Presentation is cosmetic, applied after the real analysis, so choices like axis limits and error-bar definitions do not affect conclusions. They demonstrably do: the same data with a truncated axis, omitted residuals, or SEM bars instead of standard deviations persuade readers of effects the numbers do not support. The presenter chooses what the reader sees, and that choice is part of the evidence. A second misconception: more digits mean more rigour. Digits beyond the uncertainty are fictitious precision, and quoting them signals that the uncertainty was not understood.

## Worked examples

**Example 1 — Rounding a result.** A fit returns slope b = 1.99034 with σ_b = 0.09487. Round the uncertainty to one significant figure, 0.09, or two since the leading digit is 9 and one figure suffices: b = 1.99 ± 0.09. Had σ_b been 0.01487, two figures would be kept: b = 1.990 ± 0.015. The value is always rounded to the decimal place of the last uncertainty digit. Reporting 1.99034 ± 0.09487 claims knowledge of the fifth decimal that the experiment never had.

**Example 2 — The truncated axis.** Two groups measure means 100.0 and 101.0, each with standard error 0.8. A bar chart starting at 99 makes the second bar look twice as tall as the first, suggesting a dramatic difference. Starting at zero, the bars look nearly equal, which matches the statistics: the difference is 1.0 ± 1.13, under 1σ. The honest figure shows points with error bars on a scale that displays the uncertainty, and the caption states the difference and its significance numerically.

**Example 3 — Reading a residual plot.** A linear fit gives χ²/ν = 1.1, apparently fine, but normalised residuals run −1.5, −0.8, +0.2, +0.9, +1.4, +0.8, +0.1, −0.7, −1.3 across the x range: negative at both ends, positive in the middle. That arch is the signature of curvature the straight line cannot capture, even though χ² passed. The correct response is a quadratic term or a better model, tested by Δχ² as in Topic 6 — a conclusion invisible in the headline χ² and obvious in the residuals.

## Exercises

1. Round each result properly: (a) 12.3456 ± 0.234; (b) 0.004567 ± 0.000123; (c) 98765 ± 1234, using scientific notation.
2. A plot shows data points joined by straight segments with no model curve and no error bars. List three things wrong and how to fix each.
3. When is a logarithmic axis appropriate, and what happens to error bars and to zero on such an axis?
4. Residuals grow systematically in magnitude with x while staying centred on zero. What does this indicate, and what should change in the fit?
5. Write a complete one-sentence report of this result: 25 measurements, mean current 2.418 A, random uncertainty of the mean 0.017 A, systematic uncertainty 0.010 A from calibration, no exclusions.
6. A colleague shows a bar chart of two means, 50.2 and 50.6, with axis starting at 50 and no error bars, claiming a large improvement. The standard errors are 0.4 each. Critique the figure and the claim quantitatively.

### Solutions

1. (a) 12.3 ± 0.2. (b) Uncertainty 0.00012 to two figures since it begins with 1: 0.00457 ± 0.00012. (c) 9.88 × 10⁴ ± 0.12 × 10⁴, or (9.88 ± 0.12) × 10⁴.
2. Segments invent interpolated data: remove them or show the fitted model. Missing error bars hide precision: add them and define them in the caption. Without a model curve the reader cannot judge agreement: overlay the fit and add a residual panel.
3. When data span orders of magnitude or the law is a power law or exponential. Zero and negative values cannot appear. Symmetric relative errors become asymmetric bars, longer downward, which correctly represents multiplicative uncertainty.
4. Uncertainties increase with x, so constant σ_i weights are wrong; large-x points are overweighted. Model σ as a function of x or y, refit with correct weights, and re-examine residuals.
5. Example: "From 25 measurements with no exclusions, the mean current is 2.418 ± 0.017 (random) ± 0.010 (systematic) A, uncertainties being one standard deviation and the systematic dominated by meter calibration."
6. The truncated axis exaggerates a 0.4 difference into a visually large effect, and omitted error bars hide that each mean carries ±0.4. The difference is 0.4 ± √(0.4² + 0.4²) = 0.4 ± 0.57, about 0.7σ: no evidence of improvement. Redraw from zero or as points with error bars, and state the difference with its uncertainty.

## Essay prompts

1. "A figure is an argument." Discuss how plotting choices — scales, error bars, residuals, data selection — argue for conclusions, and develop criteria distinguishing persuasive honesty from misleading presentation.
2. Reproducibility requires reporting values, uncertainties, methods, exclusions, and ideally raw data and code. Explain what each element protects against, using failures from earlier topics: hidden systematics, outlier deletion, and overstated precision.
