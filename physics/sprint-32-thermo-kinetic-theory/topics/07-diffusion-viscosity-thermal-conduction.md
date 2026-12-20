# 7. Diffusion, Viscosity, and Thermal Conduction

Three everyday facts look unrelated. A smell spreads through still air. Honey resists stirring more than water, and air itself resists a spinning disk enough to measure. A metal rod conducts heat far better than a layer of still air, which is why double glazing works. Kinetic theory unifies them: diffusion, viscosity, and thermal conduction are all transport by molecular random walks. Molecules carry mass, momentum, and energy from where they last collided to where they collide next, about one mean free path away. Gradients in concentration, velocity, and temperature therefore drive fluxes. One mechanism, three coefficients, and several surprising predictions that experiment confirms.

## The common estimate

Elementary kinetic theory gives, up to factors of order unity that refined theory fixes:

$$D \approx (1/3) \lambda \langle v \rangle, \qquad \eta \approx (1/3) \rho \lambda \langle v \rangle, \qquad \kappa \approx (1/3) \rho \lambda \langle v \rangle c_V$$

Here D is the **diffusion coefficient** (m²/s), η (eta) is **dynamic viscosity** (Pa·s), κ (kappa) is **thermal conductivity** (W/(m·K)), ρ density, λ mean free path, ⟨v⟩ mean speed, and c_V specific heat per unit mass at constant volume. The pattern is transparent: flux coefficient equals (1/3) λ ⟨v⟩ times the density of whatever is carried: number for diffusion, momentum density factor ρ for viscosity, energy density factor ρ c_V for heat.

The flux laws themselves: Fick's law, particle flux J = −D d(N/V)/dx, flows down concentration gradient. Newton's law of viscosity, shear stress = η dv_flow/dx, momentum flows down velocity gradient. Fourier's law, heat flux q = −κ dT/dx, heat flows down temperature gradient. Minus signs say transport erases gradients. These are the constitutive laws of continuum physics, here derived in outline from molecules.

## Diffusion numbers

Air at 300 K, 1 atm: λ = 6.7×10⁻⁸ m, ⟨v⟩ = 468 m/s, so D ≈ (1/3)(6.7×10⁻⁸)(468) ≈ 1.0×10⁻⁵ m²/s. Measured self-diffusion of air is about 2×10⁻⁵ m²/s; elementary theory is within a factor two, typical for this level. Diffusion time over distance L scales as t ≈ L²/(2D): for L = 0.10 m, t ≈ 0.01/(4×10⁻⁵) = 250 s; for L = 1 m, about 7 hours, matching Topic 6. Note the L² law: ten times the distance, one hundred times the time. Diffusion is efficient at micrometres, hopeless at metres. Cells, with sizes of micrometres, live by diffusion; lungs fold enormous area into small distances with alveoli; a room needs convection. Biology's geometry is diffusion physics made visible.

Scaling: D ∝ λ⟨v⟩ ∝ (T/p) × √T = T^(3/2)/p for hard spheres; real gases give exponent near 1.75 because effective d shrinks with T. At fixed T, halving pressure doubles D: gases diffuse faster in thin air, relevant to drying, vacuum processing, and high-altitude combustion.

## Viscosity: the surprising prediction

Insert numbers: η ≈ (1/3)(1.18)(6.7×10⁻⁸)(468) ≈ 1.2×10⁻⁵ Pa·s. Measured air viscosity at 300 K is 1.85×10⁻⁵ Pa·s. Factor 1.5 agreement from a one-line estimate.

Now the surprise. η ≈ (1/3) ρ λ ⟨v⟩, and ρ λ is independent of density: ρ ∝ N/V while λ ∝ 1/(N/V), product constant. So gas viscosity is **independent of pressure** (until λ approaches apparatus size) and rises as √T, since ⟨v⟩ ∝ √T. Both predictions scandalised intuition in 1860 and both are correct. Maxwell himself tested pressure independence. Liquids behave oppositely: viscosity falls steeply as T rises, because liquid flow requires molecules to escape neighbours' attraction, easier when hot. Honey thins when warmed; air thickens, slightly, when heated. If a calculation or a design assumes gas viscosity falls with temperature like a liquid, it is wrong in sign.

