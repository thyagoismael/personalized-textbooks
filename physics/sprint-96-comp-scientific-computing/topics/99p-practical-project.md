# Practical Project — PHYS-096 A Reproducible Pendulum Study

Optional, for interest only: not an assignment, not evaluated or graded, does not unlock the next sprint, not fed back unless you discuss it.

## Goal

Build one small computation to full reproducible standard: a pendulum period study as a structured project with version control, tests, a recorded environment, and a provenance record — then delete the results and regenerate them from a clean copy.

## Physics used

Simple pendulum period T = 2π√(L/g), g = 9.81 m/s²: T ≈ 1.003 s at L = 0.25 m, 2.006 s at L = 1.0 m, 4.012 s at L = 4.0 m. Scaling T ∝ √L is the built-in check. Trapezoidal integration of sin x on [0, π] (exact value 2) provides the convergence test: errors about 0.0165, 0.00411, 0.00103 at n = 10, 20, 40 intervals.

## Materials

A computer or phone with Python, NumPy, and Git, running on battery power only; notebook for notes. No mains-powered equipment, no opening of devices, no additional purchases.

## Estimated cost and time

No cost; 2–3 hours, splittable across sessions.

## Safety limits

Battery-powered devices only, used as designed. Ordinary screen use; take breaks. No electrical work of any kind.

## Procedure

1. Create the project layout of Topic 6: README, `src/`, `scripts/`, `tests/`, `results/`, and a `.gitignore` excluding the virtual environment and generated results.
2. Initialise a Git repository. Write the pendulum function in `src/` with units in parameter names, a docstring, and validation rejecting non-positive lengths. Commit with a message stating what and why.
3. Write tests: period at L = 1 m against 2.006 s with a justified tolerance; scaling check T(4L) = 2T(L); rejection of negative length; trapezoidal convergence order from errors at n = 10 and n = 20. Run the suite until green. Commit.
4. Create a virtual environment, install NumPy, and record exact versions in a lock file or environment listing committed to the repository.
5. Write a script that sweeps L from 0.1 m to 4.0 m, writes a table and a figure to `results/`, and writes a provenance metadata file beside them: commit hash, parameters, library versions, date, generating command. Commit the script; do not commit the results.
6. On a branch, try one deliberate variation — a different g value, or a large-angle correction — with its own test. Review the diff before merging or discarding. Record the decision in the commit message.
7. The reproducibility test: clone the repository to a fresh directory, build the environment from the recorded specification, run the tests, run the script, and compare the regenerated table and figure with the originals.

## Observe and record

Where friction appeared: paths, versions, forgotten steps. Whether the clean-copy regeneration matched, and to what precision. What the provenance record contained that memory alone would have lost.

## Expected results

Tests pass in both copies; regenerated results match to plotting precision; the branch experiment is either merged with its test or discarded without touching the main line. Any mismatch localises a specific broken rule — path, environment, hidden state, unrecorded parameter.

## Troubleshooting

Import errors in the fresh copy: the environment was not rebuilt from the specification, or library code is being imported from the original directory. Figure differs: compare provenance metadata files first. Tests pass locally but fail in the clone: uncommitted files were load-bearing; check `git status` in the original.

## Harder variation

Add a Monte Carlo estimate of π with a recorded seed and N = 10⁶, reporting the standard error of about 0.0016 alongside the estimate. Then change the seed, observe the estimate move within its uncertainty, and write one paragraph on why seed reproducibility and statistical accuracy are different claims.
