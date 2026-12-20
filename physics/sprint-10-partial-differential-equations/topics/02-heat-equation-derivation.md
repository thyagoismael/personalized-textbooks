# 2. The Heat Equation: Derivation and Meaning

Put a steel rod with one end in boiling water. The far end warms slowly, then faster, then levels off. Nothing material travels along the rod; energy does, by conduction. The heat equation is bookkeeping: energy conservation plus one empirical law, Fourier's law of conduction. Deriving it once, carefully, teaches a pattern you will reuse for waves, diffusion of chemicals, and current flow: a conservation law (rate of change = flux in − flux out + source) combined with a constitutive law (flux proportional to a gradient).

## Setup and assumptions

Consider a thin rod along x, 0 ≤ x ≤ L, uniform cross-section area A [m²], insulated on its sides so temperature u(x, t) [K or °C] depends only on x and t. Material properties, assumed constant: density ρ [kg/m³], specific heat s [J/(kg·K)] (energy to raise 1 kg by 1 K), thermal conductivity k [W/(m·K)]. These assumptions — thin, insulated sides, constant properties, no internal heating yet — are what make the equation simple. Note them; engineering failures often come from forgetting which assumption broke.

**Fourier's law:** heat flux q [W/m²], energy per unit area per unit time flowing in the +x direction, is

q = −k ∂u/∂x.

The minus sign is physics: heat flows from hot to cold, down the temperature gradient. If u decreases with x (uₓ < 0), q > 0: flow in +x direction, toward the cold end. Good.

## Conservation on a slice

Take a slice between x and x + Δx. Its mass is ρAΔx, so its thermal energy (relative to a reference) is E = ρAΔx·s·u, and dE/dt = ρAsΔx·uₜ (approximately, treating u as the slice average). Energy enters through the left face at rate A·q(x, t) and leaves through the right face at rate A·q(x + Δx, t). With no source:

ρAsΔx·uₜ = A[q(x, t) − q(x + Δx, t)] = −AΔx·∂q/∂x (in the limit Δx → 0).

Cancel AΔx: ρs uₜ = −qₓ. Insert Fourier's law q = −k uₓ, with k constant: ρs uₜ = k uₓₓ, i.e.

uₜ = α² uₓₓ, with α² = k/(ρs), the **thermal diffusivity** [m²/s].

Read it physically: uₜ is large where uₓₓ is large. uₓₓ is curvature. At a temperature peak, uₓₓ < 0, so the peak cools. In a valley, uₓₓ > 0, the valley warms. Where the profile is a straight line, uₓₓ = 0 and temperature does not change even though heat flows through — inflow equals outflow. That last point is the one beginners miss.

Typical α² values: copper ≈ 1.1×10⁻⁴ m²/s, steel ≈ 1.7×10⁻⁵, concrete ≈ 5×10⁻⁷, wood ≈ 1×10⁻⁷, air ≈ 2×10⁻⁵ (but tiny heat capacity). Diffusivity sets the timescale: heat penetrates a distance of order √(α²t), so the time to affect a length L is of order L²/α². For a 0.1 m steel piece: (0.1)²/(1.7×10⁻⁵) ≈ 590 s, about 10 minutes. For 0.1 m of concrete: 0.01/(5×10⁻⁷) = 20,000 s, about 5.6 hours. Same thickness, factor 34 in time. This L² scaling — double the thickness, quadruple the time — is the single most useful estimate in diffusion problems.

## Sources, higher dimensions, steady state

With internal heating Q(x, t) [W/m³] (electric resistance, chemical reaction), conservation gains a term: ρs uₜ = k uₓₓ + Q. In three dimensions, uₜ = α²∇²u where ∇²u = uₓₓ + u_yy + u_zz is the **Laplacian**. The same equation with concentration instead of temperature is Fick's diffusion law; with probability density it describes random walks and, in finance, option pricing after a change of variables. Steady state means uₜ = 0, giving uₓₓ = 0 in 1D (linear profile) and ∇²u = 0 in general — Laplace's equation, Topic 6. So Laplace is not a new subject; it is heat flow that has finished changing.

> **Misconception:** "Temperature changes where the gradient is steepest." No: it changes where curvature is largest. A rod with a perfectly linear profile from 100 °C to 0 °C has a steep gradient everywhere and (if ends are held) never changes. A rod at uniform 50 °C except one hot spot has small gradients far away but the spot cools fast because curvature there is large and negative.

## Worked example 1: flux and timescale

A steel rod (k = 50 W/(m·K)) has uₓ = −200 K/m at some point. Flux q = −k uₓ = 10,000 W/m² in +x direction. Through A = 1 cm² = 10⁻⁴ m², that is 1 W. Check sign and units: W/(m·K) × K/m = W/m². Correct. How long for a thermal signal to cross L = 0.5 m of steel (α² = 1.7×10⁻⁵)? t ~ L²/α² = 0.25/(1.7×10⁻⁵) ≈ 14,700 s ≈ 4.1 hours. Limiting check: copper, α² six times larger, gives about 40 minutes. Plausible: a copper rod in a flame gets hot at the far end in minutes, not seconds, not days.

## Worked example 2: a solution and its meaning

