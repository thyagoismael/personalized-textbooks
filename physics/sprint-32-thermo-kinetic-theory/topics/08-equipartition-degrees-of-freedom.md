# 8. Equipartition of Energy and Degrees of Freedom

Heat one mole of helium and one mole of nitrogen by the same amount at constant volume. Nitrogen's temperature rises less. Both gases have the same translational kinetic energy at a given temperature, Topic 3, but nitrogen molecules are dumbbells: they rotate, and rotation stores energy too. Hydrogen at low temperature behaves as if rotation did not exist; at high temperature it vibrates and stores still more. Counting the ways a molecule can store energy, its **degrees of freedom**, predicts heat capacities, the ratio γ = C_p/C_V that sets sound speed and engine efficiency, and the internal energy that the first law will spend the next sprint accounting. It also fails, instructively, exactly where quantum mechanics begins.

## The equipartition theorem

A **degree of freedom** here means an independent quadratic term in the energy: (1/2) m v_x², (1/2) I ω² for rotation, (1/2) k_s x² for vibration, where I is moment of inertia, ω angular velocity, k_s bond stiffness. The **equipartition theorem** of classical statistical mechanics states: in thermal equilibrium, each quadratic degree of freedom carries mean energy (1/2) k_B T per molecule, (1/2) R T per mole. Topic 3 found this for the three translational components. Equipartition generalises it to rotation and vibration, provided the motion is classical, meaning k_B T is large compared with the spacing of quantum energy levels for that motion. That proviso is the whole story of the failures.

If a molecule has f active quadratic degrees of freedom, internal energy per mole is

$$U = (f/2) R T, \qquad C_V = (f/2) R, \qquad C_p = C_V + R, \qquad \gamma = C_p/C_V = (f+2)/f$$

C_p exceeds C_V by R for an ideal gas because at constant pressure the gas expands and does work p ΔV = R ΔT per mole, which must also be supplied as heat; the first law sprint derives this properly. γ (gamma) is the adiabatic index, governing sound speed c = √(γ R T/M) and adiabatic expansion p V^γ = constant.

## Counting f by molecule type

**Monatomic** (He, Ar): translation only, f = 3. C_V = (3/2) R ≈ 12.5 J/(mol·K), C_p = (5/2) R, γ = 5/3 ≈ 1.67. Matches experiment well at ordinary temperatures.

**Diatomic** (N₂, O₂, H₂) at room temperature: translation 3, plus rotation about two axes perpendicular to the bond, 2 more. Rotation about the bond axis itself has tiny moment of inertia, nuclei sit on the axis, so its quantum levels are widely spaced and it stays frozen. Total f = 5. C_V = (5/2) R ≈ 20.8 J/(mol·K), C_p = (7/2) R ≈ 29.1, γ = 7/5 = 1.40. Air's γ = 1.40 and sound speed follow immediately. Measured C_V for N₂ at 300 K is about 20.8 J/(mol·K). The model nails it.

**Nonlinear polyatomic** (H₂O vapour, CH₄): translation 3, rotation 3, f = 6 before vibration. C_V = 3 R ≈ 24.9, γ = 4/3 ≈ 1.33. **Linear polyatomic** (CO₂): translation 3, rotation 2, f = 5, but CO₂ vibration modes begin to activate at room temperature, pushing measured C_V to about 28.5 J/(mol·K), above (5/2) R = 20.8, and γ down to about 1.29. Vibration is entering.

**Vibration**: each vibrational mode has kinetic and potential quadratic terms, 2 degrees of freedom, contributing R to C_V when fully active. Diatomic molecule fully classical would have f = 3 + 2 + 2 = 7, C_V = (7/2) R, γ = 9/7 ≈ 1.29. Real diatomic gases approach this only at high temperature, thousands of kelvin, before dissociation intervenes.

## When equipartition fails: frozen modes

