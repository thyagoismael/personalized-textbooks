# Topic 7 — Testing Numerical Code

Numerical code fails differently from other software. A word processor with a bug crashes or garbles text visibly; an integrator with a bug returns a smooth, plausible, wrong number. The defences are therefore not only software tests but physics tests: conservation laws, known limiting cases, convergence under refinement, symmetry. Testing numerical code means building a net of independent checks that a wrong answer would have to slip through, and running that net automatically every time the code changes. This topic covers the kinds of tests, the special problem of comparing floats, and verification strategies unique to scientific computing.

## Unit tests and the test runner

A **unit test** exercises one function against a known answer:

```python
import math
from physics import pendulum_period

def test_pendulum_period():
    # L = 1 m, g = 9.81: T = 2*pi*sqrt(1/9.81) = 2.006 s
    assert math.isclose(pendulum_period(1.0), 2.006, rel_tol=1e-3)

def test_pendulum_rejects_negative_length():
    try:
        pendulum_period(-1.0)
        assert False, "expected ValueError"
    except ValueError:
        pass
```

A test framework such as pytest discovers functions named `test_*`, runs them, and reports pass or fail. The suite runs in seconds and is executed after every change, before merging (Topic 5), and in automated pipelines on every push. The economic logic is stark: a test written once checks forever, including at 2 a.m. before a deadline when manual checking will not happen. Tests also document intent — the test above records that the period formula, the value of g, and the rejection of negative lengths are deliberate.

Good tests are independent, deterministic, and fast. A test that depends on execution order, on the current date, or on an unseeded random draw will eventually fail spuriously, and a suite that cries wolf gets ignored — worse than no suite, because it teaches disregard for alarms.

## Comparing floats: tolerances

Exact equality is the wrong comparison for computed floats (Topic 1). Tests use closeness with two tolerances: relative (`rtol`, scaled by the magnitude of the values) and absolute (`atol`, a floor for values near zero). The standard criterion is

$$ |a - b| \leq atol + rtol \times |b| $$

Choosing tolerances is a physics decision. Too tight, and the test fails on irrelevant last-bit differences across platforms; too loose, and it passes despite a real error. A test of an integrator against an exact solution might use `rtol=1e-6` when the method should achieve 1e-9, leaving margin for platform variation while still catching a sign error or a missing factor, which typically produce errors of order unity relative. The tolerance should sit orders of magnitude below the errors the test exists to catch, and orders above numerical noise.

## Verification: is the mathematics right?

**Verification** asks whether the code correctly implements the intended mathematics; **validation** asks whether the mathematics describes the physical system. Both matter, and confusing them wastes effort: a perfectly verified simulation of the wrong model is still wrong about nature.

Verification strategies for numerical code:

- **Known solutions.** Test against cases with exact answers: exponential decay, harmonic oscillator, Gaussian integral, Kepler orbit period. Every solver should reproduce the solvable cases before being trusted on unsolvable ones.
- **Convergence studies.** Refine the step size or grid and confirm the error shrinks at the method's theoretical order. The trapezoidal rule's error quartering per doubling of n (Topics 1–2) is the signature of correct implementation; error shrinking at the wrong rate, or not at all, localises the bug.
- **Conservation and invariants.** Energy in a conservative system, total probability, charge, momentum: quantities the mathematics conserves must be conserved by the code to within numerical error, and their drift is a sensitive bug detector. A symplectic integrator's energy error oscillates boundedly; a naive scheme's grows secularly — the distinction is visible in one plot.
- **Limiting cases and symmetries.** Zero damping must recover the undamped solution; equal masses must give symmetric results; small angles must match the linearised theory. Bugs often hide in general code paths and stand exposed at the limits.
- **Manufactured solutions.** Choose a desired solution, derive the forcing term that produces it, and verify the code reproduces the chosen solution. This tests full PDE solvers where no natural exact solution exists.
- **Independent implementation.** Compute the same quantity by a second method — different algorithm, different library — and compare. Agreement between independent routes is strong evidence; agreement of code with itself is none.

## Regression tests and coverage

A **regression test** freezes a previously correct result: when a bug is fixed, a test is added that would have caught it, so the bug can never silently return. Over years, the suite becomes a museum of past mistakes, each labelled. **Code coverage** measures the fraction of lines executed by tests: 170 of 200 lines is 85 percent. Coverage is a useful map of untested territory, especially error-handling branches, but it measures execution, not correctness — a line can run in a test whose assertions check nothing. Chasing 100 percent coverage with assertion-free tests is theatre; covering the physics-critical paths with meaningful assertions is engineering.

Property-based testing generalises examples: instead of checking one input, state a property that must hold for all inputs — the integrator of a positive function is positive, sorting preserves the multiset, rotating a vector preserves its norm — and let the framework generate hundreds of cases, including edge values humans forget. For numerical code, invariants make natural properties.

## When tests fail

A failing test after a change is the system working. The discipline is to determine whether the code or the test is wrong, never to adjust the test merely to restore green. Loosening a tolerance to pass a test, without understanding why the value moved, converts a detector into a decoration. Occasionally the test encodes an outdated expectation — a constant updated deliberately, a convention changed — and then the test is updated in the same commit, with the message explaining why. The history then records the decision.

