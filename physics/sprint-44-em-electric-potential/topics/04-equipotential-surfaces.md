# Topic 4 — Equipotential Surfaces

A topographic map shows contour lines of equal altitude. Walk along a contour and gravity does no work on you; walk across contours and you climb or descend. Closely spaced contours mean steep ground. An electric potential map works identically: surfaces of constant V are the contours, field lines cross them at right angles pointing downhill for a positive charge, and spacing reveals field strength. Learning to read this map is learning to see electrostatics whole.

In two dimensions we draw equipotential lines; in three, equipotential surfaces. The rules are the same. Every conductor in electrostatic equilibrium is one equipotential surface, a fact with immediate engineering consequences: bonding metal parts together forces them to the same V, and a worker standing on an equipotential platform inside a high-voltage yard is safe precisely because no potential difference drives current through the body.

## Definition and the no-work rule

An **equipotential surface** is the set of points where V has one specified value. Moving a charge q along such a surface changes its potential energy by ΔU = qΔV = 0. The field does no work along the surface. Since work is force times displacement component along force, and displacement lies in the surface, the field must have no component in the surface: **E is perpendicular to every equipotential surface**, pointing from higher V toward lower V.

That perpendicularity is a theorem, not a drawing convention. If E had a tangential component, a charge sliding along the surface would gain or lose energy while ΔV = 0, contradicting ΔU = qΔV. Field lines therefore meet equipotentials at right angles everywhere. In a correct diagram, lines and contours form a curvilinear grid of right angles, like latitude and longitude. If your sketch shows them crossing obliquely, the sketch is wrong.

Equipotentials for different V values never cross. A point has one potential; crossing contours would assign it two. Field lines also never cross, since E has one direction at a point. The two families together tile space without intersections within either family.

> **Misconception:** "No work along an equipotential means no force there." Force can be large; it is simply perpendicular to the motion, like the normal force on a level floor or tension in circular motion. A charge constrained to an equipotential surface still feels E pressing it against the constraint. Release the constraint and it accelerates across contours, downhill in U.

## Reading field strength from spacing

Between two nearby equipotentials differing by ΔV, separated by perpendicular distance Δs, the average field magnitude is approximately

$$ E ≈ |ΔV|/Δs $$

with direction from high V to low V. This is Topic 6's gradient in finite-difference form. Crowded contours mean strong field; sparse contours mean weak field. On a contour map drawn with equal ΔV steps, you can rank field strengths by eye before calculating anything. Near a sharp point on a conductor, contours crowd; inside a hollow conductor there are no contours at all, because V is constant and E = 0.

Uniform field between parallel plates is the simplest map: equipotentials are planes parallel to the plates, equally spaced for equal ΔV steps, and E = ΔV/d where d is plate separation, directed from positive plate to negative. A 12 V difference across 3.0 mm gives E = 4000 V/m everywhere between the plates, ignoring edge fringing. This linear relation, volts per metre, is why E's unit V/m is not a coincidence but a definition in disguise.

For a point charge, equipotentials are concentric spheres, V = kQ/r. Equal ΔV steps give radii that spread apart as r grows, because V falls as 1/r: going from 9000 V to 8000 V near a charge is a short step, going from 2000 V to 1000 V is a long one. Contour spacing growing with distance is the map's way of showing E falling as 1/r².

## Conductors are equipotentials

In electrostatic equilibrium, E = 0 inside a conductor; otherwise free charges would move. If E = 0 inside, V is constant throughout the conductor and on its surface. The surface field, just outside, is perpendicular to the surface, with magnitude σ/ε₀ where σ is local surface charge density. Charge crowds where curvature is high, σ and E grow there, and contours crowd outside sharp regions.

Practical consequences follow immediately. A metal enclosure shields its interior: external charges rearrange on the outer surface, interior E stays zero, interior V is constant. This is the Faraday cage. Grounding a conductor fixes its V to earth's V, chosen as zero, and lets charge flow until that condition holds. Bonding two metal parts with a wire forces equal V, eliminating spark risk between them; fuel-handling procedures bond tanker to filling pipe before fuel flows, for exactly this reason. Equipotential bonding in electrical installations, connecting exposed metalwork to earth, ensures a fault raises all touchable metal together, so a person touching two parts sees near-zero ΔV.

> **Misconception:** "Grounding makes a conductor safe because charge disappears into the earth." Charge spreads into a huge reservoir; what grounding really fixes is potential. A grounded conductor sits at V = 0 by definition of the reference, and any charge placed on it flows away until V returns to zero. Safety comes from controlled potential, not vanished charge.

## Equipotentials of common configurations

Dipole: the perpendicular bisector plane is the V = 0 equipotential. Other equipotentials are closed surfaces around each charge near the dipole, merging into distorted spheres farther away. Field lines leave the positive charge, cross contours at right angles, and enter the negative charge. Between two like charges, equipotentials wrap both charges in a peanut shape at low |V| and separate into two spheres at high V; the midpoint is a saddle of the landscape, E = 0 there, V a maximum along the axis and minimum across it.