Quantum mechanics quantises rotation and vibration. A mode with level spacing ΔE is active only when k_B T is comparable to or larger than ΔE; when k_B T is far below ΔE, the mode is **frozen out**, stuck in its ground state, contributing nothing to C_V. Characteristic temperatures: rotation, θ_rot = ΔE_rot/k_B, is about 85 K for H₂ (light, wide spacing), about 3 K for N₂, 2 K for O₂. So nitrogen rotation is fully active at room temperature, while hydrogen rotation freezes below roughly 100 K, and C_V of H₂ falls from (5/2) R toward (3/2) R as it cools, exactly as measured. Vibration characteristic temperatures are high: θ_vib about 6100 K for H₂, 3400 K for N₂, 2200 K for O₂, lower for heavier, softer molecules like CO₂ bending modes near 960 K. Hence vibration is frozen at 300 K for air, partially active for CO₂, and activates in flames and engines, raising C_V and lowering γ at high temperature. Engine and turbine calculations that use constant γ = 1.4 at 2000 K are approximations, and the error is this physics.

Equipartition is the high-temperature limit of a quantum truth: use it where k_B T exceeds level spacings, expect freezing where it does not.

Worked check, constants stated: R = 8.314 J/(mol·K). One mole of air, diatomic f = 5, heated at constant volume from 300 K to 400 K: ΔU = C_V ΔT = 20.8 × 100 = 2080 J. At constant pressure: Q = C_p ΔT = 29.1 × 100 = 2910 J, of which 830 J is expansion work R ΔT and 2080 J raises internal energy. Same ΔU, different heat: heat is path-dependent, internal energy is not. The next sprint builds the first law on exactly this distinction.

Worked check, sound: c = √(γ R T/M), air γ = 1.40, M = 0.029 kg/mol, T = 300 K: c = √(1.40 × 8.314 × 300/0.029) ≈ 347 m/s. If air were monatomic, γ = 1.67, c would be about 379 m/s. Measuring sound speed measures γ, hence counts degrees of freedom. Kundt's tube and modern ultrasonic sensors are heat-capacity instruments in disguise.

> **Misconception:** "Degrees of freedom are just the number of ways a molecule can move, so a diatomic molecule has 6: 3 translation, 3 rotation." Counting must weight by quadratic energy terms and by quantum activation. Rotation about the bond axis is frozen by its tiny moment of inertia; vibration counts double, kinetic plus potential, when active and zero when frozen. f is an effective, temperature-dependent count of active quadratic terms, not a fixed geometric integer. Measured C_V defines f through f = 2 C_V/R, and f changing with T is data about molecular structure.

## Solids, briefly

A solid atom vibrates in three directions, each with kinetic and potential terms: f = 6 per atom, C_V = 3 R per mole of atoms ≈ 24.9 J/(mol·K), the Dulong–Petit law. Copper, aluminium, iron near room temperature obey it roughly. Diamond, stiff bonds, high θ_vib, falls well below at 300 K. Same theorem, same freezing, different system.

Units check: C_V = (f/2) R has units J/(mol·K). γ is a ratio, dimensionless. U = (f/2) R T is J/mol. All consistent.

## Exercises

Constants: R = 8.314 J/(mol·K).

1. Compute C_V, C_p, γ for monatomic, diatomic (f = 5), and nonlinear triatomic (f = 6) ideal gases.
2. One mole of argon at 300 K is heated at constant pressure to 500 K. Find ΔU, work done by gas, heat supplied. (f = 3.)
3. Measured C_V of a gas at 300 K is 24.9 J/(mol·K). Find effective f and suggest molecular type. If at 1000 K C_V rises to 33 J/(mol·K), what is happening?
4. Hydrogen C_V falls toward (3/2) R below about 100 K. Explain using θ_rot ≈ 85 K, and state γ in the frozen-rotation limit.
5. Estimate sound speed in argon at 300 K (γ = 1.67, M = 40 g/mol) and in CO₂ at 300 K (γ = 1.29, M = 44 g/mol).
6. A diatomic gas at very high T activates vibration fully, f = 7. Find C_V and γ. Why is this limit hard to reach for N₂ (θ_vib ≈ 3400 K, dissociation energy about 9.8 eV)?
7. Dulong–Petit: estimate C_V per mole of atoms for copper and per kilogram (M_Cu = 63.5 g/mol). Measured specific heat of copper is about 385 J/(kg·K). Compare.
8. Air in a cylinder is compressed adiabatically; γ = 1.40. Qualitatively, how does temperature rise compare with compressing helium, γ = 1.67, through the same volume ratio? Which gas heats more, and why in terms of degrees of freedom?

