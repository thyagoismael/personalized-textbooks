# Evaluation — PHYS-096 Scientific Computing and Reproducibility

Sprint UUID: 8f7c913f-2456-4901-8e50-9223252c0438

Only this evaluation is fed back. Answer all, show working and assumptions, no solutions in this PDF, submit with the UUID quoted exactly. Roughly ninety minutes, without notes first.

## Calculation questions

1. Pendulum period T = 2π√(L/g), g = 9.81 m/s². Compute T for L = 0.25 m and L = 4.0 m, and the ratio. A script uses L in centimetres where metres are expected: by what factor is T wrong?
2. Machine epsilon is 2.22 × 10⁻¹⁶. Estimate float spacing near 10⁶ and near 10⁻⁶. Explain why (10¹⁶ + 1) − 10¹⁶ evaluates to 0.0 in double precision.
3. Trapezoidal integral of sin x on [0, π] gives errors 0.0165 at n = 10 intervals and 0.00411 at n = 20. Confirm the convergence order, predict the error at n = 80, and state the value returned there.
4. An array of shape (500, 400) has dtype float64. Element count and memory? A pairwise distance matrix for 30,000 points in float64: memory, and a strategy if only 1 GB is free.
5. Monte Carlo estimate with N = 10⁴ samples has standard error 0.03. What N gives standard error 0.003? Estimating π from 10⁶ points in a square has what standard error, approximately?
6. A notebook holds 15 figures of 600 KB each, stored as base64. Approximate notebook size from figures alone. Clearing outputs leaves what?
7. Git history: a 300 KB file committed 80 times, about 3 KB new content per commit. Naive-copy storage versus Git-style storage, approximately. How many hexadecimal characters in a full SHA-1 hash, and in a SHA-256 checksum?
8. A bug was introduced somewhere in the last 2,000 commits. Maximum bisect tests to locate it? If each test takes 20 seconds automated, total time?
9. Five dependencies each have 10 plausible versions under loose specifications. Number of combinations? What artefact records the exact versions used for a reported result?
10. Integrator errors: 0.064 at step h, 0.008 at h/2. Observed convergence order? If the method claims fourth order, what are two possible explanations?
11. Test criterion |a − b| ≤ atol + rtol|b|, atol = 1e-12, rtol = 1e-9. Pass or fail: (a, b) = (1.000000002, 1.0); (5e-13, 0.0). Justify each.
12. Quadratic x² − 10⁸x + 1 = 0: state both roots approximately, why the textbook formula fails for the small root in double precision, the stable alternative form, and an invariant test that catches the error.

## Essay questions

1. Code as scientific apparatus: calibration, lab notebook, instrument resolution — develop the analogy across Python, testing, and version control, and state where it breaks down.
2. A notebook displays a result. Explain hidden state, the restart-and-run-all discipline, and when work should move from notebook to module and script.
3. Branches, small commits, and code review: explain how history structure determines what questions can later be asked, using bisect and review quality as evidence.
4. Reproducibility as a spectrum from repeatability to replication. Define each grade, state what error class each detects, and argue what standard a published computational result should meet, including provenance items.

## Self-report

Rate 1–5: Python for physics; NumPy/SciPy; notebooks; Git; branches/review; structure/environments; testing; reproducibility. One idea to re-teach differently.
