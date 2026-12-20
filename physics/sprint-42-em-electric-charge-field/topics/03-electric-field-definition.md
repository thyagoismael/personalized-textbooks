# Topic 3 — The Electric Field: Definition

Put a small charged bead near a charged metal sphere. It is pushed or pulled. Replace it with a bead carrying twice the charge: the force doubles. Replace it with a negative bead: the force reverses. The sphere did not change. Something about the space around the sphere stayed fixed while the response depended on the bead. That fixed something is the **electric field**. The field idea separates the source from the test object, and it is the step that turns electrostatics from pairwise forces into a theory of space itself. Maxwell's equations, radio waves, and light all descend from this step.

## Definition

The electric field **E** at a point is the force per unit positive test charge placed at that point:

$$ E = F / q₀ $$

where q₀ is a **test charge**: small enough that it does not disturb the source charges, and taken positive by convention so that E points in the direction of force on a positive charge. The unit is newtons per coulomb, N/C. Later, potential will give the equivalent unit volt per metre, V/m; 1 N/C = 1 V/m exactly. Field strength near a rubbed comb can be thousands of N/C. The fair-weather atmospheric field near Earth's surface is about 100 to 150 N/C downward. Air breaks down and sparks at roughly 3 × 10⁶ N/C at ordinary pressure. Inside an atom, fields reach 10¹¹ N/C.

Once E is known at a point, force on any charge q there is

$$ F = qE $$

with sign included: positive q feels force along E, negative q feels force opposite E. This is the working equation. Coulomb's law computes fields from sources; F = qE computes what fields do to charges. Keep the two jobs separate and half the sign errors in electrostatics disappear.

For a point source charge Q, put a test charge q₀ at distance r. Coulomb gives F = kQq₀/r², so dividing by q₀,

$$ E = kQ / r² $$

directed radially outward if Q is positive, radially inward if Q is negative. In vector form E = (kQ/r²) r̂, where r̂ points from source to field point and the sign of Q carries the direction. The field exists whether or not a test charge is present to feel it. The test charge is a measuring probe, like a thermometer; the temperature does not begin when the thermometer arrives.

> **Misconception:** "The field is just a bookkeeping trick; only forces are real." In statics you can indeed compute everything with pairwise forces. But when charges move, field changes travel at light speed and carry energy and momentum through empty space; sunlight heats Earth with no charges in between. The field is physically real. Even in statics, field language is the only practical way to describe continuous distributions and conductors.

## What the test charge must not do

The definition hides a condition: q₀ must be small enough not to rearrange the sources. Bring a large test charge near a neutral conductor and it induces charge separation, changing the very field you wanted to measure. Bring it near charges fixed on insulators and nothing moves, so the condition is easily met. Formally, E is the limit of F/q₀ as q₀ approaches zero. In practice, "small compared with source charges, and sources held fixed" is the working rule.

A related point: a charge does not exert a net force on itself through its own field. When computing force on q, use the field of all *other* charges. The field at the exact location of a point charge is singular, infinite in the idealisation, which is the mathematics telling you the point model has been pushed past its domain. Real charges have size; inside an electron's structure, classical electrostatics is not the right theory.

## Motion of a charge in a field

A charge in a field accelerates: a = F/m = qE/m. The ratio q/m decides how violently it responds. For an electron, |q|/m = 1.76 × 10¹¹ C/kg. For a proton, 9.58 × 10⁷ C/kg, about 1836 times smaller. That is why electrons move in circuits and cathode-ray tubes while nuclei stay put, and why ion thrusters accelerate heavy ions for thrust but need high voltages to do it.

In a **uniform field**, E the same everywhere in a region, a charged particle behaves like a projectile under constant acceleration. Between parallel plates, an electron entering horizontally follows a parabola, exactly like a ball thrown sideways in gravity, with qE playing the role of mg. This is the operating principle of oscilloscopes, inkjet deflection, and mass spectrometers. Kinematics from the mechanics sprints applies unchanged: constant acceleration, component by component.

Energy enters soon, but one fact belongs here: work done by a uniform field on charge q moving displacement d along the field is W = qEd. Move a positive charge with the field and the field does positive work; move it against the field and you do work, storing potential energy. Topic order in the graph puts potential in the next node, em-electric-potential, where voltage makes this precise.

> **Misconception:** "Field direction is the direction a charge moves." Field direction is the direction of force on a positive charge, hence of its acceleration, not necessarily its velocity. An electron fired across a field keeps its sideways velocity while gaining velocity opposite E. A positive charge released from rest does move along E, but that is a special case, not the definition.

## Worked checks

**Check 1 — field of a point charge.** Q = +5.0 nC. At r = 3.0 cm, E = 8.99 × 10⁹ × 5.0 × 10⁻⁹/(0.030)² = 44.95/9.0 × 10⁻⁴ ≈ 5.0 × 10⁴ N/C, radially outward. Units: (N·m²/C²)(C)/(m²) = N/C. Force on an electron there: F = qE = −1.602 × 10⁻¹⁹ × 5.0 × 10⁴, magnitude 8.0 × 10⁻¹⁵ N toward Q. Check consistency with Coulomb directly: kQe/r² gives the same number, as it must.

**Check 2 — Earth's field.** Take E = 150 N/C downward. Force on a +1.0 μC charge: F = 10⁻⁶ × 150 = 1.5 × 10⁻⁴ N downward, equivalent to the weight of about 15 mg. Force on an electron: 1.602 × 10⁻¹⁹ × 150 = 2.4 × 10⁻¹⁷ N upward, but electron weight is mₑg = 8.9 × 10⁻³⁰ N, so electric force exceeds gravity by about 10¹². For elementary particles, gravity is negligible in any laboratory field. For a charged dust grain, compare qE with mg case by case; that comparison is how electrostatic precipitators are designed.

