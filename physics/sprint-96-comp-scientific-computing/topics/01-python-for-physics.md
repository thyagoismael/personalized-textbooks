# Topic 1 — Python for Physics

A physics calculation done once, on paper or in a calculator, answers one question. The same calculation written as a program answers a family of questions: change a mass, a length, an initial condition, and the answer updates; sweep a parameter over a thousand values and a curve appears; hand the program to another person and the calculation itself, not just its result, can be checked. Python has become a default language for this work in physics because it reads close to mathematics, runs everywhere, and sits on top of fast numerical libraries written in compiled languages. The point of this sprint is not programming for its own sake. It is that code is now part of the experimental and theoretical apparatus, and apparatus must be built, calibrated, and recorded with the same care as any instrument.

## Scripts, the interpreter, and functions

Python code is normally stored in a plain-text file with a `.py` extension and executed by the Python interpreter. A short script that computes the period of a simple pendulum looks like this:

```python
import math

def pendulum_period(length_m, g=9.81):
    """Period in seconds of a simple pendulum."""
    return 2 * math.pi * math.sqrt(length_m / g)

for length in [0.25, 0.5, 1.0, 2.0]:
    print(length, pendulum_period(length))
```

Several habits in these few lines matter more than syntax. The physics is inside a **function**, a named, reusable unit with explicit inputs and a returned output, rather than scattered through the script. Variable names carry units (`length_m`), because the commonest physics bug is not a crash but a silent factor of 1000 from mixing metres and millimetres. The constant g is a parameter with a default, so a calculation for another planet, or a more precise local value, does not require editing the formula. The docstring states what the function returns and in what units. Running the script prints periods of about 1.003, 1.419, 2.006, and 2.837 seconds, scaling as the square root of length: quadrupling the length doubles the period, as the formula

$$ T = 2\pi\sqrt{L/g} $$

requires. Checking output against a scaling law like this, before trusting any digits, is the first line of defence against bugs.

An interactive session (typing expressions and seeing results immediately) is excellent for exploration, but anything worth keeping belongs in a file. A file can be re-run, shared, compared between versions, and tested automatically; a forgotten interactive session can do none of those things.
## Types, and why physics cares

Python values have types: integers (`int`), floating-point numbers (`float`), strings of text (`str`), booleans (`True`, `False`), and containers such as lists and dictionaries. Two type behaviours surprise newcomers from mathematics. First, integer and float arithmetic differ: in Python 3, `7 / 2` is 3.5, while `7 // 2` is 3 (floor division) and `7 % 2` is 1 (remainder). Second, floats are binary approximations, not real numbers. The classic demonstration is that `0.1 + 0.2` evaluates to 0.30000000000000004, because 0.1 and 0.2 have no exact binary representation, just as 1/3 has no exact decimal representation. A double-precision float carries about 15–16 significant decimal digits; the spacing between 1.0 and the next representable float, called machine epsilon, is about 2.22 × 10⁻¹⁶.

This has practical consequences. Never test floats for exact equality after arithmetic; test whether they are close, with a tolerance. Beware catastrophic cancellation: subtracting two nearly equal large numbers destroys significant digits. The expression (10¹⁶ + 1) − 10¹⁶ evaluates to 0.0 in double precision, because 10¹⁶ + 1 rounds back to 10¹⁶ before the subtraction. The quadratic formula suffers the same effect for one root when b² is much larger than 4ac; the cure is an algebraically equivalent form that avoids the subtraction, a theme Topic 7 returns to under testing. None of this makes floats untrustworthy; it makes them an instrument with a known resolution, like a ruler with 10⁻¹⁶ relative markings.

## Control flow and data structures

Programs decide and repeat. An `if` statement branches on a condition; a `for` loop repeats over a sequence; a `while` loop repeats until a condition fails. A numerical integration, for example, is a loop accumulating small contributions:

```python
def integrate(f, a, b, n):
    """Trapezoidal integral of f from a to b using n intervals."""
    h = (b - a) / n
    total = 0.5 * (f(a) + f(b))
    for i in range(1, n):
        total += f(a + i * h)
    return total * h
```

Applied to sin x from 0 to π, whose exact integral is 2, this returns 1.9835 for n = 10, 1.9959 for n = 20, and 1.9990 for n = 40. Each doubling of n quarters the error: 0.0165, 0.00411, 0.00103. That error scaling, not any single value, is the evidence the method is implemented correctly.

Lists hold ordered collections, dictionaries map names to values (ideal for parameters: `{"mass_kg": 0.5, "length_m": 1.2}`), and tuples hold fixed groupings such as coordinates.
## Modules and the standard library

A **module** is a file of reusable code imported by name. The standard library ships with Python and covers a great deal: `math` for scalar mathematics, `statistics` for means and variances, `pathlib` for file paths, `csv` and `json` for data files, `argparse` for command-line options. Writing a small module of personal physics utilities — constants, unit conversions, a trusted integrator — and importing it everywhere beats copying formulas between scripts, because a correction then propagates to every calculation. Copy-pasted code is the software equivalent of transcribing numbers by hand: each copy is a new chance for an undetected error, and fixes never reach the copies.

Constants deserve special discipline. Define them once, with units and source noted in a comment, and import them. A script littered with bare numbers — 9.81 here, 3e8 there, 1.6e-19 somewhere else — cannot be audited.
## Errors, and reading them

