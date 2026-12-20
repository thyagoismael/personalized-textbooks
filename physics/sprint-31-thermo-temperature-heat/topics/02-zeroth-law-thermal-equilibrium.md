# 2. The Zeroth Law and Thermal Equilibrium

Put a thermometer in a cup of coffee and wait. The reading climbs, slows, and settles. That settling is not a detail; it is the foundation of temperature measurement. The thermometer and coffee have reached a state where no net energy flows between them. If that state were not well defined and transitive, comparing temperatures of objects that never touch would be meaningless, and every temperature table in engineering would collapse.

## Thermal contact and equilibrium

Two systems are in **thermal contact** when energy can pass between them as heat, through a conducting wall, direct contact, or radiation exchange. A wall that allows this readily is **diathermal**. A wall that blocks it, ideally completely, is **adiabatic**: a good vacuum flask approximates it, no real wall achieves it perfectly.

**Thermal equilibrium** is the state reached when systems in thermal contact show no further macroscopic change: no net energy flow, temperatures equal and steady. Microscopic motion does not stop. Molecules keep colliding and exchanging energy; the net flow is zero. Equilibrium is a balance, not stillness. A lake surface and air above it may exchange evaporation and radiation continuously while temperatures stay nearly fixed; if net flows persist and gradients remain, call it a steady state, not full equilibrium.

Equilibration takes time. A thin thermocouple in stirred water settles in seconds. A large water tank, a concrete wall, or a roast in an oven takes minutes to hours because energy must conduct through material and because the object's heat capacity is large. Reading too early is measuring the approach, not the destination. Every practical temperature measurement therefore has two questions: is the sensor accurate, and has it equilibrated with the right thing?

## The zeroth law

The **zeroth law of thermodynamics** states: if system A is in thermal equilibrium with system C, and system B is also in thermal equilibrium with C, then A and B are in thermal equilibrium with each other.

It is called zeroth because it was recognised as more fundamental than the first and second laws after those were already numbered. Its content is transitivity of equilibrium. Let C be a thermometer. If A equilibrates with C at a reading of 60 °C, and B also equilibrates with C at 60 °C, then A and B, placed in contact, exchange no net energy. They have the same temperature. Without this law, "same temperature" would not be an equivalence relation and a thermometer could not transfer comparisons between objects and times.

This sounds obvious until you notice what it excludes. Feeling equally hot to a hand is not transitive and not reliable, because skin senses heat flow rate and adapts. Colour is not temperature. The zeroth law elevates one specific relation — no net flow on contact — into the definition that makes temperature a state property of each system.

## Temperature as a state variable

A **state variable** (state function) depends only on the system's current state, not on how it got there. Temperature, pressure, volume, and internal energy are state variables. Heat and work are not; they describe transfers during a process. Topic 3 develops that split.

Because temperature is a state variable, a system in internal equilibrium has one temperature. A system with strong internal gradients does not. A metal rod with one end in a flame and the other in ice has a temperature distribution T(x), not a temperature. Parts of it may each be in **local equilibrium**, meaning small regions are internally equilibrated even while the whole is not. Much of engineering heat transfer lives in that regime: local temperature is meaningful, global equilibrium is absent, and energy flows down the gradient.

## Worked example 1: the thermometer perturbs the sample

A 0.050 kg glass thermometer, specific heat about 840 J/(kg·K), starts at 20 °C and is placed in 0.200 kg of water at 60 °C. Ignore losses. Heat capacity of thermometer: C_th = 0.050 × 840 = 42 J/K. Water: C_w = 0.200 × 4186 ≈ 837 J/K. Equilibrium temperature is the heat-capacity-weighted average (derived in Topic 4):

T_f = (42×20 + 837×60)/(42+837) = (840 + 50,220)/879 ≈ 58.1 °C.

The thermometer reads 58.1 °C, but the water started at 60 °C. The act of measurement cooled the sample by almost 2 degrees. With 2 kg of water instead, C_w ≈ 8372 J/K and T_f ≈ 59.8 °C, a negligible error. Lesson: sensor thermal mass must be small compared with the sample, or the correction must be made. This is not pedantry; it is why a probe in a small sauce pan or a thin electronic component misleads.

Check the direction and size: final temperature lies between 20 and 60, much closer to 60 because water's heat capacity dominates. Any answer outside the interval, or closer to the thermometer, signals an algebra error.

## Worked example 2: equilibrium versus steady state

A house wall on a hot afternoon: outside surface 38 °C, inside surface 29 °C, room air 27 °C. Temperatures at each point may be nearly constant over an hour while energy conducts steadily inward. That is a **steady state with heat flow**, not thermal equilibrium of the wall-room-outside system. If the house were perfectly insulated and left alone, gradients would decay toward one uniform temperature: equilibrium, and useless as a house. Engineering usually maintains controlled non-equilibrium — refrigerators, ovens, engines all live on maintained temperature differences — and pays energy to sustain them.

Contrast a sealed insulated box containing hot water and cold metal. Left alone, they approach one common temperature and net flow stops. No work is extracted, no difference remains. Equilibrium is where spontaneous change ends. The second law, a later sprint, explains why that direction is one-way.