Worked check: air viscosity at 600 K against 300 K, hard-sphere scaling η ∝ √T: ratio √2 ≈ 1.41, so η ≈ 2.6×10⁻⁵ Pa·s; measured value is about 3.0×10⁻⁵, the excess from soft-molecule effects. At 0.01 atm and 300 K, η is still about 1.85×10⁻⁵ Pa·s, though density is 100 times lower and λ 100 times longer. Kinematic viscosity ν = η/ρ, the quantity in Reynolds number, does change: ν rises 100-fold at 0.01 atm, which is why low-pressure aerodynamics is viscous-dominated despite thin air.

## Thermal conduction

κ ≈ η c_V in the elementary estimate, with corrections of order unity (refined theory: κ ≈ 2.5 η c_V for monatomic gas, about 1.9 η c_V for diatomic). Air: c_V ≈ 718 J/(kg·K), η = 1.85×10⁻⁵, product ≈ 0.0133 W/(m·K); measured κ ≈ 0.026 W/(m·K), factor about 2, as the refined factor suggests. Still air is a good insulator: κ = 0.026 against glass about 1, brick about 0.7, steel about 50, copper about 400 W/(m·K). Double glazing traps a still air layer; make the gap too wide and convection starts, carrying heat faster than conduction, so optimum gaps are around 12–20 mm. Aerogel and vacuum panels attack the gas conduction itself via Knudsen suppression, Topic 6.

Like viscosity, gas thermal conductivity is roughly pressure-independent in continuum regime and rises with T, about √T. That is why hot gas films insulate, why re-entry heating calculations need temperature-dependent κ, and why a vacuum flask works: remove the carriers entirely, since merely thinning them does not reduce κ until molecular flow begins.

> **Misconception:** "Thinner air must be less viscous and conduct less heat, because there is less of it." In continuum regime, no: fewer carriers each travel farther between collisions, carrying momentum and energy over longer λ, and the effects cancel. Pressure independence of η and κ is the signature prediction of kinetic theory. It fails only when λ becomes comparable to the gap or apparatus, Kn near 1, where wall collisions take over and transport finally falls with pressure. Vacuum insulation exploits exactly that failure.

## Relations between coefficients

Because one mechanism drives all three, coefficients are linked. Prandtl number Pr = η c_p/κ ≈ 0.71 for air, near unity for gases generally, meaning momentum and heat diffuse at comparable rates. Schmidt number Sc = ν/D is also near unity. In liquids Pr can be 10 to 1000; in liquid metals, far below 1. Gases are the well-mixed transport medium where mass, momentum, and energy random-walk together. Engineering correlations for heat and mass transfer, Nusselt and Sherwood numbers, rest on these near-unities.

Units check: λ⟨v⟩ is m × m/s = m²/s, correct for D. ρ λ ⟨v⟩ is (kg/m³)(m²/s) = kg/(m·s) = Pa·s, correct for η. η c_V is (kg/(m·s))(J/(kg·K)) = W/(m·K), correct for κ.

## Exercises

Constants: air at 300 K, 1 atm: λ = 67 nm, ⟨v⟩ = 468 m/s, ρ = 1.18 kg/m³, η = 1.85×10⁻⁵ Pa·s, κ = 0.026 W/(m·K), D ≈ 2×10⁻⁵ m²/s measured.

1. Estimate D and η for air from (1/3) λ ⟨v⟩ and (1/3) ρ λ ⟨v⟩. Compare with measured values and comment on factor-of-two accuracy.
2. Estimate diffusion time across 1.0 mm and across 10 m in still air, using t ≈ L²/(2D), D = 2×10⁻⁵ m²/s. What carries smells across a room in practice?
3. Air at 300 K is compressed to 5 atm. What happens to D, η, κ, and ν = η/ρ? Give factors.
4. Estimate η of air at 450 K using √T scaling from 1.85×10⁻⁵ Pa·s at 300 K. A student says heating air makes it flow easier like warm honey. Correct them.
5. A double-glazed window has air gap 16 mm, area 1.0 m², temperature difference 20 K across the gap. Estimate conductive heat flow through still air, κ = 0.026 W/(m·K). Compare with a single 4 mm glass pane, κ_glass = 1.0 W/(m·K), same ΔT across the glass alone.
6. Helium at 300 K: ⟨v⟩ = 1260 m/s, λ ≈ 190 nm (smaller d, same N/V), ρ ≈ 0.16 kg/m³. Estimate η and compare with air. Helium's measured η ≈ 2.0×10⁻⁵ Pa·s and κ ≈ 0.15 W/(m·K). Why is κ so high?
7. Compute Pr = η c_p/κ for air with c_p = 1005 J/(kg·K). Interpret Pr near 1.
8. In a vacuum panel, pressure is reduced until λ ≈ 1 mm, pore size about 0.1 mm. Explain why κ finally falls with further pumping, naming the regime and Kn.