> **Misconception:** If the output looks physical — smooth curve, right order of magnitude, plausible value — the code is probably correct. Plausibility is the weakest check in numerical work, because most bugs produce plausible output: a missing factor of 2, a transposed axis, a stale parameter all yield smooth curves. The checks that catch such errors are quantitative and independent: exact cases, convergence rates, conserved quantities, second implementations. Looking right is where testing starts, not where it ends.

## Worked examples

**Example 1 — Convergence order from two errors.** An integrator's error is 0.032 at step size h and 0.004 at h/2. The ratio is 8 = 2³, so the observed order is p = log₂(0.032/0.004) = 3: third-order convergence. If the method claims fourth order, the discrepancy is a bug or an error floor from another source (round-off, solver tolerance) — either way, the convergence test has done its job before any production run.

**Example 2 — Euler versus exact decay.** Explicit Euler for dy/dt = −y with step h = 0.1 multiplies y by 0.9 each step; after 10 steps, y = 0.9¹⁰ ≈ 0.3487 against the exact e⁻¹ ≈ 0.3679, an error of about 5 percent. A unit test asserting agreement to `rtol=1e-3` would fail — correctly, because Euler at this step size cannot deliver that accuracy. The test then forces the real decision: smaller steps, a better method, or a tolerance honest about the method's error. Tests encode accuracy claims; failing tests expose inflated ones.

**Example 3 — Cancellation caught by a test.** The quadratic x² − 10⁸x + 1 = 0 has roots near 10⁸ and 10⁻⁸. The textbook formula for the small root, (10⁸ − √(10¹⁶ − 4))/2, evaluates in double precision to about 7.45 × 10⁻⁹ — wrong by 25 percent, because the subtraction cancels. The stable form 2/(10⁸ + √(10¹⁶ − 4)) gives 1.0 × 10⁻⁸ correctly. A test checking that the product of the roots equals c/a = 1 catches the naive formula instantly: 10⁸ × 7.45 × 10⁻⁹ ≈ 0.745 ≠ 1. Invariant-based tests detect errors that value-based tests, written from the same flawed formula, would bless.

## Exercises

1. Errors at step sizes h, h/2, h/4 are 0.04, 0.01, 0.0025. What is the convergence order? What error is expected at h/8?
2. A test asserts `result == 0.30000000000000004` for a computation of 0.1 + 0.2. Criticise the test and rewrite the assertion properly.
3. Using the criterion |a − b| ≤ atol + rtol|b| with atol = 1e-12 and rtol = 1e-9, decide pass or fail for (a, b) = (1.000000001, 1.0) and for (2e-13, 0.0).
4. Design two verification tests for a projectile simulator with air resistance, using limiting cases. State the expected behaviour in each limit.
5. Coverage is 85 percent, with the uncovered 15 percent being error-handling branches. Is the suite adequate? Discuss what coverage does and does not measure.
6. After a library upgrade, a regression test's value changes in the ninth significant digit and the test, written with rtol = 1e-12, fails. What are the possible causes, and what is the correct response?

### Solutions

1. Each halving quarters the error: ratio 4 = 2², so second order. At h/8 the error should be 0.0025/4 = 0.000625, provided no error floor intervenes.
2. The test enshrines a floating-point artefact as the expected value; it will fail on any platform or code path that rounds differently, and it asserts nothing about the mathematics. Proper form: `assert math.isclose(result, 0.3, rel_tol=1e-12)`, stating the intended value and a justified tolerance.
3. First: |a − b| = 1e-9; allowed = 1e-12 + 1e-9 × 1.0 ≈ 1.001e-9. Pass, barely. Second: |a − b| = 2e-13 ≤ atol = 1e-12. Pass — the absolute tolerance exists precisely for comparisons near zero, where relative error is meaningless.
4. Zero drag coefficient must recover the analytic parabola: range v² sin(2θ)/g, symmetric trajectory. Very large drag must give near-vertical descent at terminal velocity after the initial transient, with horizontal range strongly reduced. Agreement in both limits checks the drag implementation's sign, scaling, and coupling.
5. Not necessarily adequate, not necessarily inadequate. Coverage shows which lines ran, not whether assertions verified behaviour. Untested error branches are a risk if those paths matter in production; but 85 percent with strong assertions on physics paths beats 100 percent with empty ones. Judge by what the tests assert, using coverage only to find blind spots.
6. Causes: the library changed an algorithm or default, altering last-bit rounding; or a genuine behaviour change affecting results. Correct response: investigate which — check release notes, compare against an independent computation, verify convergence behaviour is unchanged. If the change is benign rounding, relax the tolerance to a justified level (for example rtol = 1e-9) in a commit explaining why; if behaviour changed, treat it as a finding, not a nuisance.

## Essay prompts

1. Verification and validation are distinguished in this topic. Using a concrete simulation, explain how code can pass every verification test and still be wrong about the physical system, and what kinds of evidence validation requires instead.
2. A test suite is described as a museum of past mistakes. Discuss the epistemic role of regression tests in a long-lived research code, and how the suite's value changes as the code and its authors change.
