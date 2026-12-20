# 3. Temperature and Average Kinetic Energy

Heat a sealed metal can of air and its pressure rises in proportion to the Kelvin temperature. Cool it toward absolute zero and pressure extrapolates toward zero. The previous sprint defined temperature through thermal equilibrium and thermometers. Kinetic theory now says what temperature is, microscopically: a measure of the average translational kinetic energy of molecules. This is the most important identification in the sprint. It converts the gas laws from empirical rules into consequences, and it explains why absolute zero is a floor, not just a cold day.

## Comparing two expressions for pV

Topic 2 derived, from collisions alone,

$$pV = (2/3) N \langle (1/2) m v^2 \rangle$$

Experiment, summarised as the ideal gas law, says

$$pV = N k_B T = n_{mol} R T$$

Both must hold for the same gas. Equate them and cancel N:

$$\langle (1/2) m v^2 \rangle = (3/2) k_B T$$

The mean translational kinetic energy per molecule is (3/2) k_B T, independent of the gas species, the pressure, and the volume. Temperature, times a constant, is mean molecular kinetic energy. Per mole, mean translational kinetic energy is (3/2) R T. Per direction, by isotropy, each of the three velocity components carries (1/2) k_B T: ⟨(1/2) m v_x²⟩ = (1/2) k_B T, and likewise y and z. That per-component result is the seed of equipartition, Topic 8.

Boltzmann's constant k_B = 1.381×10⁻²³ J/K is thus not a property of any gas. It is the exchange rate between the historical temperature scale and energy. If temperature had been defined directly in joules, k_B would be 1 and T would simply be (2/3) of mean kinetic energy. Physicists keep k_B because thermometers came first.

## Numbers: how much energy is thermal?

At T = 300 K, mean translational kinetic energy per molecule is (3/2)(1.381×10⁻²³)(300) ≈ 6.21×10⁻²¹ J. In electron-volts, dividing by 1.602×10⁻¹⁹ J/eV, about 0.039 eV. Chemical bonds are a few eV. That single comparison explains a lot: at room temperature thermal motion rattles molecules but rarely breaks bonds, which is why chemistry is stable yet reactions with small activation barriers proceed. Heat to 3000 K and k_B T is 0.26 eV, mean KE 0.39 eV, and dissociation becomes common. Ionisation energies are around 10 eV, needing tens of thousands of kelvin for a thermal plasma, as in lightning channels and stellar surfaces.

Per mole at 300 K: (3/2) R T = 1.5 × 8.314 × 300 ≈ 3740 J/mol of translational kinetic energy. For a monatomic gas like helium or argon that is the whole internal energy, U = (3/2) n_mol R T. Diatomic gases store more in rotation, Topic 8.

Worked check: a sealed rigid bottle of air at 300 K and 1.00 atm is heated to 360 K. Pressure scales with T at fixed N and V: p₂ = 1.00 × 360/300 = 1.20 atm. Mean molecular KE rises 20%, speeds rise by √1.20 ≈ 1.095, about 9.5%. A tyre checked hot reads high for exactly this reason; the specification pressure is cold for a reason, not pedantry.

Worked check in reverse: extrapolate pressure of a fixed-volume gas to zero. Measurements at, say, 0 °C and 100 °C give pressures in ratio 273.15 : 373.15. The zero of pressure, hence of mean kinetic energy, sits at −273.15 °C. Absolute zero is the temperature at which classical translational motion would stop. Real gases liquefy and quantum mechanics intervenes long before, and the third law of thermodynamics says absolute zero is unreachable in finite steps, but as an extrapolated floor it is exact within the model. Negative Kelvin temperatures exist in special inverted-population systems, but they are not colder than zero; they are hotter than infinity in the precise statistical sense, a topic for statistical mechanics. For gases, T below zero is meaningless because kinetic energy cannot be negative.

## Thermal equilibrium, microscopically

Put two gases at different temperatures in thermal contact through a wall. Faster molecules on the hot side strike the wall harder; energy flows, on average, from hot to cold until mean kinetic energies equalise. That is the zeroth law with a mechanism. Note what equalises: mean kinetic energy per molecule, not speed. In a mixture of hydrogen and oxygen at 300 K, both species have mean KE (3/2) k_B T, but hydrogen molecules, 16 times lighter, move on average 4 times faster. Temperature is an energy, shared equally; speed is species-dependent. This one fact drives effusion, isotope separation, and atmospheric escape.

It also clarifies heat. Heat is energy in transfer due to temperature difference, microscopically disordered molecular energy crossing a boundary. Work is organised energy transfer, a piston moving against pressure. The next sprint, the first law, keeps the accounts; kinetic theory supplies the picture of what is being accounted.

> **Misconception:** "Temperature measures how fast molecules move, so at the same temperature all molecules move at the same speed, and a hot object has fast molecules while a cold one has slow molecules." Two errors. First, at one temperature there is a broad distribution of speeds (Topic 4); temperature fixes only the mean square. Second, at the same temperature different species have different typical speeds; equal mean kinetic energy, not equal speed. A lead atom and a hydrogen molecule at 300 K have the same mean KE and wildly different speeds.

## Internal energy of an ideal gas

Because ideal-gas molecules store no potential energy between collisions, internal energy U depends on temperature alone, not on volume or pressure. Compress an ideal gas isothermally and U does not change; the work you do leaves as heat. Expand it freely into a vacuum, no work, no heat, and U and T do not change. Joule tested this with expanding gas and a sensitive thermometer; the null result, within his precision, supported the model. Real gases cool slightly in free expansion because separating molecules against weak attractions costs energy; the size of that cooling measures the non-ideality.

