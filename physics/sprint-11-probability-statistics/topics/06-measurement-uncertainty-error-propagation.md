# 6. Measurement Uncertainty and Error Propagation

You measure a plate: length 10.0 ± 0.1 cm, width 5.0 ± 0.1 cm. Area is 50 cm² — plus or minus what? The naive answers are ±0.2 (add the errors) or ±0.01 (multiply them). Both are wrong. The correct standard uncertainty is about ±1.1 cm². This topic derives the rules that produce that number. They are the daily arithmetic of experimental physics and engineering: every derived quantity — power from voltage and resistance, density from mass and volume, efficiency from input and output — inherits uncertainty from its inputs, and the inheritance follows calculus plus variance addition.

## Random versus systematic error

**Random error** fluctuates between repetitions: noise, reading jitter, small temperature wiggles. It is described by a standard deviation, and averaging n repetitions reduces its effect on the mean by √n (Topic 3). **Systematic error** biases every repetition the same way: a zero offset, a miscalibrated scale, a stretched tape. Averaging does nothing to it. Only calibration, a different method, or a correction removes it.

The distinction decides what to do next. If random error dominates, measure more or build a quieter instrument. If systematic dominates, more repetitions are wasted effort; find the bias. A result quoted as 10.30 ± 0.07 mm where ± is a standard error but the caliper reads 0.2 mm high is precisely wrong, and the small ± makes it worse, because it advertises confidence the measurement has not earned.

**Accuracy** is closeness to the true value (systematics hurt it). **Precision** is reproducibility (random error hurts it). Four combinations exist; the dangerous one is precise but inaccurate, because it looks trustworthy. **Resolution** is the smallest change the instrument displays; it sets a floor, not the uncertainty. A scale resolving 0.01 g in a draughty room may repeat only to ±0.2 g. Quote the repeatability you observed, not the digits the manufacturer printed.

Uncertainty notation: x = 10.30 ± 0.07 mm means, in this sprint, that 0.07 is one standard deviation (standard uncertainty) unless stated otherwise. Some fields quote 95% intervals, roughly ±2σ. Always state which. Significant figures follow the uncertainty: uncertainty to one or two significant figures, value rounded to the same decimal place. 10.300 ± 0.071 mm is acceptable; 10.3000 ± 0.07 is not.

> **Misconception:** "Error bars are the maximum possible error." Standard uncertainty is a standard deviation: for roughly normal errors, about 32% of repetitions fall outside ±1σ. If you need a hard bound (a part must fit, a bridge must hold), that is a tolerance or safety-factor calculation, not a standard uncertainty. Confusing the two either wastes money on overdesign or, worse, treats a 1σ number as a guarantee.

## Propagation for sums, products, powers

Let a computed quantity f depend on measured inputs. For small uncertainties, calculus linearizes: a change δx in x changes f by about (∂f/∂x)δx, where ∂f/∂x is the partial derivative (rate of change of f with x, other inputs held fixed). Independent random uncertainties then add in quadrature:

σ_f² = (∂f/∂x)²σ_x² + (∂f/∂y)²σ_y² + ...

This one formula generates all the special cases.

**Sums and differences:** f = x + y or x − y gives σ_f = √(σ_x² + σ_y²). Absolute uncertainties add in quadrature. Example: 10.0 ± 0.3 plus 20.0 ± 0.4 gives 30.0 ± 0.5, since √(0.09+0.16) = 0.5. Difference 20.0 − 10.0 = 10.0 ± 0.5 as well; subtraction does not subtract uncertainty. This is why measuring a small difference of two large quantities is treacherous: 1000 ± 1 minus 999 ± 1 is 1 ± 1.4, a 140% relative uncertainty from 0.1% measurements.

**Products and quotients:** relative uncertainties add in quadrature. For f = xy, (σ_f/f)² = (σ_x/x)² + (σ_y/y)². Plate example: relative uncertainties 0.1/10 = 1% and 0.1/5 = 2%. Combined: √(1² + 2²)% = √5% ≈ 2.24%. Area 50 cm² × 0.0224 ≈ 1.1 cm². Matches the opening claim. Note the larger relative error dominates: improving the length measurement barely helps until width improves. Error budgets should be spent on the dominant term.

**Powers:** f = xⁿ gives relative uncertainty |n| times that of x. Area from one side, A = L²: 1% in L becomes 2% in A. Volume from diameter, V ∝ d³: 1% becomes 3%. Pendulum period T ∝ √L: 1% in L becomes 0.5% in T — and inverting, g = 4π²L/T² has relative uncertainty √((σ_L/L)² + (2σ_T/T)²): timing counts double, so time many swings and divide.

Worked example: power P = V²/R with V = 12.0 ± 0.12 V (1%) and R = 4.0 ± 0.04 Ω (1%). P = 144/4 = 36 W. Relative uncertainty: √((2×1%)² + (1%)²) = √5% ≈ 2.24%, so σ_P ≈ 0.81 W. Report P = 36.0 ± 0.8 W. Check by extremes: V high, R low gives 12.12²/3.96 ≈ 37.1 W, about 1.1 W up — larger than σ, as expected, since extremes combine worst cases rather than typical ones.

