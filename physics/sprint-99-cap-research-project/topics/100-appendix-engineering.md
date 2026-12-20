# Appendix — Research Practice in Engineering

Curiosity reading, not evaluated. One subsection per topic.

## A.1 Choosing questions that can be answered

Engineering research begins with a requirement that can be tested: a bridge deck deflecting less than span/800 under design load, a battery retaining 80 percent capacity after 1000 cycles. Vague goals ("make it stronger") become specifications with numbers, ranges, and pass criteria — the same discipline as a testable research question, with money attached to ambiguity.

## A.2 Literature and standards as prior results

Engineers survey not only papers but standards, datasheets, and failure reports. A bearing rated for 20,000 hours at a stated load is a prior result with conditions attached; using it outside those conditions — higher temperature, contaminated lubricant — repeats the error of quoting a value without its domain.

## A.3 Controls in product testing

Accelerated life testing varies temperature or voltage to speed failure, holding other factors controlled. If humidity drifts with the temperature chamber setting, the two are confounded and the lifetime model inherits the confusion. Randomised test order and blocked batches are standard defences in reliability laboratories.

## A.4 Models with stated domains

A finite-element model of a bracket may use 200,000 elements and still be wrong if boundary conditions misrepresent the bolted joint. Convergence studies — refining the mesh until peak stress changes by under, say, 2 percent — are the engineering form of step-size checks. The model is trusted inside its validated domain and treated as extrapolation outside it.

## A.5 Design of experiments in manufacturing

Factorial designs optimise processes: injection-moulding temperature, pressure, and cooling time at two levels each give 8 corner conditions, revealing interactions that one-variable-at-a-time tuning misses. A 2³ design with 3 replicates is 24 runs — often cheaper than weeks of sequential guessing, and it estimates effects with known precision.

## A.6 Measurement systems and uncertainty budgets

A coordinate measuring machine may resolve 0.1 micrometres while the part itself expands about 12 micrometres per metre per degree Celsius for steel. Temperature control then dominates the uncertainty budget, exactly as volume dominated the density example: the dominant term decides where effort pays.

## A.7 Analysis, margins, and honest nulls

Structural safety factors, commonly 1.5 on load in some contexts, are institutionalised uncertainty margins. A test programme that finds no failures in 30 samples has not proved perfection; it has bounded the failure rate, roughly below 10 percent at 95 percent confidence by the rule of three (3/30). Null results quantify limits in engineering as in physics.

## A.8 Reports that other engineers can build on

A test report that omits calibration state, ambient conditions, or software version cannot be reproduced, however elegant its conclusions. Drawings, revision numbers, and raw data archives serve the same traceability function as the reproducibility checklist: the next team must be able to rerun, audit, and extend the work.

## Closing note

Independent research and professional engineering share one core habit: state the question numerically, respect uncertainties, and leave a record that a sceptical reader can check. The scale changes; the discipline does not.
