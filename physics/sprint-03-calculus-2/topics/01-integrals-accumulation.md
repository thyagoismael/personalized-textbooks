# 1. Integrals as accumulation

A water tank is filling. A flow meter reads litres per minute, and the reading keeps changing: 4 L/min now, 6 L/min a minute later, 3 L/min after that. Question: how many litres entered the tank in 10 minutes? No single reading answers it. You need to add up rate × time over many small intervals. That adding-up process, taken to the limit of very small intervals, is the **integral**. Derivatives (PHYS-002) split change into an instantaneous rate. Integrals run the film backwards: they accumulate a rate into a total. Almost every quantity an engineer totals — energy from power, distance from speed, charge from current, work from force — is an integral.

## 1.1 Rate times time, in slices

If the flow were constant at 5 L/min for 12 minutes, the volume is 5 × 12 = 60 litres. Rate × time = amount. Units confirm it: (L/min) × min = L.

When the rate changes, slice the time into short pieces where the rate is nearly constant. In each slice, amount ≈ rate × slice width. Add the slices. Shorter slices give a better answer, because the rate has less room to change inside one slice.

Worked example. A cart's speed is measured each second: at t = 0, 1, 2, 3, 4 s the speeds are 0, 2, 4, 6, 8 m/s. Estimate the distance travelled in 4 s using 1-second slices.

Using the speed at the **start** of each slice (the left endpoint): distance ≈ 0×1 + 2×1 + 4×1 + 6×1 = 12 m. Using the speed at the **end** of each slice (right endpoint): 2 + 4 + 6 + 8 = 20 m. The speed is increasing, so the left estimate is too small and the right estimate too big. The true distance lies between 12 m and 20 m. In fact the speed follows v = 2t, and the true distance is 16 m — exactly halfway. Check by size: average speed over the trip is about 4 m/s, times 4 s is 16 m. Consistent.

This slice-and-add estimate is called a **Riemann sum**, after Bernhard Riemann. Formally: divide the interval from a to b into n slices of width Δx = (b − a)/n. Pick a sample point in each slice. The sum Σ f(sample) × Δx approximates the accumulation. The symbol Σ (capital sigma) means "add up all the terms".

## 1.2 The definite integral

As the slices get thinner (n → ∞, Δx → 0), the Riemann sum approaches a limit, provided the function is reasonably behaved. That limit is the **definite integral**:

$$ ∫_a^b f(x) dx $$

Read it as "the integral of f from a to b". The parts: f(x) is the **integrand** (the rate being accumulated), a and b are the **limits of integration** (start and end), and dx stands for an infinitesimally thin slice width. The integral sign ∫ is a stretched S, for "sum".

The definite integral is a **number**, with units equal to (units of f) × (units of x). Speed (m/s) integrated over time (s) gives metres. Power (kW) over time (h) gives kWh — the unit on an electricity bill is literally an integral. Current (A = C/s) over time gives charge (C).

## 1.3 Area under the curve — and its trap

If you plot f(x) against x, each term f(sample) × Δx is the area of a thin rectangle: height f, width Δx. So the integral equals the **signed area** between the curve and the x-axis from a to b. Area above the axis counts positive. Area below counts negative.

Worked example. ∫₀³ 4 dx: the graph is a horizontal line at height 4, so the area is a 3 × 4 rectangle: 12. No calculus needed; geometry is a valid integration method.

Worked example with sign. A tank drains at a constant 2 L/min, written as flow rate f = −2 L/min (negative means leaving). Over 5 minutes: ∫₀⁵ (−2) dt = −10 L. The tank lost 10 litres. The geometric area between curve and axis is 10, but the integral is −10, because the accumulation is negative. If you want total volume moved regardless of direction, integrate |f| instead.

> **Misconception:** "The integral is the area, so it can never be negative." Wrong. The integral is *signed* area, i.e. net accumulation. A cart that drives 10 m forward then 10 m back has displacement (integral of velocity) zero, but odometer distance (integral of speed, |v|) 20 m. Confusing the two is a classic physics error. Always ask: do I want net change, or total traffic?

## 1.4 Properties you will use constantly

These follow directly from the slice picture:

| Property | Meaning |
|---|---|
| ∫_a^b f(x) dx = −∫_b^a f(x) dx | Running backwards negates accumulation |
| ∫_a^a f(x) dx = 0 | No interval, no accumulation |
| ∫_a^c f(x) dx = ∫_a^b f(x) dx + ∫_b^c f(x) dx | Split the interval anywhere |
| ∫_a^b [f(x) + g(x)] dx = ∫_a^b f(x) dx + ∫_a^b g(x) dx | Accumulations add |
| ∫_a^b k·f(x) dx = k ∫_a^b f(x) dx | Constant factor pulls out |

Worked example. Suppose ∫₀⁵ f(x) dx = 17 and ∫₀² f(x) dx = 6. Then ∫₂⁵ f(x) dx = 17 − 6 = 11, by splitting. And ∫₅⁰ f(x) dx = −17. No formula for f(x) needed.

## 1.5 Estimating from data: why this topic matters first

