# Practical Project — PHYS-062 Numerical Wells and Barriers: Solve, Plot, and Audit

This project is optional, for interest and embodiment only. It is not an assignment, is not evaluated or graded, does not unlock the next sprint, and is not fed back unless you voluntarily choose to discuss it.

## Goal

Build a small numerical solver that finds bound-state energies of a finite square well and transmission through a rectangular barrier, plot wavefunctions and T versus width, and verify the analytic estimates from Topics 3 and 5. Then audit one real device number, flash retention or STM sensitivity, with your solver's output. The skill is turning exponentials into checked numbers instead of slogans.

## Physics used

Inside a well ψ oscillates as sin(kx) or cos(kx), k = √(2mE)/(h/(2π)); outside it decays as e^(−κ|x|), κ = √(2m(V₀−E))/(h/(2π)), about 5.12√((V₀−E)/eV) nm⁻¹ for electrons. Matching ψ and slope at the walls quantises E below V₀, finitely many states, energies below infinite-well values n²h²/(8mL²). Barrier transmission follows T ~ e^(−2κa) for thick barriers, exponentially sensitive to width a, height deficit, and mass. Rates factor as attempt frequency times T.

## Materials

- Computer or phone with Python (free; any environment with math functions, plotting optional)
- Paper notebook for predictions before running code
- Optional: spreadsheet instead of Python, same equations
- No electronics, no components to buy

## Estimated cost and time

R$ 0. About 90–150 minutes: solver 45 minutes, plots and checks 30 minutes, device audit 30 minutes, notes throughout.

## Safety limits

Simulation only. Battery-powered computer or phone, unplugged or on its normal charger as manufactured; no mains wiring, no opened equipment, nothing connected to household electricity. No lasers, no high voltage, no chemicals. The tunnelling devices in this sprint involve kilovolt fields and nanometre gaps in real life; here they stay numbers on a screen, which is the correct first encounter.

## Steps

1. Predict first, on paper: electron, L = 1 nm, V₀ = 5 eV. Infinite-well E₁ to E₄, estimated bound-state count, expected finite-well E₁ range. Write predictions down before coding; the comparison is the point.
2. Code the finite-well matching equations. For even states, k tan(kL/2) = κ; for odd states, −k cot(kL/2) = κ, with k from E and κ from V₀ − E. Scan E from near 0 to V₀ in fine steps, detect sign changes of each equation's two sides difference, and refine by bisection. Handle tangent poles carefully: scan finely and bracket roots, do not trust a single coarse pass.
3. List all bound energies found. Compare count and values with Topic 3's estimates (about 0.25, 1.0, 2.2, and a shallow fourth state) and with infinite-well values. Plot ψ for the ground and highest bound state, showing tails; measure tail decay length from the plot and compare with 1/κ.
4. Repeat for V₀ = 0.3 eV, L = 10 nm, effective mass 0.067 electron masses (scale masses in k and κ). Compare E₁ with the 0.04 eV heterostructure estimate in Topic 3.
5. Code barrier transmission T ~ e^(−2κa) and the fuller formula T = 1/[1 + V₀² sinh²(κa)/(4E(V₀−E))] from Topic 5. Tabulate T for V₀ − E = 1 eV at a = 0.2, 0.5, 1.0, 1.5, 2.0 nm; plot log₁₀T versus a and confirm a straight line with slope −2κ/ln(10).
6. Device audit, choose one: (a) STM: compute current ratio for gap change 0.1 nm at κ = 10.5 nm⁻¹ and the distance resolution for 1% current precision. (b) Flash: exponent and T for 8 nm oxide, κ = 8.9 nm⁻¹, storage versus programming field-thinned barrier from Topic 8, Example 1. (c) Diode data: find published current-voltage data for a tunnel or Zener diode, identify the tunnelling regime, and estimate barrier width from breakdown field if data allow.
7. Write a half-page summary: where analytic estimates matched numerics, where they failed, and which exponent you would now trust for a design decision.

## What to observe and record

Record predictions beside numerical results, bound-state count versus V₀ and L, tail decay lengths versus 1/κ, log₁₀T slope versus predicted −2κ/ln(10), and prefactor effect: ratio of exact T to bare exponential across your table. Note any root your scan missed and how you caught it.

## Expected results

L = 1 nm, V₀ = 5 eV: four bound states near 0.25, 1.0, 2.2, and roughly 4 eV, all below infinite-well 0.376, 1.50, 3.38, 6.0 eV; highest state's tail extends several tenths of a nanometre, ground state's about 0.09 nm. Heterojunction case E₁ near 0.03–0.05 eV. Barrier table at 1 eV deficit: T near 0.13, 0.006, 3.6 × 10⁻⁵, 2 × 10⁻⁷, 1.3 × 10⁻⁹ for the widths listed, exact formula within a factor of a few above the bare exponential. Log plot straight; slope about −4.45 per nm. STM audit: factor about 0.12 per 0.1 nm, resolution near 0.0005 nm at 1% precision. Flash audit: storage exponent about 142, programming exponent about 18.

## Troubleshooting

Missing bound state: scan step too coarse near tangent poles, or sign-change logic fooled by a pole rather than a root; plot the matching function and inspect. Energies above infinite-well values: sign error in κ or mass units; check κ = 5.12 nm⁻¹ at 1 eV deficit as a unit test. T above 1: prefactor formula misapplied outside thick-barrier regime, or sinh overflow for large κa; work in logarithms. Plots show growing tails: wrong exponential sign outside the well. Solver disagrees with estimates by orders of magnitude: almost always eV versus joules or nm versus metres; convert everything to eV and nm at input.

## Harder variation

Replace the rectangular barrier with a triangular one, V(x) falling linearly under field F, and compute the WKB exponent integral numerically for work function 4.5 eV at fields 10⁹ to 5 × 10⁹ V/m. Plot log T versus 1/F and confirm Fowler-Nordheim straight-line behaviour. Then model a double barrier with a well between, scanning incident energy for transmission resonances, and measure resonance width versus barrier thickness. Both extensions reuse your solver skeleton; budget another 90 minutes.