> **Misconception:** "In thermal equilibrium everything stops moving, and equal temperature means equal internal energy." Neither holds. Molecular motion continues; only net transfer vanishes. And equal temperature does not imply equal internal energy: 1 kg of water and 1 kg of aluminium at 50 °C have very different internal energies and heat capacities, yet in contact they exchange no net energy. Temperature equality is about tendency to transfer, not amount stored.

## How equilibrium is approached

Near equilibrium, net heat flow rate is often roughly proportional to temperature difference. That gives exponential approach: the difference decays with a characteristic time set by heat capacity divided by thermal conductance. Newton's cooling law, Topic 8, is that model. Practically: the last degree takes as long as the first several. Waiting for a reading to stop changing in the last displayed digit can waste time; waiting a few time constants gets within a fraction of a percent. Knowing which precision the decision needs is part of measurement.

Radiative contact complicates "contact": objects exchange radiation across vacuum, so the Sun heats Earth with no material medium. Thermal contact in the zeroth-law sense includes any channel for heat exchange. A perfectly adiabatic enclosure must block conduction, convection, and radiation, which is why vacuum flasks are silvered.

## Exercises

1. A and C equilibrate at 45 °C; B and C equilibrate at 45 °C. A and B are then placed in contact. Predict net flow and cite the law used.
2. A 0.020 kg probe with c = 500 J/(kg·K) at 25 °C enters 0.100 kg water (c = 4186) at 80 °C. Find equilibrium temperature and the measurement error.
3. Repeat Exercise 2 with 1.00 kg of water. How much does error shrink, roughly, and why?
4. A rod has ends held at 100 °C and 0 °C, midpoint steady at 50 °C. Is the rod in thermal equilibrium? Is the midpoint in local equilibrium? Explain.
5. Two blocks, 2 kg aluminium (c = 900) at 90 °C and 2 kg copper (c = 385) at 30 °C, equilibrate in insulation. Find final temperature. Which block's temperature changed more?
6. A sensor difference decays exponentially with time constant 4 s, starting 30 K from equilibrium. Estimate remaining difference after 4 s, 12 s, and 20 s. Use e⁻¹ ≈ 0.368.
7. Classify as equilibrium, steady state, or neither: (a) sealed insulated box left overnight; (b) oven holding 200 °C with element cycling; (c) ice melting in warm water, temperature of mixture changing; (d) ice-water mixture well stirred, excess ice present.
8. A thermometer reads 36.8 °C under the tongue after 10 s and 37.0 °C after 60 s. Which is closer to body temperature and what physical process explains the change?

## Solutions

1. No net flow; A and B have the same temperature by the zeroth law, transitivity through C.
2. C_probe = 10 J/K; C_water = 418.6 J/K. T_f = (10×25 + 418.6×80)/428.6 = (250 + 33,488)/428.6 ≈ 78.7 °C. Error about −1.3 °C.
3. C_water = 4186 J/K. T_f = (250 + 4186×80)/4196 ≈ 79.87 °C. Error about 0.13 °C, ten times smaller because sample heat capacity is ten times larger.
4. No: a gradient persists and energy flows along the rod; it is a steady state. Yes, a small region near the midpoint can be in local equilibrium with a well-defined local temperature.
5. C_Al = 1800 J/K; C_Cu = 770 J/K. T_f = (1800×90 + 770×30)/2570 = (162,000 + 23,100)/2570 ≈ 72.0 °C. Copper rose about 42 K; aluminium fell about 18 K. Smaller heat capacity, larger change.
6. After 4 s: 30×0.368 ≈ 11.0 K. After 12 s (3 time constants): 30×e⁻³ ≈ 30×0.0498 ≈ 1.5 K. After 20 s: 30×e⁻⁵ ≈ 0.20 K.
7. (a) Equilibrium, assuming internal gradients decayed. (b) Steady state maintained by energy input. (c) Neither; transient approach, though mixture may be near local equilibrium. (d) Equilibrium at 0 °C between phases, as long as both remain and stirring removes gradients.
8. The 60 s reading. The sensor and tissue equilibrate; early reading still reflects the sensor warming toward body temperature. Waiting matters.

## Essay prompts

1. Explain why the zeroth law, which sounds trivial, is required before thermometers and temperature tables can work. What would break without transitivity?
2. Distinguish equilibrium, steady state, and local equilibrium using a house wall, an oven, and a sealed insulated box. Where is energy flowing in each?
3. A measurement changes the thing measured. Explain with the thermometer example and give two design rules that reduce the error.

## Summary

Thermal equilibrium means no net energy flow between systems in thermal contact, not stopped microscopic motion. The zeroth law makes equilibrium transitive, which licenses thermometers and temperature as a state variable. Gradients mean local equilibrium at best; maintained differences are steady states, not equilibrium. Sensors perturb small samples in proportion to heat capacities.

What you can now do: decide whether a system is in equilibrium, a steady state, or neither, and estimate thermometer perturbation and settling time.

Forward link: Topic 3 separates heat, temperature, and internal energy, the three quantities everyday language merges (thermo-temperature-heat).
