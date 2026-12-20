# Topic 7 — Confinement, Tokamaks, and ITER

A fusion plasma at 150 million kelvin cannot touch any material wall; it would melt the wall and cool itself instantly. Confinement means holding the plasma away from walls long enough, at high enough density and temperature, to satisfy the Lawson criterion. Two strategies dominate. Magnetic confinement uses fields to cage charged particles in a toroidal chamber for seconds. Inertial confinement compresses a fuel capsule so violently that fusion occurs before it can fly apart, in nanoseconds. This topic explains both, and examines ITER, the large international tokamak built to demonstrate burning-plasma physics at reactor scale.

## Magnetic confinement and the tokamak

Charged particles spiral around magnetic field lines, so a suitably shaped field can keep plasma from reaching walls. The tokamak confines plasma in a torus: external coils produce a toroidal field around the ring, while a large current driven through the plasma itself generates a poloidal field, and the combined helical field lines wind around the torus, preventing particles from drifting out. ITER's parameters indicate the scale: major radius 6.2 m, minor radius 2.0 m, plasma volume about 830 m^{3}, toroidal field 5.3 T from superconducting magnets, plasma current 15 million amperes. Its goal is Q = 10: 500 MW of fusion power from 50 MW of external heating, in pulses of about 400 seconds. ITER will not generate electricity; it is a physics and engineering demonstration whose successor, a demonstration power plant, would add tritium breeding, materials qualification, and a turbine.

Heating a plasma to 15 keV uses several methods. Ohmic heating from the plasma current works at low temperature but fades as resistivity falls. Neutral beam injection fires fast neutral atoms into the plasma, where they ionise and deposit energy by collisions. Radio-frequency waves at ion or electron cyclotron resonances heat selectively, like a microwave oven tuned to particle gyration frequencies. Once fusion begins, alpha particles provide self-heating; at Q = 10 they supply most of the heating, and the plasma becomes a burning plasma whose behaviour is dominated by its own fusion products — the regime ITER exists to explore.

## Stability, turbulence, and the divertor

Confining plasma is not only a matter of field strength. Plasma pressure pushes outward; current-driven instabilities can kink or tear the plasma; edge-localised modes, ELMs, periodically expel bursts of energy at the plasma boundary; and turbulence across field lines leaks heat far faster than classical collisions predict, setting the confinement time in practice. A disruption — sudden loss of confinement — dumps plasma energy and induces large electromagnetic forces in the vessel, so ITER needs disruption prediction and mitigation, including shattered pellet injection to radiate energy benignly. The boundary plasma is guided by field lines to a divertor, a specialised exhaust region where heat flux can reach about 10 MW/m^{2} in steady operation, comparable to a spacecraft re-entry surface, handled by tungsten armour and active cooling. Impurities must be screened in the divertor so they do not poison the core.

Superconducting magnets make steady or long-pulse operation possible without resistive losses, but demand cryogenics near 4 K and protection against quenches, where superconductivity collapses locally. ITER uses niobium–tin and niobium–titanium conductors. Newer high-temperature superconductors promise much stronger fields in compact devices; since fusion power density rises steeply with field — roughly as B^{4} at fixed beta and size scaling — private ventures pursue smaller, high-field tokamaks as a faster route. The stellarator alternative twists external coils to confine plasma without a large plasma current, avoiding disruptions and easing steady-state operation, at the cost of complex three-dimensional coil geometry; modern stellarators with optimised shapes have revived interest.

## Inertial confinement

Inertial confinement fusion implodes a millimetre-scale capsule of frozen D–T fuel using laser or particle beams. In indirect drive, lasers heat the inside of a small hohlraum, bathing the capsule in X-rays that ablate its surface and rocket the remaining shell inward, compressing fuel to densities of hundreds of grams per cubic centimetre and creating a central hot spot above 5 keV. If the hot spot ignites, alpha heating propagates burn into the surrounding dense fuel before disassembly in about 10^{-10} s. In December 2022 the National Ignition Facility achieved target gain above one: about 2.05 MJ of laser energy delivered to the target produced about 3.15 MJ of fusion energy. That is scientific ignition, not a power plant: the lasers drew hundreds of megajoules of electricity, fire a few shots per day, and targets are precision-made single-use objects. A power version needs efficient, rapid-fire drivers, cheap mass-produced targets, and a chamber surviving repeated micro-explosions — a different engineering universe from a tokamak, pursued in parallel.

## The blanket: tritium breeding and neutron economy

A D–T reactor consumes tritium and emits neutrons; the blanket surrounding the plasma must turn those neutrons into new tritium and into useful heat. The key reactions are

$$ ^{6}Li + n → T + ^{4}He + 4.8 MeV $$

$$ ^{7}Li + n → T + ^{4}He + n - 2.47 MeV $$

The lithium-6 reaction is exothermic and works with slow neutrons; lithium-7 needs fast neutrons but returns a neutron to the economy. Neutron multipliers such as beryllium or lead, via (n,2n) reactions, help reach a tritium breeding ratio above 1.0, accounting for decay, processing losses, and incomplete blanket coverage where ports and divertor interrupt it. Breeding ratio margins are thin — designs target about 1.05–1.15 — and no reactor-scale blanket has yet demonstrated self-sufficient tritium breeding in a fusion neutron spectrum. This, with neutron damage to structural materials (displacements per atom, helium embrittlement from transmutation), is among the hardest unsolved engineering problems. Fusion neutrons at 14.1 MeV damage materials far more aggressively per neutron than fission neutrons, and test facilities using accelerator-driven neutron sources are being built to qualify steels and tungsten for reactor lifetimes.

