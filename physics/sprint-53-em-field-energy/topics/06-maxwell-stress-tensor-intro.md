# Topic 6 — Maxwell Stress Tensor, an Introduction

Two magnets snap together hard enough to pinch skin. Capacitor plates attract. A solenoid tries to crush itself radially and stretch lengthwise. These are field forces, and energy density alone does not give their direction. You need stress: force per area across a surface in the field, with tension along field lines and pressure across them. The Maxwell stress tensor packages that. This topic is an introduction: picture, main formulas in simple geometries, and numbers. Full tensor calculus belongs to later mechanics and field theory. Correct intuition and order of magnitude belong here.

## Tension along, pressure across

Imagine magnetic field lines as stretched elastic bands that also repel each other sideways. That picture is quantitatively useful. Along B, there is tension of magnitude B²/(2μ₀), equal to magnetic energy density u_B. Across B, there is pressure of the same magnitude, B²/(2μ₀), pushing field lines apart. For an electric field, along E there is tension (1/2)ε₀E² = u_E, and across E pressure of the same magnitude.

Stress is force per area, unit pascal, same as energy density. That shared unit from Topic 4 was a hint. A surface placed in a field feels traction, force per area, depending on its orientation relative to the field. If the surface normal is along B, field pulls the surface along B with stress B²/(2μ₀). If the normal is across B, field pushes with that stress. At intermediate angles there are shear components, sideways tractions, which the tensor records.

The **Maxwell stress tensor**, components σ_ij, gives traction on a surface with normal direction j, force component i per area, as t_i = sum over j of σ_ij n_j. In vacuum, one common sign convention is:

$$ σ_ij = ε₀(E_i E_j − (1/2)δ_ij E²) + (1/μ₀)(B_i B_j − (1/2)δ_ij B²) $$

Here i and j label x, y, z components, and δ_ij is 1 if i = j, else 0. Sign conventions vary between books; some define the negative of this. What matters physically is tension along field lines and pressure across, magnitude equal to energy density in simple cases. When you use a formula from another source, check its convention against a known case, such as magnet pole attraction, before trusting signs.

Force on matter inside a closed surface can be computed by integrating traction over that surface, ∫_S t dA, instead of integrating Lorentz force q(E + v × B) over every charge inside. Choose the surface where fields are simple, often in vacuum outside the device. This is the same trick as Gauss's law and Ampère's law: replace a hard volume integral with a surface integral in a region you understand.

## Magnet poles and capacitor plates

A magnet pole face with field B normal to the face, area A, attracting an iron plate, gives force approximately:

$$ F = B²A/(2μ₀) $$

This is pressure B²/(2μ₀) times area. With B = 0.50 T and A = 0.010 m², pressure = 0.25/(2.513 × 10⁻⁶) ≈ 9.9 × 10⁴ Pa, about one atmosphere, and F ≈ 990 N. That is why lifting magnets work and why fingers get pinched. With B = 1.0 T and A = 0.0050 m², pressure = 4.0 × 10⁵ Pa and F ≈ 1990 N. Doubling B quadruples force. Magnet design is mostly a fight for B at the pole, because force follows B².

Capacitor plates attract with pressure (1/2)ε₀E². At E = 1.0 × 10⁵ V/m, pressure = 0.044 Pa, and on A = 0.010 m² force = 4.4 × 10⁻⁴ N. Tiny, matching Topic 1: electric stress in air is weak until near breakdown. At E = 3.0 × 10⁶ V/m, pressure = 40 Pa, still small. Electrostatic actuators work by using tiny gaps, large area, many fingers, and accepting small forces, as in MEMS devices. Magnetic actuators dominate where large force in small volume is needed. Motors are magnetic for this reason, not by tradition.

Inside a solenoid, B along the axis gives tension along the axis, pulling the ends inward, and pressure across, pushing windings outward radially. A high-field magnet is a pressure vessel. At B = 10 T, magnetic pressure = 100/(2.513 × 10⁻⁶) ≈ 4.0 × 10⁷ Pa = 40 MPa, about 390 atmospheres. Structure must contain that, plus quench forces when superconductivity collapses and currents redistribute. MRI and fusion magnets are as much mechanical engineering as electromagnetism. The field tries to tear the coil apart with stress equal to its energy density.

A current-carrying plasma or wire bundle pinches itself: B circles the current, pressure across B and tension along curved B lines squeeze inward. The Z-pinch uses this to compress plasma. The same effect in a liquid metal conductor or an arc is a design concern. Field geometry plus stress picture predicts the direction before any integral.

> **Misconception:** "Stress tensor is abstract mathematics with no shop-floor meaning." Pole attraction F = B²A/(2μ₀), solenoid bursting pressure B²/(2μ₀), and capacitor plate attraction (1/2)ε₀E² × A are shop numbers. The tensor is the general bookkeeping that reduces to those in simple geometry. If a magnet design claims large force from small B and small area, stress arithmetic exposes it.

## Radiation pressure as stress

