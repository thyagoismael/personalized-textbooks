# Topic 1 — Energy Density in Electric and Magnetic Fields

Charge a camera flash capacitor and touch its terminals with a screwdriver. You get a spark, a snap, and possibly a pit in the metal. Where was that energy before the spark? Not in the electrons as a pile of tiny batteries. It was in the electric field between the plates. Likewise, an inductor carrying current resists being switched off and can throw a voltage spike across a transistor. That energy was in its magnetic field. This sprint is about taking that statement literally, with numbers. Fields store energy, transport it, and carry momentum. Circuits and antennas are ways of shaping fields.

## Energy per volume

**Energy density**, written u, is stored energy divided by volume. Its unit is joule per cubic metre, J/m³. For an electric field E in vacuum:

$$ u_E = (1/2)ε₀E² $$

Here ε₀ = 8.854 × 10⁻¹² C²/(N·m²) is the permittivity of free space. E is in volt per metre, V/m. For a magnetic field B in vacuum:

$$ u_B = B²/(2μ₀) $$

Here μ₀ = 4π × 10⁻⁷ T·m/A is the permeability of free space, and B is in tesla, T. If both fields are present, total density is u = u_E + u_B. Total stored energy is the volume integral, U = ∫ u dV, read as: add u times each small volume element over all space where the field exists. If u is uniform over volume V, this is just U = uV.

These formulas are not definitions invented for convenience. They come from the work needed to build the field. Charging a capacitor bit by bit, against a growing voltage, gives U = (1/2)CV². For parallel plates, C = ε₀A/d and E = V/d, with plate area A and separation d. Substituting gives U = (1/2)ε₀E² × (Ad). The factor Ad is the volume between the plates. So (1/2)ε₀E² is energy per volume. The same argument for an inductor, U = (1/2)LI², with a long solenoid, gives B²/(2μ₀) per volume inside it. The lumped formulas and the field formulas are the same bookkeeping at two levels.

## How big are these densities?

Put numbers in. A strong laboratory electric field, E = 1.0 × 10⁵ V/m, gives u_E = 0.5 × 8.854 × 10⁻¹² × 10¹⁰ = 0.044 J/m³. Air breaks down near E = 3 × 10⁶ V/m, so even at breakdown u_E = 0.5 × 8.854 × 10⁻¹² × 9 × 10¹² ≈ 40 J/m³. That is the ceiling for storing energy in an electric field in air. A litre of it, 10⁻³ m³, holds 0.040 J. Electric field energy storage in air is sparse.

Magnetic storage is far denser at attainable fields. B = 1.0 T, roughly a strong permanent magnet at its pole face, gives u_B = 1/(2 × 4π × 10⁻⁷) ≈ 4.0 × 10⁵ J/m³. That is ten thousand times the air-breakdown electric value. An MRI magnet at 1.5 T has u_B ≈ 9.0 × 10⁵ J/m³ in its bore. Earth's field, B ≈ 5 × 10⁻⁵ T, gives u_B ≈ 1.0 × 10⁻³ J/m³. Small, but not zero, and it fills a huge volume.

Why the asymmetry? To match u_B of a 1 T field with an electric field, you need (1/2)ε₀E² = 4.0 × 10⁵, so E = √(8.0 × 10⁵/ε₀) ≈ 3.0 × 10⁸ V/m, one hundred times air breakdown. Note that 3.0 × 10⁸ is c times 1 T. In general E = cB makes u_E = u_B. That equality will return for waves, where nature enforces E = cB and the energy splits half and half. In static laboratory devices, B wins because we can make 1 T easily and cannot make 10⁸ V/m in air.

This explains a design fact. Energy storage devices that use fields directly — capacitors and inductors — store little energy compared with batteries or fuel, unless volumes or fields are large. A 100 μF capacitor at 12 V stores U = 0.5 × 100 × 10⁻⁶ × 144 = 0.0072 J. A 10 mH inductor at 2.0 A stores 0.5 × 0.010 × 4.0 = 0.020 J. A phone battery stores about 5 × 10⁴ J chemically. Capacitors are for power, meaning fast delivery, not for bulk energy. A defibrillator needs about 200 J delivered in milliseconds; with a 100 μF capacitor, (1/2)CV² = 200 gives V = √(400/10⁻⁴) = 2000 V. High voltage is how you force useful energy into a sparse storage medium.

## Dielectrics and magnetic materials, briefly

In a dielectric material with relative permittivity ε_r, often written K, u_E = (1/2)εE² = (1/2)Kε₀E² at fixed E. But at fixed charge, inserting the dielectric lowers E. Which quantity is held fixed decides whether stored energy rises or falls. This is a recurring trap in capacitor problems, and the field picture resolves it: energy follows E² in the volume, and the battery or the isolated charge constraint tells you how E changes. In magnetic materials, u_B = B²/(2μ) only for linear materials with constant μ. Iron saturates and shows hysteresis, so the simple formula fails; energy then depends on history, and some is lost as heat each cycle. That loss is why transformer cores are laminated silicon steel, not solid iron.

> **Misconception:** "The energy is in the charges or in the current, and the field is just a way to compute forces." The field formulas give the same total as (1/2)CV² and (1/2)LI², but they also say where the energy is, and Topics 2 and 3 will show it moving through space where no charge flows. A picture that only counts charges cannot explain energy crossing empty space from Sun to Earth. The field picture can, and it predicts the flow rate correctly.

## Worked checks