## Status and honest assessment

No device has yet produced net electric power from fusion. Burning-plasma physics, tritium self-sufficiency, materials endurance, remote maintenance, and economic competitiveness remain to be demonstrated, and claims should be judged by triple product, Q, breeding ratio, and materials data.

> **Misconception:** ITER is a prototype power station that will feed electricity to the grid, and its delays mean fusion physics has failed. ITER is an experiment: it has no turbine, and its mission is to demonstrate a burning plasma at Q = 10 and test blanket modules and remote handling. Its schedule reflects the difficulty of building a first-of-a-kind machine with superconducting magnets, a vacuum vessel, and nuclear licensing — engineering and project realities layered on top of plasma physics that has steadily advanced in smaller devices.

## Worked examples

**Example 1 — ITER Q and alpha heating.** ITER targets 500 MW fusion power with 50 MW external heating. Alpha power is 3.5/17.6 of fusion power: about 100 MW. Total plasma heating is thus about 150 MW, of which alphas supply two thirds. Q = 500/50 = 10 by definition, yet the plasma is not ignited, since removing external heating would leave alpha heating below losses at that operating point. This distinguishes high-Q burning plasma from ignition.

**Example 2 — Neutron wall load.** If 400 MW of neutron power (80 percent of 500 MW) crosses a first-wall area of about 600 m^{2}, the average neutron wall load is 400/600 ≈ 0.67 MW/m^{2}. A power reactor at higher power density might see 2–5 MW/m^{2} for years, accumulating tens of displacements per atom in steel. The number explains why materials, not plasma physics alone, may set reactor lifetime and availability.

**Example 3 — Target gain versus wall-plug gain.** A laser facility delivers 2.05 MJ to a target and obtains 3.15 MJ fusion energy: target gain 1.54. If the laser system draws 300 MJ of electricity per shot, wall-plug gain is 3.15/300 ≈ 0.011. For net electricity at 40 percent conversion, fusion output must exceed electrical input divided by 0.4, requiring target gains of order 50–100 with efficient drivers. The gap between ignition physics and power engineering is quantified by this ratio.

## Exercises

1. A tokamak has B = 5.3 T. Compute magnetic pressure and compare with plasma pressure at n = 10^{20} m^{-3}, T = 15 keV from Topic 6. What beta results, and why not simply raise beta to 100 percent?
2. Explain why a tokamak needs both toroidal field and plasma current, and what a stellarator does differently.
3. ITER burns tritium at 500 MW fusion power. Using Topic 6, estimate tritium consumption per 400 s pulse and per year of 1000 such pulses.
4. A blanket must achieve breeding ratio 1.10 while 5 percent of neutrons are lost to ports and structure. Explain qualitatively how lithium-7 and neutron multipliers help, and why margin matters given tritium decay.
5. Compare magnetic and inertial confinement on density, confinement time, repetition or pulse length, and main engineering obstacles to power production.
6. Fusion power density scales steeply with magnetic field. If field doubles at fixed size and beta, by what factor does the B^{4} scaling raise power density, and what limits field increase in practice?

### Solutions

1. Magnetic pressure = B^{2}/(2μ_{0}) = 28.1/(2.51 × 10^{-6}) ≈ 1.12 × 10^{7} Pa. Plasma pressure about 4.8 × 10^{5} Pa, so beta ≈ 4.3 percent. Beta is limited by magnetohydrodynamic stability: beyond a few percent in conventional tokamaks, pressure-driven instabilities degrade or destroy confinement long before pressure balance is reached.
2. A purely toroidal field has stronger field on the inner side of the torus, causing charge-dependent drifts that separate charge and expel plasma. Plasma current adds a poloidal field, making field lines helical so particles sample inner and outer regions and drifts average out. A stellarator creates the helical twist with shaped external coils instead, needing no large plasma current.
3. Consumption is about 76 g per day at continuous 500 MW, i.e. 0.88 mg per second. Per 400 s pulse: about 0.35 g. For 1000 pulses: about 350 g. ITER's tritium supply is therefore measured in kilograms over its programme, sourced from existing fission-reactor production.
4. Lithium-7 reactions return a neutron while making tritium, and beryllium or lead (n,2n) reactions multiply neutrons, compensating losses. Margin above 1.0 must cover tritium decay (5.5 percent per year), processing hold-up, incomplete extraction, and reserve inventory; a breeding ratio barely above 1.0 on paper can still starve the reactor.
5. Magnetic: n ≈ 10^{20} m^{-3}, seconds-long confinement, quasi-steady pulses, obstacles are stability, divertor heat, magnets, and materials. Inertial: n ≈ 10^{31} m^{-3}, 10^{-10} s confinement, single-shot capsules, obstacles are driver efficiency, target cost and repetition rate, and chamber survival.
6. Doubling B gives 2^{4} = 16 times the power density in this scaling, motivating high-field compact designs. Limits include superconductor critical field and current, mechanical stress scaling as B^{2}, quench protection, and cost.

## Essay prompts

1. ITER aims at Q = 10 without generating electricity. Explain what burning-plasma questions only a device of this scale can answer, and why smaller experiments, however successful, cannot substitute.
2. Assess the claim that fusion is always thirty years away. Use triple-product progress, JET and ignition results, and the unsolved problems of breeding and materials to give a balanced judgement.
