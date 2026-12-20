# Topic 6 — Adiabatic Processes

Squeeze a bicycle pump fast and the barrel warms. Release air from a tyre valve and the escaping jet feels cold; sometimes frost forms on the valve. No heat had time to flow in either case. The temperature changed because work alone changed the internal energy. That is an **adiabatic** process: Q = 0, no heat transfer, either because the walls are insulated or because the process is too fast for heat to move.

Convention: Q into the system positive, W done by the system positive, ΔU = Q − W. With Q = 0, ΔU = −W. Expansion work is paid out of internal energy, so the gas cools. Compression work is deposited as internal energy, so the gas heats. This one line explains the pump, the tyre valve, diesel ignition, and why rising air cools to form clouds.

## Adiabatic relations for an ideal gas

For a quasistatic adiabatic change of an ideal gas with constant heat capacities, combining ΔU = nCvΔT, dW = p dV, ΔU = −W, and pV = nRT gives, after integration,

$$pV^\gamma = \text{constant}, \qquad TV^{\gamma-1} = \text{constant}, \qquad T p^{(1-\gamma)/\gamma} = \text{constant}$$

where **γ = Cp/Cv**, the ratio of heat capacities: γ = 5/3 ≈ 1.67 monatomic, γ = 7/5 = 1.40 diatomic (air). The derivation in one breath: nCv dT = −p dV; substitute p = nRT/V; divide by T; use Cp − Cv = R to get γ; integrate logarithms. You should be able to reproduce it; it is three lines and it is where γ earns its keep.

On the p–V diagram the adiabat p ∝ V^(−γ) falls more steeply than the isotherm p ∝ V^(−1), since γ > 1. Physically: in adiabatic expansion the gas cools as it expands, so pressure drops both from larger volume and from lower temperature. The area under the adiabat — the work — is therefore less than under the isotherm from the same starting point to the same final volume. Work can be computed two ways, which must agree:

$$W = -ΔU = nC_v(T_1 - T_2) = \frac{p_1V_1 - p_2V_2}{\gamma - 1}$$

Use whichever the data supports; agreement between them is a check.

> **Misconception:** "Adiabatic means temperature stays constant because no heat enters." No: that is isothermal. Adiabatic means Q = 0; temperature is free to change, and usually does, driven by work. The two words describe different constraints — one on T, one on Q — and a process cannot generally satisfy both unless nothing happens. Free expansion of an ideal gas is the sneaky exception: Q = 0 and W = 0, so ΔU = 0 and T is unchanged, but it is not quasistatic and pV^γ = constant does not describe its intermediate states, because there are no equilibrium intermediate states.

## Worked checks

**Check 1.** One mole of air at 300 K expands adiabatically to twice its volume. T₂ = T₁(V₁/V₂)^(γ−1) = 300 × (1/2)^0.40 = 300 × 0.758 ≈ 227 K. A 73 K drop from doubling. W = nCv(T₁ − T₂) = 20.79 × 73 ≈ 1518 J. Compare isothermal doubling at 300 K: 1729 J (Topic 5). Adiabatic work is less, as the steeper curve promised. Pressure ratio: p₂/p₁ = (1/2)^1.40 ≈ 0.379, more than halved, because temperature also fell.

**Check 2.** Diesel compression: air at 300 K compressed adiabatically to 1/18 of its volume (compression ratio 18). T₂ = 300 × 18^0.40 = 300 × 3.18 ≈ 953 K. That is hot enough to ignite injected diesel fuel with no spark plug — the entire operating principle of the diesel engine, from one exponent. Pressure ratio 18^1.40 ≈ 57, so from 1 atm to roughly 57 atm before combustion even starts. These are estimates — real compression loses some heat and γ varies with temperature — but they land in the right territory, which is what an estimate is for.

**Check 3.** Sound waves in air are adiabatic compressions and rarefactions, too fast for heat to flow between neighbouring layers. The speed of sound comes out c = √(γp/ρ) = √(γRT/M). For air at 300 K: √(1.40 × 8.314 × 300/0.029) ≈ √(120,400) ≈ 347 m/s, matching measurement. Newton originally used the isothermal version, without γ, and got 290 m/s — wrong by exactly √γ. A famous historical error, and a warning that choosing the wrong process model costs real accuracy.

When is a real process adiabatic enough? Compare process time with heat-flow time. A piston stroke at 3000 rpm takes 10 ms; heat conduction across centimetres of gas is far slower, so engine compression and expansion are nearly adiabatic. A slow laboratory compression over minutes in a metal cylinder is nearly isothermal. Insulation helps, speed helps more. State your assumption and why; "adiabatic because fast" is an engineering judgement, and naming it is part of the answer.

## Exercises — calculation

