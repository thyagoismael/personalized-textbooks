# Practical Project — PHYS-089 Simulating Chain Reactions and Fusion Power

Optional, for interest only: not an assignment, not evaluated or graded, does not unlock the next sprint, not fed back unless you discuss it.

## Goal

Simulate neutron generations, delayed-neutron control, decay heat, and the fusion triple product with a spreadsheet or Python, and compare fission and fusion energy scales using only published data and arithmetic.

## Physics used

Multiplication k_{eff} compounds by generation; reactivity ρ = (k_{eff} − 1)/k_{eff}; one dollar equals delayed fraction β ≈ 0.0065 for ^{235}U. Fission releases about 200 MeV; D–T fusion releases 17.6 MeV, of which 3.5 MeV heats the plasma. Ignition needs triple product nTτ_{E} near 3 × 10^{21} keV·s/m^{3} for D–T. Decay heat falls from about 6.5 percent of full power at shutdown to about 0.4 percent after one day.

## Materials

Computer or phone with Python or a spreadsheet; notebook. No other materials. Cost: zero beyond equipment already owned. Battery-powered devices only if any hardware is used at all; this project needs none.

## Estimated cost and time

Zero cost; 1–3 hours.

## Safety limits

Simulation and data analysis only. Do not use, seek, or handle any radioactive material, neutron source, or fissile material. Do not build high-voltage devices, plasma devices, particle accelerators, or vacuum discharge apparatus. No mains-powered experimental hardware is needed or permitted for this project; a battery-powered computer or phone running a simulation is the entire apparatus.

## Procedure

1. Generations: tabulate population after 10, 50, 100, and 500 generations for k_{eff} = 0.99, 0.999, 1.000, 1.001, and 1.01. Plot population against generation on a logarithmic scale.
2. Source multiplication: for k_{eff} = 0.90, 0.95, 0.98, and 0.99, compute 1/(1 − k_{eff}) and explain its use during fuel loading.
3. Delayed control: using T ≈ (β − ρ)/(λρ) with β = 0.0065 and λ = 0.078 s^{-1}, tabulate reactor period for ρ = 10, 50, 100, 250, and 500 pcm. Mark where the formula fails as ρ approaches β.
4. Energy scales: compute joules per kilogram for fission of ^{235}U, D–T fuel, coal at 24 MJ/kg, and petrol at about 46 MJ/kg. Present as a bar chart on a logarithmic scale.
5. Decay heat: using 6.5, 1.5, and 0.4 percent at shutdown, one hour, and one day for a 3000 MW thermal reactor, compute megawatts and the water boil-off rate at each time (latent heat 2.26 × 10^{6} J/kg).
6. Triple product: tabulate nTτ_{E} for a tokamak-like case (n = 10^{20} m^{-3}, T = 15 keV, τ_{E} = 2 s), a smaller device (n = 5 × 10^{19}, T = 8 keV, τ_{E} = 0.5 s), and an inertial case (n = 10^{31}, T = 10 keV, τ_{E} = 10^{-10} s). Compare with 3 × 10^{21}.
7. Waste decay: plot remaining fraction of caesium-137 (half-life 30.1 years) and plutonium-239 (half-life 24,100 years) over 0–1000 years on logarithmic axes.

## Observe and record

How small reactivity changes compound; where delayed neutrons keep periods manageable; the orders of magnitude separating chemical and nuclear energy; how long decay heat remains an industrial-scale cooling problem; and which triple-product factor each confinement approach relies on.

## Expected results

Population ratios follow k_{eff} raised to the generation count; periods shrink from minutes toward seconds as reactivity approaches one dollar; nuclear energy densities exceed chemical ones by roughly a million times per kilogram; decay heat is still about 12 MW after one day; tokamak and inertial cases reach comparable triple products by opposite routes; caesium decays away in centuries while plutonium barely changes in a millennium.

## Troubleshooting

Exploding populations usually mean k_{eff} was applied as an additive increment rather than a multiplier. Periods turning negative mean ρ exceeded β, outside the approximation. Triple-product errors are usually unit errors: density in m^{-3}, temperature in keV, time in seconds.

## Harder variation

Add a simple point-kinetics simulation with one delayed-neutron group and a negative temperature feedback term. Insert a reactivity step, then a slow ramp, and find feedback strengths that keep power excursions bounded. Compare behaviour below and above one dollar, and state clearly why the above-one-dollar regime is excluded from reactor operation.