Topic 4 pressure I/c for absorption equals average energy density u_avg. In stress language, a wave hitting a surface delivers momentum flux across that surface. For a plane wave, relevant stress components oscillate and average to I/c or 2I/c depending on boundary. Static field stress and radiation pressure are one subject: momentum flux in fields. Topic 8 states conservation laws that tie energy flux S, momentum density S/c², and stress together.

Shear stress matters when field meets surface at an angle, or when E and B are not aligned with geometry. Electric motors produce torque because field at the rotor surface has tangential stress component. Maxwell stress integration over the air gap is a standard way to compute motor torque in simulation software. You will not do that integral here. Recognise the method when software reports it: fields computed everywhere, traction integrated over a surface, force and torque out.

## Worked checks

**Check 1 — units and scale.** B = 2.0 T gives pressure 4.0/(2.513 × 10⁻⁶) = 1.6 × 10⁶ Pa, about 16 atmospheres. If a 2 T magnet pole of area 0.010 m² is claimed to pull with only 10 N, it is wrong by three orders of magnitude; expected F ≈ 1.6 × 10⁴ N in ideal contact geometry. Real gaps reduce B at the face. State geometry assumptions.

**Check 2 — electric versus magnetic stress.** E = 3.0 × 10⁵ V/m gives tension (1/2)ε₀E² = 0.40 Pa. B = 1.0 × 10⁻³ T gives B²/(2μ₀) = 0.40 Pa. Equal, and note E = cB again: 3.00 × 10⁸ × 10⁻³ = 3.0 × 10⁵. Stress equality follows energy-density equality.

**Check 3 — limiting case.** B → 0 gives stress → 0 quadratically. Reverse B direction: B² unchanged, pole attraction unchanged. A magnet attracts iron with either pole. Stress formula respects that; a linear-in-B force law would not.

## Calculation exercises

1. Find magnetic pressure for B = 2.0 T, in Pa and atmospheres. Use 1 atm = 1.013 × 10⁵ Pa.
2. A pole face B = 1.0 T, A = 0.0050 m². Find attractive force idealised as B²A/(2μ₀).
3. Capacitor plates E = 2.0 × 10⁵ V/m, A = 0.050 m². Find attraction force.
4. What B gives magnetic pressure 1.0 × 10⁵ Pa, about one atmosphere?
5. A solenoid bore B = 0.50 T, end area 0.010 m². Estimate axial force scale from pressure times area.
6. Electric tension at E = 3.0 × 10⁵ V/m: find stress. What B gives same stress?
7. A lifting magnet must hold 5000 N with pole area total 0.020 m². What B at the faces is required, idealised?
8. B doubles in a magnet design, area fixed. What happens to pressure, force, and stored energy density? What mechanical problem grows?

## Essay prompts

1. Field lines under tension along themselves and pressure across: explain magnet pole attraction, solenoid bursting, and pinch using only that picture, then say where the picture fails.
2. Why are motors magnetic and MEMS actuators often electrostatic? Answer with stress magnitudes, breakdown, gap size, and scaling.
3. A simulation reports motor torque by Maxwell stress integration over the air gap. Explain what is being integrated and why a surface in the gap is a good choice.

## Solutions

1. Pressure = 4.0/(2.513 × 10⁻⁶) = 1.59 × 10⁶ Pa. Divide by 1.013 × 10⁵: about 15.7 atm.
2. F = B²A/(2μ₀) = 1.0 × 0.0050/2.513 × 10⁻⁶ = 1990 N, about 200 kg weight equivalent.
3. Pressure = 0.5 × 8.854 × 10⁻¹² × 4.0 × 10¹⁰ = 0.177 Pa. F = 0.177 × 0.050 = 8.9 × 10⁻³ N. Electrostatic force is small at this field and area.
4. B = √(2μ₀P) = √(2.513 × 10⁻⁶ × 10⁵) = √0.251 = 0.50 T. Half a tesla gives an atmosphere of magnetic pressure.
5. Pressure = 0.25/2.513 × 10⁻⁶ = 9.9 × 10⁴ Pa. Force scale = 9.9 × 10⁴ × 0.010 = 990 N.
6. Stress = 0.5 × 8.854 × 10⁻¹² × 9.0 × 10¹⁰ = 0.398 Pa. B = E/c = 1.0 × 10⁻³ T for equal density and stress.
7. F = B²A/(2μ₀), so B = √(2μ₀F/A) = √(2.513 × 10⁻⁶ × 5000/0.020) = √0.628 = 0.79 T. Feasible with good iron circuit and small gap; gap will demand more ampere-turns.
8. Pressure, force, and u_B all quadruple, following B². Coil structure, pole saturation, heating, and quench forces become limiting. Field strength is bought with mechanics and materials.

## Summary

Maxwell stress describes field tension along E and B and pressure across them, magnitude equal to energy density in simple geometry: (1/2)ε₀E² and B²/(2μ₀). Pole force B²A/(2μ₀) and solenoid bursting pressure are direct applications. Force on matter can be found by integrating traction over a surrounding surface. **What you can now do:** estimate magnetic and electrostatic forces from field and area, and audit magnet claims by B² scaling. Forward: Topic 7 — fields that leave the device entirely. Antennas and dipole radiation.