1. One mole of air at 300 K expands adiabatically to 3 times its volume. Find T₂, W, and p₂/p₁.
2. Air at 290 K is compressed adiabatically to 1/10 of its volume (petrol engine, ratio 10). Find T₂ and pressure ratio. Why does a petrol engine need a spark while a diesel (ratio 18, Check 2) does not?
3. One mole of helium (γ = 1.67) at 300 K expands adiabatically doubling its volume. Find T₂ and W. Compare the temperature drop with air in Check 1 and explain via γ.
4. A gas expands adiabatically from p₁ = 4.0×10⁵ Pa, V₁ = 0.010 m³ to V₂ = 0.040 m³, γ = 1.40. Find p₂, then W by the (p₁V₁ − p₂V₂)/(γ − 1) formula.
5. One mole of air at 300 K is compressed adiabatically until T = 600 K. Find the volume ratio V₁/V₂ and work done on the gas.
6. Air in a pump starts at 300 K, 1.0 atm. Fast compression to 1/4 volume. Find T₂ and p₂, assuming adiabatic. Then the same compression done slowly isothermally: p₂ and T₂? Which needs more work input? Estimate both works per mole.
7. A parcel of air at 300 K rises and expands adiabatically as pressure falls from 1.00 atm to 0.70 atm. Find its new temperature. (This cooling, about 9–10 K per kilometre of altitude, is the dry adiabatic lapse rate; clouds form when it reaches saturation.)
8. Verify Check 1's work by the pressure formula: p₁ from nRT/V with V₁ = 0.0249 m³, p₂ = 0.379 p₁, V₂ = 0.0498 m³, γ = 1.40.

## Exercises — essay

1. Explain diesel ignition and the cold tyre-valve jet as the same physics with opposite signs. Where does the energy go in each?
2. Newton computed the speed of sound with an isothermal model and was wrong by √γ. Explain why sound is adiabatic, not isothermal, and what physical timescale decides.
3. Free expansion and reversible adiabatic expansion both have Q = 0, yet one keeps T constant (ideal gas) and the other cools. Reconcile this with ΔU = −W, and state why pV^γ = constant applies to only one of them.

## Solutions to calculation exercises

1. T₂ = 300 × (1/3)^0.40 = 300 × 0.644 ≈ 193 K. W = 20.79 × (300 − 193) ≈ 2224 J. p₂/p₁ = (1/3)^1.40 ≈ 0.215.
2. T₂ = 290 × 10^0.40 = 290 × 2.512 ≈ 728 K. Pressure ratio 10^1.40 ≈ 25.1. 728 K is below reliable auto-ignition for petrol-air mixture timing and the fuel is already mixed, so a spark controls when burning starts; diesel injects fuel into air at about 950 K, hot enough to ignite on contact.
3. T₂ = 300 × (1/2)^0.67 = 300 × 0.629 ≈ 189 K, a 111 K drop versus 73 K for air. Larger γ means temperature responds more strongly to volume change: monatomic gas has no rotational energy store to cushion the change. W = nCv(T₁ − T₂) = 12.47 × 111 ≈ 1384 J.
4. p₂ = 4.0×10⁵ × (1/4)^1.40 = 4.0×10⁵ × 0.144 ≈ 5.74×10⁴ Pa. W = (4000 − 5.74×10⁴ × 0.040)/0.40 = (4000 − 2296)/0.40 ≈ 4260 J.
5. T₂/T₁ = 2 = (V₁/V₂)^0.40, so V₁/V₂ = 2^(1/0.40) = 2^2.5 ≈ 5.66. Work done on gas = ΔU = 20.79 × 300 ≈ 6237 J per mole; W = −6237 J.
6. Adiabatic: T₂ = 300 × 4^0.40 = 300 × 1.741 ≈ 522 K. p₂ = 4^1.40 ≈ 6.96 atm. Isothermal slow: T₂ = 300 K, p₂ = 4.0 atm. Work input per mole adiabatic: ΔU = 20.79 × 222 ≈ 4615 J. Isothermal: RT ln 4 = 2494 × 1.386 ≈ 3457 J. Adiabatic costs about a third more work — why compressors are cooled and staged.
7. T₂ = T₁(p₂/p₁)^((γ−1)/γ) = 300 × 0.70^0.286 = 300 × 0.903 ≈ 271 K.
8. p₁ = 8.314 × 300/0.0249 ≈ 1.002×10⁵ Pa. p₁V₁ ≈ 2494 J. p₂V₂ = 0.379 × 1.002×10⁵ × 0.0498 ≈ 1892 J. W = (2494 − 1892)/0.40 ≈ 1505 J, matching 1518 J within rounding of the pressure ratio. Agreement confirms consistency.

## Summary

Adiabatic: Q = 0, ΔU = −W. Expansion cools, compression heats. Quasistatic ideal gas: pV^γ = constant, TV^(γ−1) = constant, γ = 1.67 monatomic, 1.40 diatomic. Work W = nCv(T₁ − T₂) = (p₁V₁ − p₂V₂)/(γ − 1). Fast or insulated means adiabatic; slow with thermal contact means isothermal. Diesel ignition, pump heating, cloud formation, and sound speed are this topic in work clothes.

**What you can now do:** compute final T, p, and W for adiabatic expansion and compression; choose between isothermal and adiabatic models from timescales; explain diesel ignition numerically.

**Forward:** Topic 7 defines Cv, Cp, and γ from molecular structure. Thermo-second-law pairs adiabats with isotherms in the Carnot cycle.
