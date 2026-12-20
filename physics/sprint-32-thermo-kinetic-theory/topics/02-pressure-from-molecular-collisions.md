# 2. Pressure from Molecular Collisions

Put your palm over the mouth of a bicycle pump and push the handle. The resistance you feel is pressure: force per unit area, steady and smooth. Underneath, nothing is smooth. Trillions of molecules per second strike your palm, each delivering a tiny kick of momentum. Pressure is the averaged rate of those kicks. This topic derives it. The derivation is the heart of kinetic theory, and it is worth doing slowly, because the same momentum bookkeeping later gives viscosity, diffusion, and the speed of sound.

## One molecule hitting one wall

Take a cubical box of side L, volume V = L³, containing N molecules of mass m. Focus on the wall perpendicular to the x-axis, area A = L². One molecule moves with velocity components (v_x, v_y, v_z). When it hits that wall elastically, v_x reverses sign, v_y and v_z are unchanged. Its x-momentum changes from +m v_x to −m v_x, a change of −2 m v_x. By momentum conservation the wall receives +2 m v_x. Each hit is an impulse delivered to the wall.

How often does this molecule hit that wall? It must cross the box and come back, distance 2L at x-speed |v_x|, so the time between hits on the same wall is 2L/|v_x|, and the hit rate is |v_x|/(2L). Average force from this molecule is impulse per hit times hits per second:

$$F_1 = (2 m |v_x|) \times (|v_x|/(2L)) = m v_x^2 / L$$

Notice the square: faster molecules hit harder and more often. That double dependence is why pressure involves ⟨v_x²⟩, not ⟨v_x⟩, which is zero in equilibrium anyway (as many molecules move left as right).

Collisions between molecules do not change this accounting. They shuffle which molecule carries which velocity, but in equilibrium the distribution of v_x values is steady, so the total momentum delivered to the wall per second is unchanged. We may compute as if molecules passed through each other; the average is the same.

## Summing over all molecules

Total force on the wall: F = (m/L) Σ v_x² over all N molecules = (N m /L) ⟨v_x²⟩. Pressure is force over area A = L²:

$$p = F/A = N m \langle v_x^2 \rangle / V$$

Now use isotropy: no direction is preferred, so ⟨v_x²⟩ = ⟨v_y²⟩ = ⟨v_z²⟩. And v² = v_x² + v_y² + v_z², so ⟨v²⟩ = 3⟨v_x²⟩. Therefore

$$p = (1/3) (N/V) m \langle v^2 \rangle = (1/3) \rho v_{rms}^2$$

where ρ = N m/V is the mass density and v_rms = √⟨v²⟩. This is the central result of kinetic theory. Pressure is one third of density times mean square speed. The 1/3 is geometry: only one of three directions pushes on a given wall.

Equivalently, since mean translational kinetic energy per molecule is ⟨(1/2) m v²⟩, pressure times volume is two thirds of the total translational kinetic energy:

$$pV = (2/3) N \langle (1/2) m v^2 \rangle$$

Keep this form; Topic 3 reads temperature off it.

## Worked checks

Constants stated: air at 300 K, 1 atm, density ρ ≈ 1.18 kg/m³, mean molar mass 29 g/mol. Topic 5 will derive v_rms = √(3 R T/M) = √(3 × 8.314 × 300/0.029) ≈ 508 m/s. Then p = (1/3)(1.18)(508)² ≈ (1/3)(1.18)(258,000) ≈ 1.01×10⁵ Pa. That is one atmosphere, recovered from molecular speeds. The circle closes: fast molecules, low density, ordinary pressure.

Second check, force on a wall. A 10 cm × 10 cm patch, area 0.010 m², at 1 atm feels F = pA ≈ 1013 N, the weight of about 103 kg. You do not feel this on your skin because air pressure acts on both sides of everything, including inside your lungs and tissues; only differences in pressure produce net force. A suction cup works by removing the inside contribution: a 5 cm diameter cup, area about 2.0×10⁻³ m², can in principle hold F ≈ 200 N, a 20 kg load. Real cups leak and flex, but the order of magnitude is right, and it is pure molecular bombardment doing the holding.

