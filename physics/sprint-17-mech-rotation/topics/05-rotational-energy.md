# 5. Rotational kinetic energy and work by torque

A spinning flywheel can run a machine through a power cut, smooth a piston engine's pulses, or, if it bursts, throw fragments through walls. It stores energy, and the amount depends on I and ω in a way you can guess from the linear formula: replace m with I and v with ω. This topic derives that energy, connects torque to work and power, and shows why energy methods often beat force methods: they skip the details of the path and audit only the start and end states.

## 5.1 Rotational kinetic energy: (1/2)Iω²

Each particle of a rotating body has speed vᵢ = rᵢω and kinetic energy (1/2)mᵢvᵢ² = (1/2)mᵢrᵢ²ω². Summing over the body, ω² factors out and Σmᵢrᵢ² is I:

$$ K_rot = (1/2)Iω² $$

Units: kg·m² × (rad/s)² = kg·m²/s² = joules. The ω² is the dangerous part. Double the speed, quadruple the stored energy and the rim stress. This is why overspeed is the classic flywheel and grinding-wheel killer, and why speed ratings are printed on wheels and not negotiable.

Worked check. The Topic 3 disc flywheel, I = 1.8 kg·m², spinning at 100 rad/s (about 955 rpm): K = 0.5 × 1.8 × 10,000 = 9,000 J. That equals lifting 90 kg by about 10 m, or running a 100 W load for 90 s. Modest as energy storage, serious as a hazard: 9 kJ in fragments is lethal. Both readings of the same number matter.

A body that translates and rotates — a rolling wheel, a thrown discus — has total kinetic energy K = (1/2)Mv_cm² + (1/2)I_cmω². The split is exact, a consequence of the centre-of-mass decomposition you met with momentum. Topic 7 uses it for rolling.

> **Misconception:** "Rotational energy is a separate kind of energy from kinetic energy." No. It is ordinary kinetic energy of the particles, summed cleverly. (1/2)Iω² is bookkeeping, not a new substance, which is why it trades freely with height, springs, and heat in energy balances.

## 5.2 Work done by torque

A tangential force F_t at radius r, moving through arc Δs = rΔθ, does work W = F_t Δs = (rF_t)Δθ = τΔθ for constant torque. In general, W = ∫ τ dθ. This is the rotational twin of W = ∫ F dx. The work-energy theorem follows: net work by torques equals change in (1/2)Iω². Braking a wheel converts its rotational energy to heat in the pads; the torque-times-angle product tells you how much heat and, with the angle, how far the wheel turns while stopping.

Worked check. A wheel I = 0.50 kg·m² spins at 40 rad/s. A brake applies constant torque 10 N·m opposing motion. Initial K = 0.5 × 0.50 × 1,600 = 400 J. Stopping angle: Δθ = W/τ = 400/10 = 40 rad, about 6.4 revolutions. Cross-check with dynamics: α = τ/I = 20 rad/s², stopping time 40/20 = 2.0 s, angle = average ω × t = 20 × 2.0 = 40 rad. Energy and dynamics agree, as they must; use whichever is shorter for the question asked.

## 5.3 Power: P = τω

Power is work per time. With W = τΔθ, dividing by time gives P = τω for torque acting on a body rotating at ω. Units: N·m × rad/s = watts. This single formula sizes every motor, engine, and turbine: power is torque times speed, so a gearbox trading speed for torque (or the reverse) conserves power, minus losses. A car engine making 200 N·m at 4,000 rpm (ω ≈ 419 rad/s) delivers P = 200 × 419 ≈ 84 kW, about 112 horsepower. In a low gear the wheels get more torque and less speed; power at the wheels is the same 84 kW minus drivetrain losses. Anyone claiming a gearbox "creates power" is selling something.

Worked check. A drill delivers 0.50 N·m at 1,500 rpm (ω ≈ 157 rad/s). P = 0.50 × 157 ≈ 79 W of mechanical power at the bit. If the drill draws 300 W electrically, efficiency is about 26%, the rest heating the motor and gearbox. Plausible for a small tool, and the calculation took one line because P = τω is the right tool.

Note the design tension P = τω creates. For fixed power, high speed means low torque: shafts can be thinner, but bearings and balance get demanding. Low speed means high torque: fat shafts, big gears. Electric motors spinning fast with a reduction gearbox, versus slow direct-drive motors, are this trade-off made of metal.

## 5.4 Energy methods versus dynamics