**Check 3 — acceleration in a modest field.** E = 1000 N/C. Proton: a = eE/mₚ = 1.602 × 10⁻¹⁶/1.673 × 10⁻²⁷ ≈ 9.6 × 10¹⁰ m/s². Electron: a = 1.602 × 10⁻¹⁶/9.11 × 10⁻³¹ ≈ 1.8 × 10¹⁴ m/s², opposite direction. In 1.0 ns an electron gains Δv = aΔt ≈ 1.8 × 10⁵ m/s. Magnitude check: fields accelerate electrons to useful speeds in nanoseconds and millimetres, which is why vacuum tubes and electron microscopes are compact.

## Calculation exercises

1. Find E at 0.10 m from a point charge of −8.0 μC. Give magnitude and direction. What force acts on a +2.0 nC charge there?
2. At what distance from a +1.0 μC point charge is E = 1000 N/C?
3. A charge q = −4.0 μC experiences force 0.020 N in the +x direction. Find E at its location, magnitude and direction.
4. An electron is released from rest in a uniform field E = 500 N/C pointing in +x. Find its acceleration and its velocity after 2.0 ns. How far has it moved?
5. A proton and an electron are each placed in E = 2.0 × 10⁴ N/C. Find each acceleration. How many times larger is the electron's?
6. The field at a point is 300 N/C in the −y direction. Find the force vector on (a) +5.0 μC, (b) −5.0 μC, (c) an electron.
7. A charged oil drop of mass 1.0 × 10⁻¹⁵ kg hangs motionless in a vertical field of 1.0 × 10⁵ N/C. Find its charge and sign, given E points downward. Use g = 9.8 m/s². This is Millikan's experiment in miniature.
8. Estimate E at the surface of a hydrogen atom, r = 0.53 × 10⁻¹⁰ m from the proton. Compare with air breakdown, 3 × 10⁶ N/C.

## Essay prompts

1. Why define E using a positive test charge, and why must the test charge be small? What goes wrong with a large test charge near a conductor?
2. "The field exists only when a charge is there to feel it." Attack or defend, using sunlight or radio as evidence about fields in empty space.
3. Explain to an electronics technician why a 100 N/C atmospheric field is harmless to a person but a charged plastic tray can destroy a chip. Use charge, capacitance intuition, or field concentration near small objects.

## Solutions

1. E = 8.99 × 10⁹ × 8.0 × 10⁻⁶/0.010 = 7.2 × 10⁶ N/C, toward the negative charge. Force on +2.0 nC: F = 2.0 × 10⁻⁹ × 7.2 × 10⁶ = 0.014 N, also toward the source.
2. r = √(kQ/E) = √(8.99 × 10⁹ × 10⁻⁶/1000) = √8.99 ≈ 3.0 m.
3. E = F/q = 0.020/(−4.0 × 10⁻⁶) = −5000 N/C in x terms: magnitude 5000 N/C in the −x direction. Negative charge feels force opposite E.
4. a = eE/mₑ = 1.602 × 10⁻¹⁹ × 500/9.11 × 10⁻³¹ ≈ 8.8 × 10¹³ m/s² in −x. v = a t = 8.8 × 10¹³ × 2.0 × 10⁻⁹ = 1.8 × 10⁵ m/s. Distance = (1/2)at² = 0.5 × 8.8 × 10¹³ × 4.0 × 10⁻¹⁸ = 1.8 × 10⁻⁴ m = 0.18 mm.
5. Proton a = 1.602 × 10⁻¹⁹ × 2.0 × 10⁴/1.673 × 10⁻²⁷ ≈ 1.9 × 10¹² m/s² along E. Electron a ≈ 3.5 × 10¹⁵ m/s² opposite E. Ratio about 1836, the mass ratio.
6. (a) F = 5.0 × 10⁻⁶ × 300 = 1.5 × 10⁻³ N in −y. (b) 1.5 × 10⁻³ N in +y. (c) F = 1.602 × 10⁻¹⁹ × 300 = 4.8 × 10⁻¹⁷ N in +y.
7. Balance: |q|E = mg, |q| = 1.0 × 10⁻¹⁵ × 9.8/1.0 × 10⁵ = 9.8 × 10⁻²⁰ C. E downward and gravity downward, so electric force must be upward: q is negative. |q|/e = 9.8 × 10⁻²⁰/1.602 × 10⁻¹⁹ ≈ 0.61, not an integer; the invented numbers are not a real Millikan drop. Real data gave integer multiples, proving quantisation.
8. E = 8.99 × 10⁹ × 1.602 × 10⁻¹⁹/(0.53 × 10⁻¹⁰)² ≈ 5.1 × 10¹¹ N/C, about 170,000 times air breakdown. Atoms sustain such fields because there is no air to break down and quantum mechanics sets the structure.

## Summary

The electric field E = F/q₀ is force per unit positive test charge, unit N/C, and force on any charge is F = qE with sign included. A point charge Q produces E = kQ/r², outward for positive Q, inward for negative. Charges accelerate as a = qE/m, electrons far more violently than protons. You can now move between force and field without sign errors and estimate field magnitudes from atoms to atmosphere. Forward: Topic 4 draws fields with lines and adds fields from several charges by superposition.
