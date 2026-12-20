# Practical Project — PHYS-069 Simulating Scattering: Phase Shifts, Resonances, and a Ripple Tank

This project is optional, for interest and embodiment only. It is not an assignment, is not evaluated or graded, does not unlock the next sprint, and is not fed back unless you voluntarily choose to discuss it.

## Goal

Simulate s-wave scattering from a spherical square well and watch the phase shift, cross section, and resonance appear as you change well depth and energy; then, if you like, watch real waves scatter from an obstacle in a shallow tray of water and compare the shadow and ripples with the optical theorem's picture.

## Physics used

For a spherical well of radius R and depth V₀, matching logarithmic derivatives at r = R gives the s-wave phase shift δ₀(k). The cross section is σ₀ = (4π/k²) sin²δ₀. When a bound state is near threshold, δ₀ passes rapidly through π/2 and σ₀ peaks: a resonance. The scattering length a_s = −lim (tan δ₀)/k as k → 0 summarises low-energy scattering in one number, and σ → 4πa_s². In the ripple tray, the obstacle removes energy from the forward wave and redistributes it into scattered ripples; the darkened forward region is the classical cousin of Im f(0).

## Materials

- Computer or phone with Python or a spreadsheet (R$ 0)
- Optional: shallow tray or baking pan, water, a coin or bottle cap as obstacle, phone flashlight/torch held low, ruler (household, R$ 0)
- Notebook for recorded values

## Estimated cost and time

R$ 0 with household items. Simulation 1–2 hours; ripple tray 30 minutes.

## Safety limits

Water and electronics do not mix: keep the phone above and away from the tray, dry hands before touching chargers. No lasers needed; a torch is enough. Nothing here needs mains electricity near water.

## Procedure

1. Choose units fm and MeV. For a neutron-like particle use h²/(2m) with h/(2π) = 197 MeV·fm and m c² = 939 MeV, so (h/(2π))²/(2m) ≈ 20.7 MeV·fm². Set R = 2.0 fm.
2. For well depths V₀ = 10, 30, 50, 80 MeV, compute K = √((E + V₀)/20.7) fm⁻¹ and k = √(E/20.7) fm⁻¹ for E from 0.01 to 20 MeV. Solve K cot(KR) = k cot(kR + δ₀) for δ₀, keeping δ₀ continuous as E varies.
3. Plot or tabulate δ₀(E) and σ₀(E) = (4π/k²) sin²δ₀. Mark where δ₀ crosses π/2.
4. Extract a_s from the low-energy slope and compare 4πa_s² with σ₀ at the lowest E.
5. Ripple tray: fill to ~5 mm depth, place the obstacle, generate gentle straight ripples by tapping a ruler along one edge. Observe the shadow behind the obstacle and curved scattered ripples at the sides. Photograph from above if possible.

## What to observe and record

- Depths at which a resonance enters the energy window, and its width.
- Whether σ₀ respects the unitarity cap 4π/k² everywhere.
- Sign and size of a_s for each depth; where |a_s| becomes huge.
- In the tray: shadow sharpness vs obstacle size compared with ripple wavelength.

## Expected results

Shallow wells: small δ₀, small σ. Near the depth where the first bound state forms (K R ≈ π/2 at E = 0), |a_s| grows large and low-energy σ approaches the unitarity limit. Deeper wells show δ₀ starting near π (Levinson) and resonances at finite E. In the tray, obstacles much smaller than the wavelength cast almost no shadow; obstacles comparable to it scatter strongly — the same kR logic as partial waves.

## Troubleshooting

- δ₀ jumps by π between neighbouring energies: unwrap it; phase shifts are defined modulo π, continuity is physical.
- σ₀ above 4π/k²: arithmetic error; unitarity forbids it.
- Ripples reflect off tray walls and muddle the pattern: use a larger tray, gentler taps, observe early before reflections return.

## Harder variation

Add the p-wave: solve the l = 1 matching with spherical Bessel functions (scipy if available) and plot σ₀ + σ₁. Find the energy where p-wave takes over, and compare with kR ≈ 1. Then model a Breit-Wigner fit to your resonance peak and extract Γ and lifetime.