In real work you often have measurements, not formulas: a flow meter log, a power meter reading every minute, a speedometer trace. The integral is then estimated by a Riemann sum or its cousin the **trapezoidal rule**, which averages the left and right heights of each slice. For the cart example, the trapezoidal estimate is (12 + 20)/2 = 16 m, exact here because speed grew linearly.

Worked example. A solar panel's output power is logged hourly: 0.2, 0.8, 1.4, 1.8, 1.6 kW at 8:00–12:00. Energy from 8:00 to 12:00 by trapezoids (Δt = 1 h): average heights per hour are (0.2+0.8)/2 = 0.5, (0.8+1.4)/2 = 1.1, (1.4+1.8)/2 = 1.6, (1.8+1.6)/2 = 1.7 kW. Sum × 1 h = 4.9 kWh. Size check: peak 1.8 kW over 4 h caps energy at 7.2 kWh; 4.9 is below that and plausible. This is how data loggers, smart meters, and battery monitors actually compute totals.

One warning: an estimate is only as good as the sampling. If the power spiked between hourly readings, the sum misses it. Finer slices, better integral — in measurement as in mathematics.

> **Misconception:** "Integrals are only for finding areas in geometry problems." Area is the picture, not the purpose. The purpose is accumulation of a rate. Area is what you get when both axes happen to be lengths. When the axes are kW and hours, the "area" is energy, and nobody cares about the geometric shape.

## Exercises

1. Speeds at t = 0, 1, 2, 3, 4 s are 0, 2, 4, 6, 8 m/s. Compute the left-endpoint and right-endpoint Riemann sums with Δt = 1 s, and state which is too big, which too small, and why.
2. A pump delivers a constant 5 L/min. How much water in 12 minutes? Write it as an integral and check the units.
3. Evaluate by geometry: (a) ∫₀³ 4 dx, (b) ∫₀⁴ (x) dx (triangle), (c) ∫₋₂² 3 dx.
4. A tank's net flow rate is −2 L/min for 5 minutes. Compute the integral and interpret the sign. What integral gives total volume moved?
5. Estimate ∫₀² x² dx with n = 2 slices (Δx = 1), left and right endpoints. The true value is 8/3 ≈ 2.67. Confirm it lies between your estimates.
6. Estimate ∫₀⁴ (x + 1) dx with n = 2 midpoint slices (sample at x = 1 and x = 3). Compare with the exact value 12.
7. A current of 2 A flows for 30 s. How much charge passes? If instead the average current over 20 s is 1.5 A, how much charge? State units at each step.
8. Given ∫₀⁵ f(x) dx = 17 and ∫₀² f(x) dx = 6, find ∫₂⁵ f(x) dx and ∫₅⁰ f(x) dx. Name the property used in each.

## Solutions

1. Left: (0+2+4+6)×1 = **12 m**, too small because speed rises within each slice, so the starting speed understates the slice average. Right: (2+4+6+8)×1 = **20 m**, too big for the mirror reason. True value 16 m lies between.
2. ∫₀¹² 5 dt = 5 × 12 = **60 L**. Units: (L/min)(min) = L.
3. (a) Rectangle 3×4 = **12**. (b) Triangle base 4, height 4: ½·4·4 = **8**. (c) Width 4, height 3: **12**.
4. ∫₀⁵ (−2) dt = **−10 L**: net loss of 10 L. Total moved: ∫₀⁵ |−2| dt = **10 L**.
5. Left: f(0)·1 + f(1)·1 = 0 + 1 = **1**. Right: f(1) + f(2) = 1 + 4 = **5**. True 2.67 is between 1 and 5. (x² is increasing, so left underestimates, right overestimates.)
6. Midpoints: f(1) = 2, f(3) = 4, Δx = 2: (2+4)×2 = **12**. Exact, because for a straight-line function the midpoint height equals the slice average.
7. Q = ∫ I dt = 2 A × 30 s = **60 C** (A = C/s, so A·s = C). Average case: 1.5 × 20 = **30 C**.
8. ∫₂⁵ = 17 − 6 = **11** (splitting). ∫₅⁰ = **−17** (reversal negates).

## Essay prompts

1. Why does making slices thinner improve a Riemann sum, and what could still make the estimate wrong in a real measurement even with many slices?
2. What would break if integrals counted area below the axis as positive? Give a physical situation where the sign carries essential information.
3. Explain to a shopkeeper what an integral is, using his electricity bill (kWh) and a varying power draw. No formulas allowed in the first three sentences.

## Summary

The definite integral ∫_a^b f(x) dx is the limit of Riemann sums: rate × slice width, added up. It is net accumulation, pictured as signed area, with units (units of f) × (units of x). Splitting, reversing, and pulling out constants are free. From data, estimate it with slices or trapezoids and sanity-check the size.

**What you can now do:** set up an accumulation as an integral, estimate it from a table of measurements, interpret its sign and units, and use the basic properties.

**Used later in:** every physics topic that totals a rate — work, impulse, charge, energy (mechanics, circuits); Topic 2 gives the exact computation tool.
