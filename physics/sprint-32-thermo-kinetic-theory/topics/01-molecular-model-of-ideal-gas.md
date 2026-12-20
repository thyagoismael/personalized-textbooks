# 1. Molecular Model of an Ideal Gas

Inflate a bicycle tyre in an equatorial town on a hot afternoon, then check it on a cool morning. The pressure has fallen, though no air escaped. Squeeze a sealed plastic bottle and it pushes back. A gas behaves like something springy filling every corner of its container, yet you can pour it, compress it to a tenth of its volume, and mix two gases completely. The kinetic theory explains all of this with one picture: a gas is a huge number of tiny particles in ceaseless random motion, colliding with each other and with the walls. Pressure, temperature, diffusion, and viscosity are not separate mysteries. They are bookkeeping on those collisions.

This sprint builds that picture quantitatively. It assumes the previous sprint's temperature, heat, and thermal equilibrium, plus mechanics: momentum, kinetic energy, and averages.

## The model, stated plainly

An **ideal gas** is a model gas defined by five assumptions.

1. **Many point particles.** The gas consists of N identical molecules, each of mass m. Their own volume is negligible compared with the container volume V.
2. **No forces between collisions.** Molecules exert no attraction or repulsion on each other except during brief collisions. Between collisions each molecule travels in a straight line at constant velocity.
3. **Elastic collisions.** Collisions with walls and with each other conserve total kinetic energy and momentum. A molecule bouncing off a stationary wall reverses the velocity component perpendicular to the wall and keeps its speed.
4. **Random motion.** Directions are isotropic: no direction is preferred. Positions are uniform through the volume in equilibrium.
5. **Classical mechanics.** Each molecule obeys Newton's laws; its kinetic energy is (1/2) m v².

Real gases obey this model well when they are dilute and not too cold: air at room temperature and atmospheric pressure is ideal to better than about 0.1%. The model fails near condensation, at high pressure where molecular volume and attractions matter (a CO₂ cylinder, a refrigerant near liquefaction), and at very low temperature where quantum effects appear. The corrections have a name, the van der Waals equation, met in a later sprint; here we first extract everything the simple model gives, which turns out to be a great deal.

## Counting molecules: moles and number density

Chemistry counts molecules in **moles**. One mole contains Avogadro's number of particles:

$$N_A = 6.022 \times 10^{23} \text{ mol}^{-1}$$

If a sample has n_mol moles (written n here, but beware: physics also uses n for number density; this sprint writes n_mol for moles when confusion is possible), then N = n_mol N_A. The **molar mass** M is the mass of one mole: for nitrogen N₂, M = 28 g/mol = 0.028 kg/mol; for oxygen O₂, 32 g/mol; for helium, 4 g/mol; for hydrogen H₂, 2 g/mol. One molecule's mass is m = M/N_A. For N₂, m = 0.028/(6.022×10²³) ≈ 4.65×10⁻²⁶ kg. Absurdly small, and there are absurdly many of them. The product is an ordinary mass.

The **number density** is molecules per unit volume, written here as N/V, to avoid clashing with moles. At standard atmospheric pressure p = 1.013×10⁵ Pa and T = 300 K, the ideal gas law pV = N k_B T (derived in Topic 2, used here as a preview) gives

$$N/V = p/(k_B T) = 1.013\times10^5/(1.381\times10^{-23} \times 300) \approx 2.45\times10^{25} \text{ m}^{-3}$$

where k_B = 1.381×10⁻²³ J/K is **Boltzmann's constant**, the conversion factor between temperature and energy per molecule. Its molar version is the gas constant R = N_A k_B = 8.314 J/(mol·K), so pV = n_mol R T is the same law counted per mole.

## How empty is air?

Number density 2.45×10²⁵ per cubic metre sounds crowded until you compute the spacing. If molecules sat on a cubic grid, each would occupy volume 1/(N/V) ≈ 4.1×10⁻²⁶ m³, a cube of side about 3.4×10⁻⁹ m, or 3.4 nm. A nitrogen molecule is roughly 0.37 nm across. So the typical gap between neighbours is about ten molecular diameters. Air is mostly empty space, which is exactly why the point-particle and no-force assumptions work: molecules spend almost all their time flying freely, not touching.

