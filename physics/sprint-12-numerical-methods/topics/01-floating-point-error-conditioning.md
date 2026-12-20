# 1. Floating Point, Error and Conditioning

A shop scale reads 10.00 kg for a sack whose true mass is 9.98 kg. The error is 0.02 kg. Is that large? Against 10 kg, no: 0.2%. Against a 0.05 kg dose of medicine, the same 0.02 kg would be 40% and dangerous. Numerical methods begins with this distinction. A computer almost never stores the exact real number you mean, and an algorithm almost never produces the exact mathematical answer. The skill is not pretending otherwise. The skill is bounding the error, knowing which digits you may trust, and noticing when a problem itself amplifies small errors so much that no algorithm can save you. Every later topic in this sprint — root finding, integration, linear systems, ODE solvers — is, underneath, a negotiation with error.

## Absolute and relative error

Let x be the exact value and x̂ (read "x-hat") the approximation. The **absolute error** is |x̂ − x|. The **relative error** is |x̂ − x| / |x|, for x ≠ 0. Relative error is dimensionless; multiply by 100 for a percentage. For the sack: absolute error 0.02 kg, relative error 0.02/9.98 ≈ 0.002, or 0.2%.

Which one matters depends on the use. A bridge clearance cares about absolute metres. A resistor value, a salary percentage, a growth rate care about relative size. Near zero, relative error explodes or becomes meaningless: approximating 0.000001 by 0.000002 has tiny absolute error and 100% relative error. Always state which error a tolerance refers to. "Accurate to 10⁻⁶" is an incomplete sentence until you say absolute or relative, and in what units.

A related idea is **significant digits**: roughly, the number of decimal digits that are correct. Relative error near 10⁻⁶ means about six correct significant digits. A calculator showing fifteen digits is displaying arithmetic, not knowledge. If your input data had three reliable digits, digits four to fifteen of the output are decoration.

## How floating point stores numbers