For monatomic ideal gas, U = (3/2) n_mol R T, so the molar heat capacity at constant volume is C_V = (dU/dT)/n_mol = (3/2) R ≈ 12.5 J/(mol·K). Helium and argon match this well. Diatomic gases near room temperature give about (5/2) R, the extra R being rotation. Topic 8 derives the pattern. Heat capacities are thus a microscope: measure C_V, count the ways a molecule can store energy.

Units check: k_B T is (J/K)(K) = J. R T is J/mol. (3/2) R T for one mole at 300 K is about 3.7 kJ, enough to lift 3.7 kg by 100 m, stored invisibly in molecular motion in 24 litres of gas. Thermal energy is not small; it is merely disordered.

## Exercises

Constants: k_B = 1.381×10⁻²³ J/K, R = 8.314 J/(mol·K), 1 eV = 1.602×10⁻¹⁹ J.

1. Find mean translational KE per molecule at 273 K, 300 K, and 1000 K, in joules and eV.
2. At what temperature is mean translational KE per molecule 1.0 eV? Comment on chemistry and plasmas.
3. A rigid sealed container of gas at 20 °C and 1.00 atm is heated to 120 °C. Find the new pressure. (Convert to kelvin first; state the trap.)
4. Hydrogen and oxygen are mixed at 300 K. Compare mean KE per molecule and v_rms of each species. (M_H2 = 2 g/mol, M_O2 = 32 g/mol.)
5. One mole of helium at 300 K: find U. It is heated at constant volume to 400 K; find ΔU and the heat required.
6. A gas thermometer at constant volume reads p = 80 kPa at 0 °C. What pressure at 100 °C? At what Celsius temperature would p extrapolate to zero, given p proportional to T in kelvin?
7. Estimate k_B T at 300 K in eV and compare with a typical chemical bond, 3 eV, and with hydrogen ionisation, 13.6 eV. Why is air at room temperature neither dissociated nor ionised, yet a flame at 2000 K conducts electricity slightly?
8. Two rigid bottles, each 1.0 L, hold helium and argon respectively, both at 300 K and 1 atm. Compare N, mean KE per molecule, U, and mass. (M_He = 4, M_Ar = 40 g/mol.)

## Solutions

1. (3/2) k_B T: at 273 K, 5.65×10⁻²¹ J = 0.035 eV; at 300 K, 6.21×10⁻²¹ J = 0.039 eV; at 1000 K, 2.07×10⁻²⁰ J = 0.129 eV.
2. T = (2/3)(1.602×10⁻¹⁹)/1.381×10⁻²³ ≈ 7740 K. Bond-breaking and ionisation by pure thermal motion need thousands of kelvin; room-temperature chemistry works because only the tail of the distribution (Topic 4) plus catalysts supply activation energy.
3. T₁ = 293 K, T₂ = 393 K. p₂ = 1.00 × 393/293 ≈ 1.34 atm. Using Celsius ratio 120/20 = 6 would be the classic error; gas laws demand kelvin.
4. Mean KE equal: (3/2) k_B T ≈ 6.21×10⁻²¹ J each. v_rms = √(3 R T/M): H₂, √(3 × 8.314 × 300/0.002) ≈ 1930 m/s; O₂, ≈ 484 m/s. Ratio 4.0 = √(32/2).
5. U = (3/2) R T = 3740 J at 300 K. ΔU = (3/2) R ΔT = 1.5 × 8.314 × 100 ≈ 1250 J. At constant volume no work, so heat in Q = ΔU ≈ 1.25 kJ.
6. p proportional to T: at 373 K, p = 80 × 373/273 ≈ 109 kPa. Zero pressure at T = 0 K = −273 °C (more precisely −273.15 °C).
7. k_B T = 0.0259 eV at 300 K, about 1/100 of a bond energy and 1/500 of ionisation. Only an exponentially tiny tail of molecules reaches eV energies. At 2000 K, k_B T = 0.17 eV and the tail, plus easily ionised impurities, gives slight conductivity; full thermal ionisation needs far higher T.
8. Same p, V, T gives same N ≈ 2.45×10²² and same mean KE and same U = (3/2) n_mol R T with n_mol ≈ 0.041, U ≈ 152 J. Masses differ tenfold: helium about 0.16 g, argon about 1.6 g. Temperature and pressure count molecules and energy, not mass.

## Essay prompts

1. Explain to a shopkeeper why a tyre's pressure rises on a hot day and why temperature must be measured from absolute zero for gas calculations, using molecular energy.
2. "Temperature is average kinetic energy." What exactly is averaged, over what, and what does this definition fail to capture for a solid, a liquid, or radiation? Where is the definition exact?
3. Free expansion of an ideal gas changes neither U nor T, but free expansion of a real gas cools slightly. What does that cooling reveal about intermolecular forces, and how would you design an experiment to measure it?

## Summary

Equating pV = (2/3) N ⟨(1/2) m v²⟩ with pV = N k_B T gives ⟨(1/2) m v²⟩ = (3/2) k_B T: temperature is mean translational kinetic energy per molecule, (1/2) k_B T per direction. At 300 K that is 6.21×10⁻²¹ J ≈ 0.039 eV per molecule, (3/2) R T ≈ 3740 J/mol. Ideal-gas internal energy depends on T alone; monatomic U = (3/2) n_mol R T, C_V = (3/2) R.

What you can now do: convert temperature to molecular energy and back, use kelvin correctly in gas laws, compare species at equal T, and compute U and constant-volume heating for monatomic gases.

Forward link: Topic 4 finds the full Maxwell–Boltzmann distribution of speeds around this mean, which controls reaction rates and evaporation (thermo-kinetic-theory).