Third check, collision rate with a wall. The number of molecules striking unit area per second, the **molecular flux**, is (1/4)(N/V)⟨v⟩, a result quoted here and used in Topic 7. With N/V = 2.45×10²⁵ m⁻³ and mean speed ⟨v⟩ ≈ 468 m/s for air at 300 K (Topic 5), flux ≈ 2.8×10²⁷ hits per square metre per second. On a square centimetre, 2.8×10²³ hits per second. Each carries momentum of order m v ≈ 4.8×10⁻²⁶ × 468 ≈ 2.3×10⁻²³ kg·m/s. Product, with the geometry factors, is again about 10⁵ N/m². Steadiness from enormous numbers: relative fluctuation in one second on that square centimetre is of order 1/√(2.8×10²³), about 2×10⁻¹². The gauge needle has no chance to tremble.

## What pressure depends on, and what it does not

From p = (1/3)(N/V) m ⟨v²⟩: double the number density at fixed speeds, pressure doubles. Double every speed, pressure quadruples. Change the gas species at fixed N/V and temperature: heavier molecules move slower in just the proportion that keeps m⟨v²⟩ fixed (Topic 3), so pressure is unchanged. That is why Avogadro's law holds: equal volumes at equal p and T contain equal numbers of molecules, whatever the gas. Dalton's law of partial pressures also falls out: in a mixture each species delivers its own momentum flux, and total pressure is the sum of partial pressures p_i = (N_i/V) k_B T. Air is about 78% N₂ and 21% O₂ by number, so oxygen's partial pressure at sea level is about 0.21 atm ≈ 21 kPa, the number that matters for breathing and for combustion.

> **Misconception:** "Pressure is molecules pushing each other apart, like a compressed spring filling the box." In the ideal model molecules exert no force on each other between collisions, and pressure exists anyway. Pressure is momentum flux to the walls. A useful test: a gas in a box in free fall, in orbit, still has full pressure, though nothing is being squeezed by gravity. Remove the walls and there is no pressure to speak of, only molecules flying outward. Pressure is a wall phenomenon, averaged.

## Limits of the derivation

We assumed elastic wall collisions and a stationary wall. A moving wall, a piston retreating as gas expands, takes energy from molecules: each bounce off a receding wall returns the molecule slower. That is exactly how a gas does work and cools in expansion, the mechanism behind the first law in the next sprint. We also assumed equilibrium: isotropic velocities, uniform density. In a shock wave or a rapidly expanding jet those fail locally, and kinetic theory must be extended, but the equilibrium result remains the reference.

Units check: ρ v² is (kg/m³)(m²/s²) = kg/(m·s²) = N/m² = Pa. Correct.

## Exercises

Constants: k_B = 1.381×10⁻²³ J/K, R = 8.314 J/(mol·K), 1 atm = 1.013×10⁵ Pa.

1. Air density 1.18 kg/m³, v_rms = 508 m/s. Compute p from p = (1/3) ρ v_rms². Compare with 1 atm.
2. A gas has N/V = 1.0×10²⁵ m⁻³, m = 5.0×10⁻²⁶ kg, ⟨v²⟩ = 2.5×10⁵ m²/s². Find p.
3. Helium at 300 K has v_rms ≈ 1370 m/s and, at 1 atm, density about 0.16 kg/m³. Verify p ≈ 1 atm. Why is helium's density so low yet its pressure the same as air's?
4. A window 0.50 m × 0.80 m has indoor pressure 1.00 atm and outdoor pressure lower by 200 Pa in a storm gust. Find the net force. What mass's weight is that?
5. In a mixture at total pressure 1.00 atm, mole fractions are N₂ 0.78, O₂ 0.21, Ar 0.01. Find each partial pressure in kPa.
6. Show from pV = (2/3) N ⟨(1/2) m v²⟩ that if total translational kinetic energy is fixed, halving V doubles p. Name the gas law this resembles at fixed temperature.
7. A molecule with v_x = 300 m/s in a box of side L = 0.10 m: how many times per second does it hit one specified wall? If m = 4.65×10⁻²⁶ kg, what average force does it exert on that wall?
8. Estimate the molecular flux onto a wall for air at 300 K, 1 atm, using flux = (1/4)(N/V)⟨v⟩ with N/V = 2.45×10²⁵ m⁻³, ⟨v⟩ = 468 m/s. How many hits per second on 1.0 cm²?