Worked example: density ρ = m/V, m = 100.0 ± 0.5 g (0.5%), V = 50.0 ± 0.5 cm³ (1%). ρ = 2.00 g/cm³, relative uncertainty √(0.25 + 1)% ≈ 1.12%, σ ≈ 0.022 g/cm³. Report 2.00 ± 0.02 g/cm³. The volume term dominates; a better balance would be wasted money.

## Correlated errors and worst-case bounds

Quadrature assumes independence. If x and y share a systematic (same miscalibrated instrument), errors move together and add linearly, not in quadrature: σ_f = |∂f/∂x|σ_x + |∂f/∂y|σ_y as a worst case. Example: length and width measured with a tape stretched 1%: area is biased 2%, full stop. No √2 discount. When in doubt about correlation, the linear sum is the conservative bound; quadrature is the typical random case. State which you used. Engineering safety calculations often deliberately use worst-case stacking for tolerances, while physics results quote quadrature standard uncertainties. Both are legitimate; mixing them silently is not.

## Designing a measurement

Propagation runs backwards as a design tool. Target: density to 1%. Volume contributes 1% already, so mass must be far better than 1% and volume must improve; no balance upgrade fixes it. Target: g to 0.1% via pendulum. Need σ_L/L and 2σ_T/T each well under 0.1%: L = 1 m to better than 1 mm, and timing: T ≈ 2 s, need σ_T under 1 ms per period — impossible by hand for one swing, easy by timing 100 swings (200 s) to 0.1 s, giving σ_T/T = 0.1/200 = 0.05%. The formula tells you the method before you touch equipment. That is the practical payoff of this topic: decide where precision must come from, then spend effort only there.

Also record raw data, units, instrument, and conditions. An uncertainty without provenance cannot be checked, combined, or trusted later — including by you in three months.

## Exercises

1. x = 30 ± 0.4, y = 12 ± 0.3. Find x + y and x − y with uncertainties.
2. Rectangle 20.0 ± 0.2 cm by 10.0 ± 0.1 cm. Find area and σ_area.
3. V = IR, I = 2.00 ± 0.02 A, R = 6.0 ± 0.12 Ω. Find V and σ_V.
4. Sphere volume from diameter d = 10.0 ± 0.1 cm (1%). Relative uncertainty in volume? (V ∝ d³.)
5. g = 4π²L/T², L = 1.000 ± 0.002 m, T = 2.00 ± 0.01 s. Find g and relative σ_g.
6. Two masses 500 ± 2 g and 498 ± 2 g. Difference and its uncertainty; relative uncertainty of the difference.
7. Speed v = distance/time: 100.0 ± 0.5 m in 20.0 ± 0.2 s. Find v, σ_v.
8. A result is 9.8765 ± 0.04. Rewrite with correct significant figures. A second is 1234 ± 56: rewrite.

## Solutions

1. Sum 42 ± 0.5 (√(0.16+0.09) = 0.5). Difference 18 ± 0.5.
2. Area 200 cm². Relative: 1% and 1%, combined √2% ≈ 1.41%, σ ≈ 2.8 cm². Report 200 ± 3 cm².
3. V = 12.0 V. Relative: I 1%, R 2%, combined √5% ≈ 2.24%, σ_V ≈ 0.27 V. Report 12.0 ± 0.3 V.
4. Relative σ_V = 3 × 1% = 3%.
5. g = 4π²×1/4 = π² ≈ 9.87 m/s². Relative: L 0.2%, T 0.5% doubled to 1%; combined √(0.04+1)% ≈ 1.02%. σ_g ≈ 0.10 m/s². Timing dominates.
6. Difference 2 ± √(4+4) = 2 ± 2.8 g. Relative uncertainty about 140%: the difference is barely detected.
7. v = 5.00 m/s. Relative: 0.5% and 1%, combined √1.25% ≈ 1.12%, σ_v ≈ 0.056 m/s. Report 5.00 ± 0.06 m/s.
8. 9.88 ± 0.04. And 1230 ± 60 (uncertainty to one significant figure, value rounded to tens). 1234 ± 56 with two-figure uncertainty is also defensible if stated.

## Essay prompts

1. Why do independent uncertainties add in quadrature rather than linearly, and what physical fact about random errors makes cancellation partial rather than complete?
2. What would break if a shared systematic error were treated as independent random errors in a safety calculation?
3. Explain to a shopkeeper why weighing a small item as the difference of two large weights on a coarse scale gives a poor result, and what to do instead.

## Summary

Random error averages down as √n; systematic error does not. Propagation: σ_f² = Σ(∂f/∂x)²σ_x² for independent inputs — absolute uncertainties in quadrature for sums, relative for products, multiplied by the exponent for powers. Correlated errors add linearly as a worst case. Used backwards, propagation is a design tool that shows which measurement deserves effort.

What you can now do: propagate uncertainties through sums, products, quotients, and powers; identify the dominant term; report values with consistent significant figures; design a measurement to a target precision.

Forward link: least-squares fitting (Topic 7) is propagation for whole datasets; uncertainty budgets govern every physics experiment and engineering tolerance stack-up you will meet.