## Solutions

1. Monatomic f = 3: C_V = 12.5, C_p = 20.8 J/(mol·K), γ = 1.67. Diatomic f = 5: C_V = 20.8, C_p = 29.1, γ = 1.40. Nonlinear triatomic f = 6: C_V = 24.9, C_p = 33.3, γ = 1.33.
2. ΔU = C_V ΔT = 12.5 × 200 = 2500 J. Work at constant p: W = R ΔT = 8.314 × 200 ≈ 1660 J. Heat Q = ΔU + W ≈ 4160 J, also C_p ΔT = 20.8 × 200 = 4160 J. Consistent.
3. f = 2 C_V/R = 2 × 24.9/8.314 ≈ 6.0: nonlinear polyatomic, or diatomic with partial vibration. At 1000 K, f ≈ 2 × 33/8.314 ≈ 7.9: vibrational modes activating as k_B T approaches their level spacings.
4. Rotational level spacing corresponds to θ_rot ≈ 85 K. Below about 100 K, k_B T is too small to populate excited rotational states; rotation freezes, f falls 5 to 3, C_V to (3/2) R, γ rises to 5/3 ≈ 1.67. Hydrogen behaves monatomic at low T.
5. Argon: c = √(1.67 × 8.314 × 300/0.040) ≈ 323 m/s. CO₂: c = √(1.29 × 8.314 × 300/0.044) ≈ 270 m/s. Heavy mass and low γ both slow sound in CO₂; voices and instruments shift accordingly in dense CO₂, opposite of helium.
6. f = 7: C_V = (7/2) R ≈ 29.1 J/(mol·K), γ = 9/7 ≈ 1.29. Full vibrational activation needs T well above θ_vib ≈ 3400 K, but at such temperatures the Boltzmann tail dissociates N₂ (bond 9.8 eV, k_B T at 3400 K is 0.29 eV, tail still breaks bonds over time, and equilibrium shifts). The clean f = 7 plateau is squeezed between freezing and dissociation.
7. C_V ≈ 3 R = 24.9 J/(mol·K) per mole of atoms. Per kilogram: 24.9/0.0635 ≈ 392 J/(kg·K), against measured 385. Dulong–Petit works for copper at room temperature.
8. Adiabatic relation T V^(γ−1) = constant: larger γ gives larger temperature rise for same compression ratio. Helium, γ = 1.67, heats more. Fewer degrees of freedom means work input concentrates into translation, temperature, instead of spreading into rotation.

## Essay prompts

1. Explain to a shopkeeper why heating air and heating helium by the same energy gives different temperature rises, using molecular rotation. Keep it concrete.
2. Equipartition failed for hydrogen at low T and for vibration at room T, and that failure helped birth quantum mechanics. Explain the freezing criterion k_B T against level spacing, with numbers for rotation and vibration.
3. γ controls sound speed, adiabatic compression heating, and engine efficiency. Trace how counting molecular degrees of freedom ends up in engine design, and what error constant-γ calculations make at high temperature.

## Summary

Each active quadratic degree of freedom carries (1/2) k_B T per molecule. With f active, U = (f/2) R T per mole, C_V = (f/2) R, C_p = C_V + R, γ = (f+2)/f. Monatomic f = 3, γ = 1.67; diatomic at room T f = 5, γ = 1.40; vibration adds 2 per mode when k_B T exceeds level spacing and freezes out below, a quantum correction to classical equipartition.

What you can now do: count f for common molecules, compute C_V, C_p, γ, internal energy changes, and sound speeds, and explain frozen modes with characteristic temperatures.

Forward link: the next sprint, thermo-first-law, uses U(T) and γ in energy accounting for expansion, compression, and engines (thermo-kinetic-theory to thermo-first-law).