## Solutions

1. p = (1/3)(1.18)(508²) = (1/3)(1.18)(258,064) ≈ 1.01×10⁵ Pa ≈ 1.00 atm. Agreement is the point.
2. p = (1/3)(1.0×10²⁵)(5.0×10⁻²⁶)(2.5×10⁵) = (1/3)(1.25×10⁵) ≈ 4.2×10⁴ Pa, about 0.41 atm.
3. p = (1/3)(0.16)(1370²) = (1/3)(0.16)(1.88×10⁶) ≈ 1.00×10⁵ Pa. Helium atoms are light, so at the same temperature they move much faster; m⟨v²⟩ per molecule is the same as air's, and N/V is the same at the same p and T, so pressure matches while mass density does not.
4. Area 0.40 m², F = 200 × 0.40 = 80 N, weight of about 8.2 kg. Small pressure differences over large areas are serious forces; this is why storm winds remove roofs.
5. p_N2 = 0.78 × 101.3 ≈ 79 kPa; p_O2 ≈ 21 kPa; p_Ar ≈ 1.0 kPa. Sum 101 kPa.
6. p = (2/3)(total KE)/V. Fixed KE, V halved, p doubled. At fixed temperature total KE is fixed (Topic 3), so this is Boyle's law, pV = constant.
7. Hit rate = |v_x|/(2L) = 300/0.20 = 1500 s⁻¹. Force = m v_x²/L = 4.65×10⁻²⁶ × 90,000/0.10 ≈ 4.2×10⁻²⁰ N. One molecule is nothing; 10²² of them are an atmosphere.
8. Flux = 0.25 × 2.45×10²⁵ × 468 ≈ 2.9×10²⁷ m⁻²s⁻¹. On 1.0 cm² = 1.0×10⁻⁴ m²: about 2.9×10²³ hits per second.

## Essay prompts

1. Explain to a shopkeeper why a suction cup sticks and why you do not feel 10⁵ Pa crushing you, using molecular collisions and pressure differences.
2. The derivation assumed molecules pass through each other without effect on the average. When would intermolecular collisions change the pressure result, and what physical effect would you then be describing?
3. A piston retreats slowly while gas expands. Trace, molecule by molecule, where the work done by the gas comes from, and why the gas cools if no heat flows in.

## Summary

One molecule delivers impulse 2 m v_x per wall hit, hits |v_x|/(2L) times per second, and exerts average force m v_x²/L. Summing and using isotropy, ⟨v_x²⟩ = ⟨v²⟩/3, gives p = (1/3)(N/V) m ⟨v²⟩ = (1/3) ρ v_rms², and pV = (2/3) of total translational kinetic energy. Partial pressures add (Dalton); equal p, V, T means equal N (Avogadro).

What you can now do: derive pressure from momentum flux, compute p from density and v_rms, handle partial pressures, and estimate wall collision rates and pressure forces on areas.

Forward link: Topic 3 identifies (1/2) m ⟨v²⟩ with (3/2) k_B T, turning pV = (2/3) N ⟨KE⟩ into the ideal gas law pV = N k_B T (thermo-kinetic-theory).