Use energy when the question asks about speeds and positions, not times or forces. Example: a rod pivoted at one end, released from horizontal, falls to vertical. Find ω at the bottom. Energy: centre of mass drops L/2, so MgL/2 = (1/2)Iω² with I = (1/3)ML². Then ω² = 3g/L. For L = 1.2 m, ω = √(24.5) ≈ 4.95 rad/s, tip speed Lω ≈ 5.9 m/s. No torque integration, no time. If the question asked for pivot force at the bottom, you would return to dynamics with this ω in hand. Choosing the method to fit the question is a skill, not a preference.

Conservation of mechanical energy holds when only gravity and ideal constraints do work. Friction torque converts mechanical energy to heat; include it as W_friction = −τ_f Δθ. The audit must balance: energy in, energy stored, energy dissipated. If your numbers do not balance, an error exists somewhere, and the imbalance size often points at it.

Energy accounting also sets thermal limits. Every braking event dumps the wheel's kinetic energy into pads and discs as heat; repeat the event faster than cooling removes it and temperatures climb until friction material fades or fluid boils. Racing brakes are sized by energy per lap and cooling airflow, not by peak torque alone. The same logic governs resistor banks that absorb energy from electric drives during deceleration, and the dump loads that protect wind turbines in overspeed. Whenever a rotating mass must stop, ask two questions: how many joules, and over how many seconds? The first sizes the heat sink, the second sizes the power rating. Topic 5's formulas answer both from I, ω, and τ.

## Exercises — calculation

1. Find K_rot for I = 0.80 kg·m² at ω = 25 rad/s. What is K if ω doubles?
2. A hoop M = 5.0 kg, R = 0.40 m spins at 30 rad/s. Find I and K_rot.
3. A constant torque of 15 N·m acts through 20 rad. How much work is done? If it acts on I = 1.2 kg·m² starting from rest, what final ω results?
4. A motor delivers 40 N·m at 3,000 rpm. Find power in watts and kilowatts.
5. A wheel I = 2.0 kg·m² at 50 rad/s is braked by constant torque 25 N·m. Find stopping angle and stopping time.
6. A solid sphere M = 2.0 kg, R = 0.10 m rolls without slipping at v_cm = 3.0 m/s. Find translational, rotational, and total kinetic energy. (ω = v/R.)
7. A rod L = 0.90 m pivoted at one end falls from horizontal to vertical. Find ω and tip speed at the bottom.
8. A flywheel I = 6.0 kg·m² must store 75 kJ. What ω is required, in rad/s and rpm?

## Exercises — essay

1. Explain why doubling flywheel speed is far more dangerous than doubling its mass, using K = (1/2)Iω² and what I depends on.
2. A gearbox multiplies torque by five. A salesman says it multiplies power by five too. Refute him with P = τω and say what actually happens to speed.
3. When is the energy method better than τ = Iα, and when is it useless? Give one concrete question of each kind.

## Solutions

1. K = 0.5 × 0.80 × 625 = 250 J. Doubling ω quadruples K to 1,000 J.
2. I = MR² = 5.0 × 0.16 = 0.80 kg·m². K = 0.5 × 0.80 × 900 = 360 J.
3. W = τΔθ = 15 × 20 = 300 J. (1/2)(1.2)ω² = 300 gives ω² = 500, ω ≈ 22.4 rad/s.
4. ω = 3,000 × 2π/60 ≈ 314 rad/s. P = 40 × 314 ≈ 12,600 W = 12.6 kW.
5. K = 0.5 × 2.0 × 2,500 = 2,500 J. Angle = 2,500/25 = 100 rad. α = 25/2.0 = 12.5 rad/s², time = 50/12.5 = 4.0 s. Check: average ω 25 × 4.0 = 100 rad.
6. Translational: 0.5 × 2.0 × 9.0 = 9.0 J. ω = 30 rad/s, I = (2/5)(2.0)(0.01) = 0.0080, rotational K = 0.5 × 0.0080 × 900 = 3.6 J. Total 12.6 J. Rotation holds 2/7 of the total for a solid sphere.
7. ω = √(3g/L) = √(32.7) ≈ 5.72 rad/s. Tip speed = 0.90 × 5.72 ≈ 5.1 m/s.
8. ω = √(2K/I) = √(150,000/6.0) = √25,000 ≈ 158 rad/s ≈ 1,510 rpm.

## Summary

Rotational kinetic energy is (1/2)Iω², work by torque is ∫τ dθ (τΔθ if constant), and power is P = τω. Energy audits connect states without tracking time; dynamics gives times and forces. Gearboxes trade torque against speed at fixed power.

**What you can now do:** compute stored rotational energy, braking angles, and motor power, and choose between energy and dynamics methods deliberately.

**Forward:** Topic 6 defines angular momentum L = Iω and its conservation — the rotational twin of momentum conservation from mech-momentum-collisions, and the deepest idea in this sprint.
