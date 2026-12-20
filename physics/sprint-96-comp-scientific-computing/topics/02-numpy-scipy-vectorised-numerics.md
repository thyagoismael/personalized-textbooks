# Topic 2 — NumPy, SciPy, and Vectorised Numerics

A physics problem rarely involves one number. It involves a field sampled on a grid, a time series from a detector, a matrix representing a linear system, a spectrum of thousands of channels. Handling such data one element at a time in Python loops is both slow and error-prone. NumPy provides the **array**: a homogeneous, multi-dimensional block of numbers stored contiguously in memory, on which operations act element by element in compiled code. SciPy builds on NumPy with vetted implementations of integration, optimisation, interpolation, signal processing, and differential-equation solving. Together they are the numerical engine room of Python physics, and learning to think in arrays — whole-data operations instead of element loops — is the central skill.

## Arrays: creation, shape, and memory

```python
import numpy as np

x = np.linspace(0, 1, 11)        # 11 points from 0 to 1 inclusive
y = np.sin(2 * np.pi * x)        # sine applied to every element
print(x.shape, y.dtype)          # (11,) float64
```

Every array has a **shape** (the length along each axis) and a **dtype** (the element type, usually `float64`, eight bytes per element). Memory follows directly: an array of 10⁶ float64 values occupies 8 MB; a 10,000 × 10,000 matrix occupies 10⁸ × 8 bytes = 800 MB, enough to matter. Estimating memory before allocating is a basic professional reflex. `np.linspace(a, b, n)` gives n evenly spaced points including both endpoints, so the spacing is (b − a)/(n − 1) — a classic off-by-one trap when a grid spacing was intended instead. `np.arange` steps by a given increment but can surprise at endpoints because of floating-point rounding; for grids, `linspace` with an explicit count is safer.

Indexing and slicing select sub-arrays without copying in many cases: `y[1:-1]` is the interior, `y[::2]` every second element, `y[y > 0]` all positive elements (boolean masking). A **view** shares memory with the original, so modifying a view modifies the original — powerful and occasionally treacherous. When an independent copy is intended, `.copy()` says so explicitly.

## Vectorisation and broadcasting

An operation such as `y = np.sin(x)` loops over the data in compiled C, typically 50–100 times faster than a Python `for` loop doing the same arithmetic, and the code states the mathematics directly: the formula is visible, the loop machinery is not. This is **vectorisation**. Its companion is **broadcasting**: when arrays of different shapes combine, NumPy stretches the smaller shape to match, under strict rules. A column of shape (100, 1) combined with a row of shape (200,) yields a (100, 200) result — exactly what is needed to evaluate a function of two variables on a grid, or pairwise differences between two sets of points.

Broadcasting has a cost that must be estimated. Pairwise distances among 5,000 points form a 5,000 × 5,000 array: 25 × 10⁶ elements, 200 MB as float64. Among 50,000 points the same construction needs 20 GB and will fail or swap. The fix is chunking — process the data in blocks — or an algorithm that avoids forming the full matrix. Vectorisation removes the Python-loop bottleneck; it does not remove the need to count bytes and operations.

## Linear algebra

Matrix multiplication uses the `@` operator, distinct from element-wise `*`:

$$ C = A @ B, \qquad C_{ij} = \sum_k A_{ik} B_{kj} $$

Multiplying two 1000 × 1000 matrices costs about 2 × 10⁹ floating-point operations (a multiply and an add per term), which optimised libraries perform in well under a second on typical hardware, using cache-aware blocking and multiple cores. `np.linalg.solve(A, b)` solves Ax = b without forming an inverse — faster and numerically better than `inv(A) @ b`. `np.linalg.eig` and `eigh` (for symmetric or Hermitian matrices, the common physics case) give eigenvalues and eigenvectors: normal modes, quantum energy levels of a discretised Hamiltonian, principal axes of an inertia tensor.

Numerical conditioning sets the limit. The **condition number** of a matrix measures how much relative errors amplify when solving. For the nearly singular matrix with rows (1, 1) and (1, 1.0001), the condition number is about 4 × 10⁴, so input data good to 10⁻⁸ relative precision yields a solution good to only about 4 × 10⁻⁴. No algorithm fixes this; it is a property of the problem. Reporting a solution without considering conditioning is like reporting a measurement without its uncertainty.

## SciPy: integration, fitting, and ODEs

SciPy's submodules cover the standard numerical tasks of physics: `scipy.integrate` (quadrature and ODE initial-value problems), `scipy.optimize` (minimisation and curve fitting), `scipy.interpolate`, `scipy.fft` for Fourier transforms, `scipy.stats` for distributions, and `scipy.linalg` for advanced linear algebra. The workhorse for dynamics is `solve_ivp`, which integrates a system dy/dt = f(t, y) with adaptive step size and error control:

```python
from scipy.integrate import solve_ivp
import numpy as np

def decay(t, y):
    return [-0.5 * y[0]]          # dy/dt = -0.5 y

sol = solve_ivp(decay, [0, 4], [1.0], rtol=1e-9, atol=1e-12)
print(sol.y[0, -1])               # close to exp(-2) = 0.13534
```

The exact answer at t = 4 is e⁻² ≈ 0.13534. The tolerances `rtol` and `atol` state how accurate the solution must be; the solver chooses steps to meet them and reports success or failure. Setting tolerances deliberately — tight enough that numerical error is below physical uncertainty, no tighter — is part of specifying the problem. Defaults are not a substitute for thought: a stiff system (fast and slow timescales together) may need a stiff solver method, and an oscillatory system integrated over many periods needs tighter tolerance to control phase error.