**Check 1 — parallel plates.** Plates of area A = 0.010 m², separation d = 1.0 mm, voltage V = 100 V. Then E = V/d = 1.0 × 10⁵ V/m, u_E = 0.044 J/m³, volume = Ad = 1.0 × 10⁻⁵ m³, so U = 4.4 × 10⁻⁷ J. Cross-check: C = ε₀A/d = 8.854 × 10⁻¹¹ F, U = (1/2)CV² = 0.5 × 8.854 × 10⁻¹¹ × 10⁴ = 4.4 × 10⁻⁷ J. Agrees. Units: (C²/(N·m²)) × (V/m)² reduces to J/m³. Limiting case: double V, E doubles, u and U quadruple. Correct for (1/2)CV².

**Check 2 — solenoid.** A long solenoid, n = 1000 turns per metre, current I = 2.0 A. Inside, B = μ₀nI = 4π × 10⁻⁷ × 2000 = 2.5 × 10⁻³ T. Then u_B = B²/(2μ₀) = (6.3 × 10⁻⁶)/(2.5 × 10⁻⁶) ≈ 2.5 J/m³. Modest field, modest density. To reach 1 T with an air-core solenoid you would need nI ≈ 8 × 10⁵ ampere-turns per metre, which is why strong magnets use iron, superconductors, or both.

**Check 3 — what field gives u = 1 J/m³?** Electric: E = √(2u/ε₀) = √(2/8.854 × 10⁻¹²) ≈ 4.8 × 10⁵ V/m. Magnetic: B = √(2μ₀u) = √(2.5 × 10⁻⁶) ≈ 1.6 × 10⁻³ T. A millitesla-scale field matches a near-breakdown-scale electric field in stored density. Remember this asymmetry; it explains why motors and generators are magnetic machines.

## Calculation exercises

1. Find u_E for E = 2.0 × 10⁵ V/m in vacuum, and the energy in 2.0 litres at that density.
2. Find u_B for B = 0.20 T, and compare it with u_E at air breakdown, 40 J/m³.
3. A capacitor of 470 μF is charged to 25 V. Find stored energy. What voltage on a 100 μF capacitor stores the same energy?
4. An inductor of 100 mH carries 0.50 A. Find stored energy. What current in a 10 mH inductor stores the same?
5. Parallel plates: A = 0.020 m², d = 0.50 mm, V = 200 V. Find C, E, u_E, and U two ways.
6. What B gives the same energy density as E = 3.0 × 10⁶ V/m? What E gives the same as B = 0.010 T?
7. An MRI bore at 1.5 T has u_B ≈ 9.0 × 10⁵ J/m³. What volume at that density holds 1.0 J? What volume holds 1.0 MJ?
8. A supercapacitor is 1.0 F at 2.7 V. Find its stored energy and compare with the 100 μF, 12 V capacitor in the text. Why does the supercapacitor store so much more, in field terms?

## Essay prompts

1. Explain to a shopkeeper why a capacitor the size of a battery stores far less energy than the battery, using u_E and the breakdown field of air. What would have to change for field storage to compete?
2. "Energy is stored in the field" versus "energy is stored in the charges." Give one observation each picture handles well, and say which picture you need for sunlight heating Earth, and why.
3. A dielectric is inserted into an isolated charged capacitor and stored energy falls. Where did the energy go? Answer using E, u_E, and mechanical work. What changes if a battery stays connected?

## Solutions

1. u_E = 0.5 × 8.854 × 10⁻¹² × 4.0 × 10¹⁰ = 0.177 J/m³. In 2.0 × 10⁻³ m³: U = 3.5 × 10⁻⁴ J.
2. u_B = 0.040/(2.513 × 10⁻⁶) = 1.6 × 10⁴ J/m³, about 400 times the air-breakdown electric density.
3. U = 0.5 × 470 × 10⁻⁶ × 625 = 0.147 J. For 100 μF: V = √(2U/C) = √(0.294/10⁻⁴) = 54 V.
4. U = 0.5 × 0.100 × 0.25 = 0.0125 J. For 10 mH: I = √(2U/L) = √(0.025/0.010) = 1.6 A.
5. C = ε₀A/d = 8.854 × 10⁻¹² × 0.020/5.0 × 10⁻⁴ = 3.54 × 10⁻¹⁰ F. E = 200/5.0 × 10⁻⁴ = 4.0 × 10⁵ V/m. u_E = 0.5 × 8.854 × 10⁻¹² × 1.6 × 10¹¹ = 0.708 J/m³. Volume = 1.0 × 10⁻⁵ m³, U = 7.1 × 10⁻⁶ J. Also (1/2)CV² = 0.5 × 3.54 × 10⁻¹⁰ × 4.0 × 10⁴ = 7.1 × 10⁻⁶ J. Agrees.
6. E = cB gives equal densities, so B = E/c = 3.0 × 10⁶/3.0 × 10⁸ = 0.010 T. Conversely E = cB = 3.0 × 10⁶ V/m. Same pair, as it must be.
7. V = U/u = 1.0/9.0 × 10⁵ = 1.1 × 10⁻⁶ m³, about one millilitre, for 1 J. For 10⁶ J: about 1.1 m³. Real MRI stored energy is of order megajoules, which is why a quench is violent.
8. U = 0.5 × 1.0 × 7.29 = 3.6 J, about 500 times the 0.0072 J example. In field terms, the supercapacitor uses an enormous effective plate area and a nanometre-scale separation in the electrochemical double layer, so C is huge even at low voltage. The energy still sits in the field in that thin layer.

## Summary

Electric fields store u_E = (1/2)ε₀E² per volume; magnetic fields store u_B = B²/(2μ₀). At attainable static fields, magnetic density is far larger, which is why electrical machines are magnetic and capacitors store little bulk energy. E = cB makes the two densities equal. **What you can now do:** compute stored field energy from E or B, connect it to (1/2)CV² and (1/2)LI², and judge whether a claimed storage device is plausible. Forward: Topic 2 — if fields store energy, how does it move? The Poynting vector.