Two parallel plates with a hole, a charged ring, a coaxial cable: each has a contour map, and numerical field solvers in engineering produce exactly these maps. Reading them is a professional skill. Where contours crowd, insulation is stressed. Where they are sparse, material is wasted. Design is contour management.

One more operational point: moving a charge between two points, work depends only on ΔV between endpoints, never on path. Detours along equipotentials are free; crossings of contours cost or pay qΔV each, and the total is fixed. This path independence is the conservative-force property from Topic 1 wearing map clothing.

## Worked checks

**Check 1 — plate field.** Plates at 12 V and 0 V, separation 3.0 mm. E = 12/0.0030 = 4000 V/m, from positive to negative plate. Equipotentials at 3, 6, 9 V are planes at quarter, half, three-quarter positions. An electron released at the negative plate gains 12 eV crossing to the positive plate, whatever path it takes.

**Check 2 — contour spacing.** A map shows equipotentials 100 V apart; in one region they are 2.0 cm apart, in another 0.50 cm apart. Fields: 100/0.020 = 5000 V/m and 100/0.0050 = 20,000 V/m. Same ΔV, quarter spacing, four times the field. No other data needed.

**Check 3 — point-charge contour.** Q = +3.0 μC. The V = 9000 V equipotential is a sphere of radius r = kQ/V = 8.99 × 10⁹ × 3.0 × 10⁻⁶/9000 ≈ 3.0 m. Field there: E = kQ/r² = V/r = 9000/3.0 = 3000 V/m, radially outward, perpendicular to the sphere. The identity E = V/r holds for a point charge; do not export it to other geometries.

## Calculation exercises

1. Parallel plates differ by 12 V and are 3.0 mm apart. Find E between them and the potential at the midpoint plane if the negative plate is at 0 V.
2. Equipotentials differing by 100 V are 2.0 cm apart in one region. Estimate E there. What spacing would the same ΔV have where E = 20,000 V/m?
3. A charge of 5.0 μC moves along an equipotential surface, then crosses to a surface 40 V lower. Find the work done by the field in each leg.
4. For Q = +3.0 μC, find the radius of the 9000 V equipotential sphere and E on it.
5. A conductor sphere of radius 0.10 m is at V = 5000 V. Find its charge and surface field. What is V inside?
6. On a map, V drops from 20 V to 0 over 4.0 cm along a straight line perpendicular to contours. Estimate E and give its direction relative to the contours.
7. Two points A and B lie on the same equipotential; point C is 30 V higher. A charge of −2.0 μC moves A to B to C. Find ΔU for each leg and overall.
8. Plates 2.0 cm apart differ by 600 V. An electron starts at rest at the negative plate. Find E, the energy gained reaching the positive plate in eV and joules, and its final speed.

## Essay prompts

1. Prove from ΔU = qΔV that E is perpendicular to equipotential surfaces, and that equipotentials of different values cannot cross. Why does the same argument forbid field lines crossing?
2. A worker in a substation stands on a metal platform bonded to the equipment being serviced, at tens of kilovolts relative to earth, and is safe. Explain using equipotentials, and state what single mistake would make it lethal.
3. Sketch in words the equipotential map of a dipole and of two equal like charges. Where are contours crowded, where is E zero, and how does each map show it?

## Solutions

1. E = 4000 V/m from + to − plate. Midpoint V = 6.0 V.
2. E ≈ 100/0.020 = 5000 V/m. Spacing for 20,000 V/m: Δs = 100/20,000 = 0.0050 m = 0.50 cm.
3. Along surface: W = 0. Crossing down 40 V: ΔU = qΔV = 5.0 × 10⁻⁶ × (−40) = −2.0 × 10⁻⁴ J, so field work is +2.0 × 10⁻⁴ J.
4. r ≈ 3.0 m; E = V/r ≈ 3000 V/m outward.
5. Q = VR/k = 5000 × 0.10/8.99 × 10⁹ ≈ 5.6 × 10⁻⁸ C. Surface E = V/R = 50,000 V/m. Inside V = 5000 V, E = 0.
6. E ≈ 20/0.040 = 500 V/m, directed perpendicular to contours from 20 V toward 0 V.
7. A to B: ΔV = 0, ΔU = 0. B to C: ΔV = +30 V, ΔU = (−2.0 × 10⁻⁶)(30) = −6.0 × 10⁻⁵ J. Overall ΔU = −6.0 × 10⁻⁵ J. Negative charge moving to higher V loses U.
8. E = 600/0.020 = 30,000 V/m. Energy gain 600 eV = 9.6 × 10⁻¹⁷ J. v = √(2K/m_e) ≈ 1.45 × 10⁷ m/s.

## Summary

Equipotential surfaces are contours of constant V; E is everywhere perpendicular to them, pointing toward lower V, with magnitude estimated by |ΔV|/Δs from contour spacing. Conductors in equilibrium are single equipotentials, which explains shielding, grounding, and bonding. You can now read a potential map, estimate fields from spacing, and compute work from endpoint potentials alone. Forward: Topic 5 derives V from E by integration, making the slope-to-height relation exact.