Curve fitting with `scipy.optimize.curve_fit` returns both best-fit parameters and an estimated covariance matrix, from which parameter uncertainties follow. A fit reported without uncertainties is half a result.

## Random numbers done properly

Monte Carlo work needs a random number generator whose sequence can be reproduced exactly. The modern interface is:

```python
rng = np.random.default_rng(42)
samples = rng.random(3)   # [0.77395605 0.43887844  0.85859792]
```

The seed, 42 here, fully determines the sequence: same seed, same numbers, on any machine with the same library version. That determinism is what makes a Monte Carlo result checkable rather than anecdotal. The seed belongs in the recorded parameters of any run (Topic 8). Statistical error still scales as 1/√N: estimating π by random points in a square, with N = 10⁶ points, gives a standard error of about 0.0016, so quoting π to six decimals from such a run would be fiction regardless of the seed.

> **Misconception:** Vectorised code is automatically correct because it is short, and loops are automatically slow and bad. Vectorisation hides index arithmetic, which removes one class of bugs but introduces shape and broadcasting bugs that can silently produce a plausible array of the wrong shape. Conversely, a clear loop over a modest number of steps — time-stepping, for instance, where each step depends on the last — is often the right structure, with vectorised array operations inside each step. The goal is code whose mathematics is visible and whose cost has been estimated, not maximal cleverness in either direction.

## Worked examples

**Example 1 — Memory and operation counts.** A simulation stores a 3D field of 256³ grid points in float64. That is 16,777,216 points × 8 bytes ≈ 134 MB per field. Ten such fields exceed 1.3 GB. Switching to float32 halves memory but reduces relative precision from about 10⁻¹⁶ to about 1.2 × 10⁻⁷, which may or may not be acceptable. The decision is quantitative, made before the run, not discovered when the machine swaps.

**Example 2 — Trapezoidal rule, vectorised.** Integrating sin x from 0 to π with n = 80 intervals: `x = np.linspace(0, np.pi, 81)`, then the trapezoidal sum. The result is 1.99974, error 2.57 × 10⁻⁴, continuing the quartering pattern of Topic 1 (errors 0.0165, 0.00411, 0.00103, 2.57 × 10⁻⁴ at n = 10, 20, 40, 80). One line of array code replaces the loop, and the convergence check is unchanged: the sequence of errors, not the single value, certifies the implementation.

**Example 3 — Conditioning in a two-equation system.** Solving x + y = 2 and x + 1.0001y = 2.0001 gives exactly x = 1, y = 1. But if the second right-hand side is measured as 2.0002 instead — an error of 10⁻⁴ — then subtracting gives 0.0001y = 0.0002, so y = 2 and x = 0. A 10⁻⁴ input error became an order-1 solution error. The condition number of about 4 × 10⁴ predicted exactly this fragility. Nearly parallel equations, like nearly degenerate measurements, cannot be rescued by clever algebra.

## Exercises

1. An array has shape (200, 300) and dtype float64. How many elements, and how much memory? What shape results from adding an array of shape (300,)? Of shape (200, 1)?
2. `np.linspace(0, 2, 9)` — list the values and the spacing. How does this differ from intending a spacing of 0.25 starting at 0?
3. Estimate the memory for pairwise distances among 20,000 points in float64, and propose a strategy if the machine has 2 GB free.
4. A Monte Carlo estimate uses N = 10⁴ samples and has standard error 0.02. What N reduces the error to 0.002? To 0.0002?
5. For the decay equation dy/dt = −0.5y with y(0) = 1, give the exact y(4), and explain what `rtol=1e-9` asks the solver to guarantee, in plain terms.
6. A colleague computes `np.linalg.inv(A) @ b` instead of `np.linalg.solve(A, b)`. Give two reasons the second is preferred, one about cost and one about accuracy.

### Solutions

1. 60,000 elements, 480,000 bytes ≈ 0.48 MB. Adding shape (300,) broadcasts across rows, giving (200, 300). Adding shape (200, 1) broadcasts across columns, also (200, 300). Both work, but they mean different things; shape discipline is what distinguishes them.
2. Values 0, 0.25, 0.5, …, 2.0: nine points, spacing 0.25. Here the two intentions coincide, but in general `linspace(a, b, n)` spacing is (b − a)/(n − 1); intending spacing h requires n = (b − a)/h + 1 points. Forgetting the +1 is the standard off-by-one grid error.
3. 20,000² = 4 × 10⁸ elements × 8 bytes = 3.2 GB, exceeding the free memory. Process points in blocks (for example 1,000 rows at a time, 160 MB per block), accumulating whatever summary is needed, or use a spatial data structure if only near neighbours matter.
4. Error scales as 1/√N. Reducing error tenfold needs 100 times the samples: N = 10⁶ for 0.002, and N = 10⁸ for 0.0002. Monte Carlo precision is bought quadratically.
5. y(4) = e⁻² ≈ 0.13534. `rtol=1e-9` asks the solver to keep the local relative error per step at roughly one part in 10⁹, adapting step size to achieve it; combined with `atol` for components near zero. It is a request the solver works to meet and reports on, not magic.
6. Cost: forming an inverse is more arithmetic than solving directly, roughly several times the work for large matrices. Accuracy: the inverse route introduces extra rounding and can amplify errors, particularly for ill-conditioned A; `solve` uses factorisation methods designed to minimise error growth.

## Essay prompts

1. "Think in arrays" is a change of viewpoint, not just of syntax. Discuss what is gained and what is risked when a loop over physical elements becomes a whole-array operation, using broadcasting and memory estimation as examples.
2. A numerical library returns a number with no uncertainty attached. Using conditioning and solver tolerances, explain what additional information a physicist must supply or compute before that number can be treated as a result.