Compare a liquid. Water has density 1000 kg/m³ against air's roughly 1.2 kg/m³, about 800 times denser. In liquid water molecules are essentially in contact, spacing comparable to molecular size, forces never switch off. That is why liquids are nearly incompressible and gases are not: compressing a gas mostly removes empty space; compressing a liquid means pushing molecules into each other's repulsion.

Worked check, with constants stated: k_B = 1.381×10⁻²³ J/K, T = 300 K, p = 1.013×10⁵ Pa. Mean spacing 3.4 nm against molecular diameter 0.37 nm. Ratio about 9. If pressure rises to 100 atm at the same temperature, density rises 100-fold, spacing falls by the cube root of 100, about 4.6, to roughly 0.74 nm, only two diameters. There the ideal model starts to strain, as expected. Units check: p/(k_B T) is (J/m³)/(J) = 1/m³. Correct for a number density.

## Averages: the only honest language for 10²⁵ particles

No one tracks 10²⁵ molecules. Kinetic theory works with **averages** over the ensemble, written with angle brackets: ⟨v²⟩ is the mean of the squared speed, ⟨(1/2) m v²⟩ the mean kinetic energy per molecule. Averages are stable precisely because N is huge: relative fluctuations scale as 1/√N, about 10⁻¹² for a litre of air. That is why pressure on a tyre gauge is steady even though it is the sum of random molecular hammer blows. 
Two averages must not be confused. The **mean speed** ⟨v⟩ averages the speed itself. The **root-mean-square speed** v_rms = √⟨v²⟩ squares first, averages, then takes the square root. They differ because squaring weights fast molecules more. Topic 5 computes both; v_rms is the one tied directly to pressure and temperature.

> **Misconception:** "Gas molecules expand to fill the container because they repel each other." In the ideal model they do not repel at all between collisions. A molecule simply flies straight until it hits something; with nothing to stop it, the ensemble spreads through all available volume. Expansion into a vacuum needs no pushing force, which is why free expansion of an ideal gas does no work and (Topic 3) changes no temperature. Real attractions slightly oppose expansion, they do not cause it.

## What the model will predict

From these five assumptions alone, the next topics derive: pressure as momentum delivered to walls (Topic 2); temperature as mean molecular kinetic energy (Topic 3); the full distribution of speeds (Topic 4); characteristic speeds near 500 m/s for air at room temperature, faster than a rifle bullet's muzzle velocity is not, but comparable (Topic 5); how far a molecule travels between collisions, about 67 nm in air (Topic 6); why gases diffuse slowly despite fast molecules, and why viscosity rises with temperature (Topic 7); and how energy is shared among translation, rotation, and vibration (Topic 8). Each prediction is testable, and the model survives the tests in its domain. That is the standard to hold it to.

Worked check: how many molecules in a 1.0 litre (1.0×10⁻³ m³) bottle of air at 300 K and 1 atm? N = (N/V) V = 2.45×10²⁵ × 1.0×10⁻³ = 2.45×10²² molecules, which is 2.45×10²²/6.022×10²³ ≈ 0.041 mol, mass about 0.041 × 29 g ≈ 1.2 g, using air's mean molar mass 29 g/mol. Density 1.2 kg/m³. Consistent with the known density of air; the model and the scale agree.

## Exercises

Use k_B = 1.381×10⁻²³ J/K, R = 8.314 J/(mol·K), N_A = 6.022×10²³ mol⁻¹, 1 atm = 1.013×10⁵ Pa throughout this sprint unless stated otherwise.

1. How many molecules are in 0.50 mol of oxygen? What is the mass of one O₂ molecule?
2. A sealed 2.0 L container holds air at 300 K and 2.0 atm. Find N, n_mol, and the mass (M_air = 29 g/mol).
3. Estimate the mean molecular spacing in air at 300 K and 10 atm. Compare with a molecular diameter of 0.37 nm. Is the ideal model still plausible?
4. Water: density 1000 kg/m³, M = 18 g/mol. Find its number density and mean spacing. Compare with air.
5. A vacuum chamber reaches p = 1.0×10⁻⁴ Pa at 300 K. Find N/V and the mean spacing. How many molecules remain in 1.0 L?
6. Show that R = N_A k_B numerically, with units.
7. Relative fluctuations scale as 1/√N. Estimate them for 1 L of air and for a cube of air 1.0 μm on a side at 1 atm, 300 K.
8. A tyre of volume 0.040 m³ is inflated to 2.5 atm gauge (3.5 atm absolute) at 300 K. Estimate the mass of air inside. (M_air = 29 g/mol.)

