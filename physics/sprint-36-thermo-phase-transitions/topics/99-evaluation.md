# Evaluation — PHYS-036 Phase Transitions and Thermodynamic Potentials

Answer all questions. Show your working: setup, formula, substitution, result with units, and one check (units, magnitude, sign, or limiting case). A correct number with no working earns partial credit at most. Use kelvin wherever a formula requires absolute temperature. Sign convention: Q into the system positive, W done by the system positive. Constants: R = 8.314 J/(mol·K), c_water = 4186 J/(kg·K), latent heat of fusion of ice 334,000 J/kg (6.01 kJ/mol), latent heat of vaporisation of water at 100 °C 2.26 × 10⁶ J/kg (40.7 kJ/mol), molar volume of liquid water 18 cm³/mol, of ice 19.65 cm³/mol, surface tension of water γ = 0.072 N/m, 1 atm = 101,325 Pa. This evaluation is the only part fed back into the system; it is a measurement, not a verdict. Partial mastery is normal data.

## Calculation questions

1. Water's triple point is 273.16 K and 611.7 Pa; its critical point is 647 K and 22.1 MPa. A sample of water is held at 500 Pa and warmed from 250 K to 350 K. State which phases appear and in what order, and whether liquid ever exists. Then a sample at 300 K is compressed from 1 atm to 300 atm: does it boil, condense, or neither, and why is the critical temperature relevant or not?
2. Using F = C − P + 2, find the degrees of freedom for: (a) pure CO₂ liquid and vapour together; (b) ice, liquid water, and vapour together; (c) a two-component system with one liquid phase and vapour; (d) a two-component system with two liquid phases and vapour. For (a), state what fixing temperature determines.
3. How much heat must be removed to freeze 1.5 kg of water at 10 °C into ice at 0 °C? What is the entropy change of the water/ice in the freezing step alone, and in the cooling step alone (approximate cooling entropy with mc ln(T₂/T₁))?
4. A 1.5 kW heater boils water at 100 °C in an open pot. At what rate (g/min) does water boil away, assuming all power goes into latent heat? How long to boil away 0.50 kg? Why does the remaining water stay at 100 °C throughout?
5. Using Clausius–Clapeyron with L = 40.7 kJ/mol and 1 atm at 373.15 K, estimate water's vapour pressure at 60 °C and the boiling temperature at 0.50 atm. State the approximations and expected direction of error at 60 °C.
6. Compute dp/dT for melting ice from L/(T Δv) using molar quantities, in atm/K, and the pressure needed to melt ice at −3 °C. Explain the sign from densities.
7. One mole of ideal gas expands isothermally at 320 K from 8 L to 32 L. Find ΔF, maximum work, ΔS, and entropy generated if the expansion is instead a free expansion. Show the destroyed work potential equals T times entropy generated.
8. A reaction at constant T, p has ΔH = −90 kJ/mol and ΔS = −250 J/(mol·K). Find ΔG at 300 K and 500 K, the crossover temperature, and the maximum non-expansion work per mole at 300 K. At what temperatures is it spontaneous?
9. A fuel-cell reaction has ΔG = −320 kJ/mol and ΔH = −350 kJ/mol at 298 K. Find maximum electrical work per mole, reversible heat rejected per mole, and ceiling efficiency. Why does Carnot efficiency between 298 K and some hot reservoir not cap this device?
10. At 300 K, by how much does the chemical potential of an ideal gas change between 0.5 atm and 4 atm? A vessel of this gas at 4 atm connects to one at 0.5 atm at constant T: which way does gas flow, and when does it stop? Then compute ΔG_mix and ΔS_mix for mixing 1 mol each of two ideal gases at 300 K, constant T and p.
11. Using Maxwell relations: (a) derive (∂S/∂V)_T = (∂p/∂T)_V from dF, showing steps; (b) evaluate both sides for 1 mol ideal gas at 300 K, V = 0.025 m³; (c) compute (∂U/∂V)_T for ideal gas from T(∂p/∂T)_V − p and interpret.
12. A water droplet of radius 50 nm sits in vapour at 25 °C. Compute Laplace pressure in atm and p_r/p_flat from the Kelvin equation. Is the droplet stable in vapour exactly saturated over a flat surface? What happens to it, and what supersaturation would stabilise it?

## Essay questions

1. Explain the phase diagram of water as a map of Gibbs-energy winners: how G-versus-T slopes produce the solid–liquid–gas sequence, how μ equality defines boundary curves, why the liquid–vapour curve ends at the critical point, and what the triple point means in μ language.
2. Derive the Clapeyron equation dp/dT = L/(T Δv) from equality of molar Gibbs energies along a boundary, then obtain Clausius–Clapeyron with its approximations. Explain the sign and steepness of the fusion curve for ice versus a typical solid, and why vapour pressure rises roughly exponentially with temperature.
3. Distinguish F and G: definitions, natural variables, differentials, work meanings, and equilibrium criteria. A student applies ΔG < 0 to a reaction in a rigid adiabatic bomb and ΔF < 0 to one in an open beaker. Correct both, stating the right criterion and why constraints decide.
4. Distinguish stable, metastable, and unstable states using potential minima, second-derivative stability conditions, and nucleation barriers. Use supercooled water and diamond as examples, and explain why persistence does not prove equilibrium and what a seed crystal changes.

## Self-report

Answer briefly and honestly; this guides the next sprint and is not graded for correctness.

- Which topic (1–8) was hardest, and what exactly was hard: the concept, the algebra, the signs, or knowing which potential/criterion applies?
- Which calculation question took longest, and where did you get stuck, if anywhere?
- Rate your confidence from 1 (guessing) to 5 (could teach it) for: phase diagrams and phase rule; latent heat and entropy jumps; Clausius–Clapeyron; F versus G criteria; chemical potential; Maxwell relations.
- Did any misconception box describe an error you actually held at the start? Which one?
- How long did the sprint take you, roughly, and were the topic sizes right for one sitting each?