u(x, t) = 100 − 50x/L is a steady solution: uₜ = 0, uₓₓ = 0. It fits ends held at 100 and 50. Now perturb: u = 100 − 50x/L + 10e^(−α²π²t/L²)sin(πx/L). The perturbation vanishes at both ends, so BCs still hold; Topic 1 verified the sine-exponential piece solves the PDE, and by linearity so does the sum. The bump of initial height 10 K decays with time constant τ = L²/(α²π²). For L = 0.5 m steel: τ = 0.25/(1.7×10⁻⁵ × 9.87) ≈ 1,490 s ≈ 25 minutes. After 25 min the bump is 10/e ≈ 3.7 K; after 75 min, 10e⁻³ ≈ 0.5 K. Note τ is smaller than the crude L²/α² estimate by π² ≈ 10: the estimate gives the right order, the mode calculation gives the number.

## Boundary conditions in heat language

Dirichlet: end held at fixed temperature (large reservoir, ice bath). Neumann uₓ = 0: insulated end, no flux. Robin: surface losing heat to air, −k uₓ = h(u − u_air) at the right end, with h the heat-transfer coefficient [W/(m²·K)]. Which one applies is a modelling decision, not mathematics: a metal end clamped to a big block is Dirichlet; the same end wrapped in foam is Neumann; exposed to a fan, Robin with large h. Choosing wrong BCs is the most common way a correct PDE gives a wrong engineering answer.

## Exercises

1. Derive the equation when k depends on x: show ρs uₜ = ∂ₓ(k uₓ). When does it reduce to uₜ = α²uₓₓ?
2. A copper bar (k = 400) has gradient uₓ = +50 K/m. Find q, its direction, and power through 2 cm².
3. Estimate the time for heat to penetrate 5 cm of wood (α² = 1×10⁻⁷) and 5 cm of copper (1.1×10⁻⁴).
4. Verify u = e^(−α²t)·cos(x) solves uₜ = α²uₓₓ. What BCs at x = 0, π does it satisfy (Dirichlet or Neumann)?
5. A rod has profile u = 80 − 30(x/L)² at one instant (ends not held). Where is it cooling or warming fastest, and at what rate if α² = 10⁻⁵, L = 0.3 m? Compute uₜ from the PDE.
6. Steady rod, ends 0 °C and 90 °C, L = 0.9 m, k = 50, A = 2×10⁻⁴ m². Find profile, flux, and total power. Check units.
7. With uniform source Q and ends held at 0, steady state satisfies k uₓₓ + Q = 0. Solve for u(x) on 0 ≤ x ≤ L and find the maximum. (Integrate twice.)
8. A wall 0.2 m concrete (α² = 5×10⁻⁷): estimate how long a daily temperature swing takes to cross it. Comment on why thick walls smooth day-night swings.

## Solutions

1. q = −k(x)uₓ, ρs uₜ = −qₓ = ∂ₓ(k uₓ) = k uₓₓ + k′uₓ. Reduces when k is constant (k′ = 0), giving α² = k/(ρs).
2. q = −400×50 = −20,000 W/m²: flow in −x direction (temperature increasing with x, heat flows back toward smaller x). Power magnitude 20,000 × 2×10⁻⁴ = 4 W.
3. Wood: t ~ (0.05)²/10⁻⁷ = 25,000 s ≈ 6.9 h. Copper: 0.0025/(1.1×10⁻⁴) ≈ 23 s. Factor about 1000, the ratio of diffusivities.
4. uₜ = −α²u; uₓ = −e^(−α²t)sin x; uₓₓ = −u. So α²uₓₓ = −α²u = uₜ. uₓ(0, t) = uₓ(π, t) = 0: Neumann (insulated ends). Dirichlet values are u(0,t) = e^(−α²t), u(π,t) = −e^(−α²t), not fixed.
5. uₓₓ = −60/L², constant. uₜ = α²uₓₓ = −60×10⁻⁵/0.09 ≈ −0.0067 K/s ≈ −0.4 K/min everywhere (the profile is a parabola, curvature uniform). It cools everywhere at the same rate at this instant; ends will not stay at their values unless held, which would change the profile near them.
6. u = 90x/L = 100x (°C, x in m). uₓ = 100 K/m, q = −50×100 = −5,000 W/m² (toward x = 0, the cold end — correct direction). Power = 5,000 × 2×10⁻⁴ = 1 W.
7. uₓₓ = −Q/k. Integrate: uₓ = −Qx/k + C₁; u = −Qx²/(2k) + C₁x + C₂. u(0) = 0 gives C₂ = 0; u(L) = 0 gives C₁ = QL/(2k). So u = Qx(L − x)/(2k), a parabola, maximum at x = L/2: u_max = QL²/(8k). Units: (W/m³·m²)/(W/(m·K)) = K. Correct.
8. t ~ (0.2)²/(5×10⁻⁷) = 80,000 s ≈ 22 h. Comparable to the 24 h cycle, so the inner surface sees a strongly damped, delayed version of the outside swing. Thicker wall, L² law, even more damping.

## Essay prompts

1. Explain why a linear temperature profile is steady despite heat flowing, to someone who thinks "flow means change". Use the slice argument.
2. The heat equation predicts a temperature change instantly at any distance, however small. Is that physical? What would you expect a more exact theory to change, and when does it matter in practice?
3. A cook says doubling a roast's thickness doubles cooking time. Use the L² law to correct him, and state the assumptions behind your correction.

## Summary

Heat conduction = conservation + Fourier's law q = −k uₓ, giving uₜ = α²uₓₓ with α² = k/(ρs). Change is driven by curvature, not gradient. Penetration distance grows like √(α²t); times scale as L²/α². Sources add a term; steady state is Laplace's equation.

What you can now do: derive the heat equation, compute fluxes and diffusion timescales, and choose Dirichlet/Neumann/Robin conditions from a physical description.

Forward link: Topic 3 solves this equation on a finite rod by separation of variables, using Fourier series from PHYS-009.