## Solutions

1. N = 0.50 × 6.022×10²³ = 3.01×10²³. m = 0.032/6.022×10²³ ≈ 5.31×10⁻²⁶ kg.
2. N/V at 2 atm is twice the 1 atm value: 4.90×10²⁵ m⁻³. N = 4.90×10²⁵ × 2.0×10⁻³ = 9.8×10²². n_mol = N/N_A ≈ 0.163 mol. Mass ≈ 0.163 × 29 ≈ 4.7 g.
3. Density 10 times higher, spacing smaller by 10^(1/3) ≈ 2.15: about 1.6 nm, roughly 4.3 diameters. Still mostly empty; ideal model reasonable, corrections at the percent level or below.
4. n_mol per m³ = 1000/0.018 ≈ 5.56×10⁴ mol/m³; N/V ≈ 3.35×10²⁸ m⁻³, about 1400 times air. Spacing = (1/(N/V))^(1/3) ≈ 3.1×10⁻¹⁰ m = 0.31 nm, comparable to molecular size: molecules in contact, as claimed.
5. N/V = p/(k_B T) = 1.0×10⁻⁴/(1.381×10⁻²³ × 300) ≈ 2.4×10¹⁶ m⁻³. Spacing ≈ (4.1×10⁻¹⁷)^(1/3) ≈ 3.5×10⁻⁶ m. In 1 L: N ≈ 2.4×10¹³ molecules. Even a good vacuum is crowded by particle count; it is empty only by pressure standards.
6. N_A k_B = 6.022×10²³ × 1.381×10⁻²³ ≈ 8.32 J/(mol·K), matching R = 8.314 within rounding. Units: (1/mol)(J/K) = J/(mol·K).
7. 1 L: N ≈ 2.45×10²², 1/√N ≈ 6×10⁻¹², utterly negligible. 1 μm cube: V = 10⁻¹⁸ m³, N ≈ 2.45×10⁷, 1/√N ≈ 2×10⁻⁴. Still small; fluctuations become important only far below this scale.
8. n_mol = pV/(R T) = (3.5 × 1.013×10⁵ × 0.040)/(8.314 × 300) ≈ 5.7 mol. Mass ≈ 5.7 × 29 g ≈ 165 g. A tyre holds a coffee-mug mass of air; its stiffness comes from pressure, not mass.

## Essay prompts

1. Explain to a shopkeeper why a gas fills its container and pushes on the walls, without using the words "want" or "repel". Use the bottle and tyre examples.
2. The ideal gas model assumes no forces between molecules, yet real gases liquefy. What does liquefaction tell you about real molecules, and in what regime (pressure, temperature, density) should you stop trusting the ideal model? Give numbers.
3. "Averages over 10²⁵ particles are effectively exact." Defend or attack this claim using the 1/√N scaling and one situation where fluctuations do matter.

## Summary

An ideal gas is many point molecules, no forces between elastic collisions, random isotropic motion, classical mechanics. Count with moles (N_A = 6.022×10²³), molar mass M, number density N/V = p/(k_B T), with k_B = 1.381×10⁻²³ J/K and R = N_A k_B = 8.314 J/(mol·K). Air at 300 K, 1 atm: N/V ≈ 2.45×10²⁵ m⁻³, spacing ≈ 3.4 nm, about ten molecular diameters: mostly empty space, which is why the model works and why gases compress.

What you can now do: state the five assumptions, convert between N, moles, and mass, estimate number density and molecular spacing, and judge whether the ideal model is plausible for a given gas state.

Forward link: Topic 2 derives pressure from molecular collisions with a wall, turning this picture into the ideal gas law (thermo-kinetic-theory).