## Solutions

1. D ≈ (1/3)(6.7×10⁻⁸)(468) ≈ 1.0×10⁻⁵ m²/s against measured 2×10⁻⁵. η ≈ (1/3)(1.18)(6.7×10⁻⁸)(468) ≈ 1.2×10⁻⁵ Pa·s against 1.85×10⁻⁵. Elementary theory gets order and scaling right, prefactors wrong by factors under 2. That is its purpose; refined theory fixes prefactors.
2. L = 1 mm: t = 10⁻⁶/(4×10⁻⁵) = 0.025 s. L = 10 m: t = 100/(4×10⁻⁵) = 2.5×10⁶ s ≈ 29 days. Diffusion serves millimetres, not rooms. Convection, bulk motion from draughts and thermal plumes, carries smells in practice.
3. D ∝ 1/p: falls to 1/5. η and κ: unchanged, pressure-independent in continuum regime. ρ rises 5-fold, so ν = η/ρ falls to 1/5. Reynolds number at fixed speed and size rises 5-fold.
4. η(450) = 1.85×10⁻⁵ × √(450/300) = 1.85×10⁻⁵ × 1.225 ≈ 2.27×10⁻⁵ Pa·s. Gas viscosity rises with T because faster molecules transport momentum more effectively; liquids fall because heat loosens intermolecular binding. Opposite mechanisms, opposite signs.
5. Air gap: q = κ A ΔT/L = 0.026 × 1.0 × 20/0.016 ≈ 32 W. Glass alone: 1.0 × 1.0 × 20/0.004 = 5000 W, a meaningless upper bound because surface films and the air layers dominate real windows; the comparison shows the still-air gap, not the glass, provides insulation. Real double glazing loses roughly 1–3 W/(m²·K) overall once radiation and frames are included.
6. η ≈ (1/3)(0.16)(1.9×10⁻⁷)(1260) ≈ 1.3×10⁻⁵ Pa·s, same order as air and measured 2.0×10⁻⁵. κ is high because helium molecules are fast and c_V per unit mass is large: light atoms carry energy quickly. Hence helium cools well and leaks heat from cryostats and insulated systems.
7. Pr = 1.85×10⁻⁵ × 1005/0.026 ≈ 0.71. Momentum and thermal diffusivity are comparable; velocity and temperature boundary layers have similar thickness in gas flows, simplifying heat-transfer correlations.
8. Kn = λ/L_pore ≈ 1/0.1 = 10, free-molecular regime. Molecules cross pores ballistically, hitting walls rather than each other; number of carriers now matters directly, so κ falls roughly in proportion to pressure. Continuum pressure-independence has broken down, which is the working principle of vacuum insulation.

## Essay prompts

1. Explain to a shopkeeper why double glazing insulates, why the gap should not be too wide, and why a vacuum flask works better still. Use molecular transport, not "trapped cold".
2. Gas viscosity independent of pressure and rising with temperature: derive both from η ≈ (1/3) ρ λ ⟨v⟩, state where each fails, and contrast with liquids mechanistically.
3. Diffusion time scales as L². Use this to explain cell size, alveoli, why stirring matters in cooking and chemistry, and why industrial mixing is a serious engineering problem.

## Summary

Diffusion, viscosity, and conduction are molecular random-walk transport: D ≈ (1/3) λ ⟨v⟩, η ≈ (1/3) ρ λ ⟨v⟩, κ ≈ η c_V up to factors of order unity. Air at 300 K: D ≈ 2×10⁻⁵ m²/s, η = 1.85×10⁻⁵ Pa·s, κ = 0.026 W/(m·K). η and κ are pressure-independent in continuum regime and rise as about √T; D ∝ T^(3/2)/p. Diffusion time scales as L².

What you can now do: estimate transport coefficients from λ and ⟨v⟩, scale them with p and T, compute diffusion times and conductive heat flows, and explain the pressure-independence prediction and its Knudsen breakdown.

Forward link: Topic 8 counts how molecular energy is shared among translation, rotation, and vibration: equipartition and heat capacities (thermo-kinetic-theory).
