# 6. Physical Pendulum and Torsion Oscillator

A door swinging on its hinges, a wrench hanging from a nail, a balance wheel in a mechanical watch twisting its hairspring, a drill bit winding up under torque. None of these is a point mass on a string, yet all oscillate with a definite period. This topic generalises the pendulum to any rigid body pivoting under gravity (the **physical pendulum**) and to twisting about an axis (the **torsion oscillator**). The pattern is the same as always: restoring torque proportional to angle, inertia resisting, ω = √(stiffness/inertia). Once you see that template, you can write the period of almost any small oscillation on sight — Topic 8 makes that claim precise.

## Physical pendulum: torque and moment of inertia

A rigid body of mass m pivots about a fixed horizontal axis through point P. Its centre of mass (CM) is a distance d from P. Moment of inertia about P is I_P (recall I measures resistance to angular acceleration, units kg·m²; parallel-axis theorem: I_P = I_CM + m d²). Displace by angle θ from equilibrium (CM directly below P). Gravity acts at the CM with lever arm d sin θ, producing restoring torque τ = −mgd sin θ. Rotational Newton's second law, τ = I_P θ'':

$$ I_P \theta'' = -m g d \sin\theta $$

Small angles, sin θ ≈ θ:

$$ \theta'' + (mgd/I_P)\theta = 0, \qquad \omega = \sqrt{mgd/I_P}, \qquad T = 2\pi\sqrt{I_P/(mgd)} $$

Compare the simple pendulum: point mass at distance L has I_P = mL² and d = L, so ω = √(mgL/(mL²)) = √(g/L). The simple pendulum is the special case, as it must be. Define the **equivalent length** L_eq = I_P/(md): the physical pendulum swings like a simple pendulum of that length. Since I_P = I_CM + md², L_eq = d + I_CM/(md), always longer than d: spreading mass out slows the swing relative to a point mass at the CM, because inertia grows faster than restoring torque.

Worked example: uniform rod, length L, pivoted at one end. I_P = (1/3)mL², d = L/2. ω = √(mg(L/2)/((1/3)mL²)) = √(3g/(2L)). For L = 1.0 m: ω = √(14.7) ≈ 3.83 rad/s, T ≈ 1.64 s. A simple pendulum of length 1.0 m has T ≈ 2.01 s; the rod swings faster because much of its mass is closer to the pivot than 1.0 m. Equivalent length L_eq = I_P/(md) = (1/3 L²)/(L/2) = 2L/3 ≈ 0.67 m. Check: 2π√(0.67/9.81) ≈ 1.64 s. Consistent.

Pivot position matters in a non-obvious way. Pivot at the CM (d = 0): no restoring torque, no oscillation — the body just stays, or rotates freely. Pivot very far away: L_eq ≈ d, like a simple pendulum. Between, T has a minimum. For a rod, minimum period occurs pivoting at distance L/√12 ≈ 0.29L from the CM. There is also a classic reciprocity: pivoting about P or about the centre of oscillation (distance L_eq from P) gives the same period. Kater's pendulum exploits this to measure g precisely with a reversible pendulum, avoiding precise CM location. Good experimental design is often applied oscillation theory.

Measuring I by oscillation: hang an irregular part (a connecting rod, a bracket) from a pivot, measure T and d, solve I_P = mgd(T/2π)². This is a standard workshop/lab method for moment of inertia when geometry is too messy to integrate. The oscillator becomes a measuring instrument, as with the pendulum gravimeter in Topic 5.

## Torsion oscillator: twisting instead of swinging

Fix one end of a wire or rod, attach a disk or bar to the other, twist by angle θ about the wire's axis. The wire exerts restoring torque τ = −κθ, where **κ** (kappa) is the **torsion constant**, units N·m/rad. This is Hooke's law for twisting: torque proportional to angle, within the elastic limit. With moment of inertia I of the attached body about the axis:

$$ I\theta'' = -\kappa\theta, \qquad \omega = \sqrt{\kappa/I}, \qquad T = 2\pi\sqrt{I/\kappa} $$