A **floating-point number** is stored like scientific notation in binary: a sign, a mantissa (fraction) with a fixed number of bits, and an exponent that scales it by a power of two. The standard double-precision format ("double", Python's float) uses 64 bits: 1 sign bit, 11 exponent bits, 52 stored mantissa bits, giving about 15–16 decimal digits of precision. The spacing between neighbouring representable numbers near 1 is the **machine epsilon**, ε ≈ 2.22×10⁻¹⁶ = 2⁻⁵². Near a general x, the spacing is about ε|x|: relative spacing is roughly constant, absolute spacing grows with magnitude. Near 1000 the spacing is about 1.14×10⁻¹³; near 10¹⁶ it is 2, so 10¹⁶ + 1 rounds back to 10¹⁶. Adding a cent to a national debt in double precision literally does nothing.

Two consequences follow. First, most decimal fractions are not exact in binary, just as 1/3 is not exact in decimal. In Python, 0.1 + 0.2 gives 0.30000000000000004, not 0.3, because 0.1, 0.2 and 0.3 are each rounded to the nearest binary fraction. The error, about 5.6×10⁻¹⁷, is at machine level and normally harmless — unless you test equality. Never test computed floats with ==. Test |a − b| ≤ tolerance, with a tolerance chosen for the problem's scale.

Second, every arithmetic operation rounds its result to the nearest representable number, introducing a relative error of at most about ε/2 per operation. This is **roundoff error**. It is tiny per step, but algorithms do millions of steps, and some operations amplify it. The other main source is **truncation error**: the error from replacing an infinite process by a finite one — stopping a series, using a finite step size h, iterating finitely many times. Truncation error is usually the larger one and the one you control by choosing h or the iteration count. Roundoff is the floor below which you cannot push.

## Cancellation: where digits die

> **Misconception:** "Computers are precise, so if I use a correct formula, the answer is accurate." Wrong. A mathematically correct formula can be numerically terrible. Subtracting two nearly equal numbers — **catastrophic cancellation** — destroys significant digits, because the leading digits, which carried the precision, cancel and leave mostly rounding noise.

Example. Compute √(x+1) − √x for x = 10⁸. The exact value is about 1/(2√x) = 5×10⁻⁵. Directly in double precision you get about 5.0000006×10⁻⁵, already wrong in the seventh digit, because √x ≈ 10000.00005 and its stored value has absolute rounding error around 10⁻¹², which is large compared with the difference 5×10⁻⁵. At x = 10¹⁴ the direct result is about 5.03×10⁻⁸ instead of 5.00×10⁻⁸: barely one correct digit. The fix is algebra: multiply by the conjugate,

√(x+1) − √x = 1 / (√(x+1) + √x),

which adds instead of subtracting and keeps full precision. Same mathematics, completely different numerics. Remember the pattern: when a formula subtracts nearly equal quantities, look for a reformulation that does not. This returns in quadratic roots, in finite differences (Topic 3), and in statistics.

## Conditioning: when the problem itself is sensitive

Some problems amplify input errors no matter how carefully you compute. The **condition number** of a problem measures this amplification: relative change in output divided by relative change in input, for small changes. For a function f, the (relative) condition number at x is κ = |x f′(x) / f(x)|. If κ is near 1, the problem is **well-conditioned**. If κ is huge, it is **ill-conditioned**: even perfect arithmetic on slightly wrong data gives a very wrong answer.

Check three cases. f(x) = √x: κ = |x·(1/(2√x))/√x| = 1/2. Square roots damp errors; a 1% input error gives about 0.5% output error. f(x) = x²: κ = 2, mild amplification. f(x) = eˣ at x = 20: κ = 20, so a relative input error of 10⁻⁶ becomes about 2×10⁻⁵ in the output — noticeable but manageable. Subtraction f = a − b with a ≈ b has enormous condition number, which is exactly the cancellation example restated: the problem "difference of nearly equal numbers, given only rounded values" is ill-conditioned, and reformulation works because it changes the problem you actually solve.

Distinguish conditioning (property of the problem) from **stability** (property of the algorithm). A stable algorithm does not add much error beyond what conditioning forces. An unstable algorithm manufactures error even on a well-conditioned problem. You need both: a problem that is not hopeless, and an algorithm that does not waste it. Topic 5 (linear systems) and Topic 6 (Euler stability) are this distinction made concrete.

## Worked example 1: how many digits survive?

A length is measured as 1.4142 m; the true value is √2 ≈ 1.41421356 m. Absolute error ≈ 1.36×10⁻⁵ m. Relative error ≈ 1.36×10⁻⁵/1.414 ≈ 9.6×10⁻⁶, about 10⁻⁵, so roughly five significant digits are correct — consistent with the five digits written. Check: if this length is squared for an area, κ = 2 doubles the relative error to about 2×10⁻⁵. The area 1.99996 m² instead of 2 m² confirms it. Units and magnitude both behave.

## Worked example 2: a tolerance that means something

You must report a current of about 3 A to within 0.1%. That is a relative tolerance of 10⁻³, an absolute tolerance of 0.003 A. A solver stopping when successive iterates differ by less than 10⁻⁹ is wasting effort; stopping at 0.01 A is not accurate enough. Conversely, a root near x = 10⁶ with absolute tolerance 10⁻⁶ demands relative accuracy 10⁻¹², near the edge of double precision. State tolerances as a pair: stop when |error| ≤ atol + rtol·|x|. This atol/rtol pair is exactly what professional ODE solvers ask for (Topic 7).

## Exercises

1. Approximation 3.1416 for π. Compute absolute and relative error. How many significant digits are correct?
2. A voltage is 230 V ± 2 V. Give the relative uncertainty as a percentage. If power P = V²/R with R exact, estimate the relative uncertainty in P.
3. The spacing of doubles near 10⁶ is about 1.16×10⁻¹⁰. Estimate the spacing near 10¹² using the rule spacing ≈ ε|x|, and compare with the true value 1.22×10⁻⁴. Why the discrepancy in the last digit?
4. Compute κ for f(x) = 1/x and for f(x) = ln x at x = e. Interpret each in one sentence.
5. For x = 10¹⁰, estimate √(x+1) − √x by the conjugate formula, and state why the direct subtraction loses about five digits. (Hint: √x = 10⁵; compare the difference with the spacing near 10⁵.)
6. A program tests `if a == b` where a = 0.1 + 0.2 and b = 0.3. What happens, and what test should replace it if the scale is about 1 and six digits matter?
7. An iteration produces x = 0.000012345 and the next iterate differs by 10⁻⁹. Is the relative change large or small? Which tolerance, atol or rtol, is doing the work if atol = 10⁻⁸ and rtol = 10⁻⁶?
8. Condition estimate: y = x¹⁰ at x = 1.01. If x has relative error 10⁻⁴, estimate the relative error in y. Then compute y exactly enough to check the order of magnitude.

## Solutions

1. Absolute error ≈ 7.35×10⁻⁶. Relative ≈ 7.35×10⁻⁶/3.1416 ≈ 2.34×10⁻⁶. About five to six significant digits (3.1416 has five, all correct).
2. 2/230 ≈ 0.0087, about 0.87%. P ∝ V² has κ = 2, so about 1.7% in power.
3. ε|x| ≈ 2.22×10⁻¹⁶×10¹² = 2.22×10⁻⁴ as an upper scale; actual spacing is a power of two, 1.22×10⁻⁴, because spacing jumps by factors of two at powers of two and ε|x| is the maximum within a binade, not the exact value.
4. f = 1/x: κ = |x(−1/x²)/(1/x)| = 1. Reciprocals preserve relative error. f = ln x at x = e: κ = |e·(1/e)/1| = 1. Also neutral there; but near x = 1, ln x ≈ 0 and κ explodes — relative error in a near-zero output is a bad measure.
5. Conjugate: 1/(√(10¹⁰+1)+10⁵) ≈ 1/(2×10⁵) = 5×10⁻⁶. Direct: √x ≈ 100000.000005; spacing near 10⁵ is about 1.45×10⁻¹¹, and the difference 5×10⁻⁶ keeps only the digits below the common 100000 — about five of the sixteen digits are consumed by cancellation, more as x grows.
6. a = 0.30000000000000004 ≠ b, so the test fails. Use |a − b| ≤ 10⁻⁹ (or atol + rtol·|b| with rtol = 10⁻⁶), never equality.
7. Relative change = 10⁻⁹/1.23×10⁻⁵ ≈ 8×10⁻⁵, small but not tiny. atol + rtol·|x| = 10⁻⁸ + 10⁻⁶×1.23×10⁻⁵ ≈ 10⁻⁸, so atol dominates near zero — that is its purpose.
8. κ = 10, so relative error in y ≈ 10×10⁻⁴ = 10⁻³, about 0.1%. Check: 1.01¹⁰ ≈ 1.1046; perturbing x by 0.01% moves y by about 0.0011, consistent.

## Essay prompts

1. Explain to a shopkeeper why his calculator showing 15 digits does not mean his profit calculation is accurate to 15 digits. Use input data quality and one cancellation example.
2. "Ill-conditioned" and "unstable algorithm" are often confused. Give one example of each, and explain what you would do differently in the two cases.
3. Why is testing floating-point numbers for equality almost always a bug? When, if ever, is it acceptable?

## Summary

Approximations carry absolute and relative error; relative error counts significant digits. Doubles store about 16 decimal digits with relative spacing ε ≈ 2.22×10⁻¹⁶, so decimal fractions and equality tests misbehave at that level. Cancellation destroys digits when nearly equal numbers subtract; reformulation often fixes it. The condition number κ measures how much the problem itself amplifies relative error, separate from whether your algorithm is stable.

What you can now do: state a meaningful tolerance, predict digit loss from cancellation, compute κ for a function, and judge whether an output's digits deserve trust.

Forward link: every method after this is judged by its error behaviour — bisection and Newton next (Topic 2), then differentiation, integration, linear systems and ODE solvers, all feeding simulation work in later physics and engineering nodes.