When Python cannot execute an instruction it raises an **exception** and prints a traceback: the chain of function calls leading to the failure, ending with the error type and message. A `ZeroDivisionError`, a `NameError` for an undefined variable, a `TypeError` for an operation applied to the wrong kind of value — each is information, not an insult. The skill is reading the last line first, then finding the first line that refers to code under local control. Defensive practice follows: validate inputs at function boundaries (a negative length for the pendulum should raise a clear error, not return a complex number or crash obscurely), and let errors be loud. A program that fails loudly is far safer than one that silently returns a plausible wrong number, because physics results that look reasonable are rarely questioned.

> **Misconception:** Python is slow, so serious physics needs a compiled language. Pure Python loops are indeed slow — roughly 50–100 times slower than compiled code for simple arithmetic — but scientific Python delegates the heavy arithmetic to NumPy and SciPy, which run compiled code underneath (Topic 2). The result is a division of labour: Python expresses the physics and orchestrates, compiled libraries crunch. Most physics computations are limited by algorithm choice and by human debugging time, not by interpreter overhead. Rewriting in a compiled language is justified by profiling evidence, not by folklore.

## Worked examples

**Example 1 — Projectile range as a function.** A projectile launched at speed v and angle θ over flat ground, neglecting air resistance, has range R = v² sin(2θ)/g, maximum height (v sin θ)²/(2g), and flight time 2v sin θ/g. For v = 20 m/s at θ = 45°: R = 400 × 1/9.81 ≈ 40.8 m, height = (14.14)²/19.62 ≈ 10.2 m, flight time ≈ 2.88 s. Written as a function returning all three, the same code answers for any launch conditions, and the 45° maximum can be verified by sweeping θ from 0° to 90° and confirming the peak.

**Example 2 — Float resolution.** Machine epsilon is 2.22 × 10⁻¹⁶, so near a value of 10⁶ the spacing between representable floats is about 10⁶ × 2.22 × 10⁻¹⁶ ≈ 2.2 × 10⁻¹⁰. Adding a correction of 10⁻¹¹ to a quantity of order 10⁶ therefore changes nothing: the sum rounds to the original. Algorithms that accumulate tiny increments into a large total must either accumulate separately and add at the end, or accept this floor. This is a resolution limit, not a bug.

**Example 3 — Escape velocity from constants.** With g = 9.81 m/s² and Earth radius R = 6.371 × 10⁶ m, escape velocity is √(2gR) = √(2 × 9.81 × 6.371 × 10⁶) ≈ 1.118 × 10⁴ m/s, about 11.2 km/s. In code, `math.sqrt(2 * g * R_earth)` with both constants named and defined once. If a more precise radius is adopted later, one line changes and every dependent result updates on re-running — the entire point of keeping calculations as programs.

## Exercises

1. Write a function `kinetic_energy(mass_kg, speed_m_s)` returning (1/2)mv². Evaluate it for a 0.145 kg ball at 40 m/s, and state the result with units.
2. Predict, then check mentally or by reasoning about binary representation, whether `0.3 == 0.1 + 0.2` is True or False in Python. What test should replace exact equality?
3. The trapezoidal integrator above gives error 0.0165 at n = 10 for sin x on [0, π]. Estimate the error at n = 160 and the value returned.
4. A script computes a period using length in centimetres where metres are expected. By what factor is the period wrong, and what naming or validation practice would have caught it?
5. Using machine epsilon 2.22 × 10⁻¹⁶, estimate the spacing between floats near 10⁻⁸, and near 10⁸. What does the ratio tell about relative versus absolute precision?
6. Rewrite the pendulum function so that a negative or zero length raises a clear error message instead of failing inside the square root. Why is failing at the boundary better?

### Solutions

1. (1/2) × 0.145 × 40² = 0.0725 × 1600 = 116 J. The function body is `return 0.5 * mass_kg * speed_m_s**2`.
2. False: 0.1 + 0.2 is 0.30000000000000004, not exactly the float closest to 0.3. Use a closeness test such as `abs(a - b) < 1e-12`, or `math.isclose(a, b)`, with a tolerance chosen for the physics.
3. Error scales as 1/n². Going from n = 10 to n = 160 is a factor of 16 in n, hence 256 in error: 0.0165/256 ≈ 6.4 × 10⁻⁵. The returned value is about 2 − 6.4 × 10⁻⁵ ≈ 1.99994.
4. The length is 100 times too large numerically, so the period, scaling as √L, is 10 times too large. Naming the parameter `length_m` and validating plausible ranges, or converting units at input in one named place, catches the mismatch.
5. Near 10⁻⁸: spacing ≈ 10⁻⁸ × 2.22 × 10⁻¹⁶ = 2.2 × 10⁻²⁴. Near 10⁸: spacing ≈ 2.2 × 10⁻⁸. Floats have roughly constant *relative* precision (about 16 digits) at every scale, so absolute precision varies enormously.
6. Add a check such as `if length_m <= 0: raise ValueError("length_m must be positive")`. The error then names the actual problem at the point of misuse, instead of surfacing as a domain error deep inside `math.sqrt` with no indication of which input was wrong.

## Essay prompts

1. Code is described in this topic as part of the scientific apparatus. Develop the analogy: what corresponds to calibration, to a lab notebook, and to an instrument's stated resolution, in a Python calculation? Where does the analogy break down?
2. A result computed interactively and copied into a report, versus the same result produced by a saved script: discuss what is lost in the first case, using floating-point behaviour and unit errors as concrete examples.