Same template: stiffness over inertia. For a solid cylindrical wire of radius r, length L_w, shear modulus G_s (a material property; steel ≈ 79 GPa), κ = (π G_s r⁴)/(2 L_w). Note r⁴: doubling wire radius multiplies κ by 16. Torsion springs and sway bars are brutally sensitive to diameter; small corrosion thinning a torsion bar changes its stiffness a lot. Energy: U = (1/2)κθ², exactly analogous to (1/2)kx², with θ in radians.

The balance wheel of a mechanical watch is a torsion oscillator: wheel inertia I, hairspring κ, period set to, say, 0.25 s (4 Hz, 28,800 beats per hour in watchmaker's units). It works in any orientation because gravity provides no restoring torque about its axis — unlike a pendulum clock, which must hang level and still. That is why watches replaced pendulum clocks for portable timekeeping. The Cavendish experiment, measuring G, used a torsion balance: tiny gravitational torque twisted a wire until κθ balanced it, with the oscillation period calibrating κ/I. Torsion oscillators measure small torques precisely because κ can be made very small with a thin, long wire.

Vehicle suspension uses torsion bars in some designs: wheel motion twists a bar anchored to the frame; κ sets ride stiffness. Driveshafts and axle shafts are torsion springs whether you want them or not; their wind-up under torque, and torsional oscillation (driveline shuffle), are real design concerns. A torque wrench clicks or bends by calibrated elastic twist/bend — Hooke's law as a measuring instrument again.

Worked example. Disk I = 0.020 kg·m² on a wire with κ = 0.50 N·m/rad. ω = √(0.50/0.020) = √25 = 5.0 rad/s, T ≈ 1.26 s. Twist it 0.30 rad and release: maximum torque = κθ = 0.15 N·m, energy E = (1/2)κθ² = 0.5 × 0.50 × 0.09 = 0.0225 J, maximum angular speed = θ_max ω = 1.5 rad/s. Check energy: (1/2)I ω_ang_max² = 0.5 × 0.020 × 2.25 = 0.0225 J. Consistent. (Careful: ω here is angular frequency of oscillation; angular speed of the disk is θ', a different quantity with the same units. Context and notation must separate them.)

> **Misconception:** "The physical pendulum period is T = 2π√(d/g), using distance to the centre of mass, like a simple pendulum of length d." Wrong: that ignores how mass is distributed. The correct L_eq = I_P/(md) exceeds d whenever the body has extent. For the rod pivoted at its end, d = L/2 gives T = 2π√(L/(2g)) ≈ 1.42 s for L = 1 m, but the correct period is 1.64 s — a 15% error. Distribution of mass is not a detail; it is the physics of rigid-body oscillation.

## Exercises

1. Uniform rod L = 0.60 m pivoted at one end. Find ω and T. Compare with a simple pendulum of length 0.60 m and of length 0.30 m (the CM distance).
2. A physical pendulum has m = 2.0 kg, d = 0.40 m, I_P = 0.50 kg·m². Find T and L_eq.
3. An irregular part, m = 1.5 kg, d = 0.20 m, oscillates about a pivot with T = 1.10 s. Find I_P and I_CM.
4. Hoop (thin ring) radius R = 0.30 m hung from a peg at its rim, swinging in its plane. I_P = 2mR², d = R. Find T.
5. Torsion oscillator: I = 0.0050 kg·m², T = 0.80 s. Find κ. If twisted 0.50 rad, find maximum torque and stored energy.
6. A steel wire (G_s = 79×10⁹ Pa), radius 0.50 mm, length 0.50 m, carries a disk I = 1.0×10⁻⁴ kg·m². Compute κ = π G_s r⁴/(2L_w) and T.
7. A balance wheel has I = 1.0×10⁻⁸ kg·m² and must oscillate at f = 4.0 Hz. Find required κ.
8. Show that pivoting a physical pendulum at distance d from CM and at distance L_eq − d on the other side of the CM (centre of oscillation) gives the same period. (Use I_P = I_CM + md² and L_eq = I_P/(md).)

## Solutions

1. ω = √(3g/(2L)) = √(29.43/1.20) = √24.5 ≈ 4.95 rad/s, T ≈ 1.27 s. Simple pendulum 0.60 m: T ≈ 1.55 s. Length 0.30 m: T ≈ 1.10 s. Rod period lies between, set by L_eq = 0.40 m.
2. T = 2π√(I_P/(mgd)) = 2π√(0.50/(2.0 × 9.81 × 0.40)) = 2π√(0.0637) ≈ 2π × 0.252 ≈ 1.59 s. L_eq = I_P/(md) = 0.50/0.80 = 0.625 m. Check 2π√(0.625/9.81) ≈ 1.59 s.
3. I_P = mgd(T/2π)² = 1.5 × 9.81 × 0.20 × (0.1751)² ≈ 2.943 × 0.03066 ≈ 0.0902 kg·m². I_CM = I_P − md² = 0.0902 − 1.5 × 0.04 = 0.0302 kg·m².
4. T = 2π√(I_P/(mgd)) = 2π√(2mR²/(mgR)) = 2π√(2R/g) = 2π√(0.60/9.81) ≈ 1.55 s. L_eq = 2R = 0.60 m, the diameter.
5. κ = I(2π/T)² = 0.0050 × (7.854)² ≈ 0.0050 × 61.7 ≈ 0.308 N·m/rad. Max torque = κθ = 0.308 × 0.50 ≈ 0.154 N·m. E = (1/2)κθ² ≈ 0.0385 J.
6. r⁴ = (5.0×10⁻⁴)⁴ = 6.25×10⁻¹⁴ m⁴. κ = π × 79×10⁹ × 6.25×10⁻¹⁴/(2 × 0.50) ≈ π × 4.94×10⁻³ ≈ 0.0155 N·m/rad. ω = √(κ/I) = √(0.0155/1.0×10⁻⁴) = √155 ≈ 12.4 rad/s, T ≈ 0.505 s.
7. ω = 2πf ≈ 25.1 rad/s. κ = Iω² = 1.0×10⁻⁸ × 632 ≈ 6.3×10⁻⁶ N·m/rad. A very soft hairspring, as expected.
8. Let a = I_CM/m. Then L_eq = (a + d²)/d = d + a/d. Centre of oscillation is at distance d' = L_eq − d = a/d from CM. Its equivalent length: L_eq' = d' + a/d' = a/d + d = L_eq. Same L_eq, same T. Reversibility proven; Kater's pendulum rests on it.

## Essay prompts

1. Explain to a shopkeeper how hanging a connecting rod from a pin and timing its swing measures its moment of inertia, and why mass distribution, not just mass and CM position, determines the period.
2. Why did torsion balance wheels replace pendulums in portable clocks, and why do pendulum clocks still win for stationary precision in some settings? Answer from the equations: what provides stiffness and inertia in each, and what disturbs each?
3. A torsion bar loses 10% of its radius to corrosion. Compute the stiffness change, predict the effect on a vehicle using it as a spring, and explain why r⁴ dependence makes inspection of diameter, not just appearance, essential.

## Summary

A physical pendulum obeys I_P θ'' = −mgd sin θ, giving ω = √(mgd/I_P) and T = 2π√(I_P/(mgd)) for small angles, equivalent to a simple pendulum of length L_eq = I_P/(md). A torsion oscillator obeys Iθ'' = −κθ, ω = √(κ/I), U = (1/2)κθ². Both fit the template ω = √(stiffness/inertia). Oscillation timing measures I, g, and small torques.

What you can now do: compute periods for rods, hoops, and irregular bodies; measure moment of inertia by timing; size torsion wires and hairsprings; and avoid the CM-distance shortcut error.

Forward link: Topic 7 adds phasors for combining oscillations; Topic 8 unifies all of these as small oscillations about a potential minimum, the method used across mechanics and beyond.
