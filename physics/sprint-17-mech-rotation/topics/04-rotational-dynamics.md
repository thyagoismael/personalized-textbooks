# 4. Rotational dynamics: τ = Iα

Push a loaded cart and it accelerates according to F = ma. Twist a flywheel and it angularly accelerates according to the rotational twin: net torque equals moment of inertia times angular acceleration. This topic builds that law, then uses it the way engineers do: free-body diagrams, but for turning. A hanging mass unwinding from a drum, a door closing under a spring, a motor spinning up a load — all are τ = Iα with the right I and honest signs.

## 4.1 The law and where it comes from

For a point mass m at radius r, tangential force F_t gives tangential acceleration a_t = F_t/m, and α = a_t/r. Torque is τ = rF_t. Combine: τ = r(ma_t) = m r² α. The factor mr² is exactly that mass's moment of inertia. Summing over a rigid body, internal forces cancel in pairs, leaving the general law for rotation about a fixed axis:

$$ τ_net = Iα $$

Units check: Iα has units kg·m² × rad/s² = kg·m²/s² = N·m. Correct. The analogy table is now: force ↔ torque, mass ↔ I, acceleration ↔ α, velocity ↔ ω, position ↔ θ. Use it, but remember I depends on axis while mass does not.

Worked check. A disc flywheel I = 1.8 kg·m² (Topic 3) receives net torque 36 N·m. α = τ/I = 20 rad/s². From rest, after 2.0 s, ω = 40 rad/s, about 380 rpm. If instead the same torque acted on the hoop version, I = 3.6, α halves to 10 rad/s². Distribution decides responsiveness.

> **Misconception:** "A spinning object needs a continuous torque just to keep spinning, like a car needs fuel to keep moving." In the ideal model, no: zero net torque means constant ω, exactly as zero net force means constant velocity. Real bearings have friction torque, and that is what you fight. The law itself demands no upkeep.

## 4.2 Method: diagrams, signs, constraints

Rotational problems fail on bookkeeping, not algebra. Use a fixed routine. First, choose the positive rotation direction and write it down. Second, list every torque with sign: applied forces at their lever arms, gravity at the centre of mass, friction opposing motion. Third, write τ_net = Iα. Fourth, add constraint equations linking linear and angular quantities: a rope unwinding without slipping gives a = rα for the hanging mass; rolling without slipping gives a_cm = Rα (Topic 7). Fifth, solve, then check units, sign, and limiting cases.

The constraint step is where coupled systems live. A mass hanging from a rope wrapped on a drum accelerates downward, but slower than g, because some of gravity's effort goes into spinning the drum. Two equations, two unknowns (a and rope tension), one constraint a = rα.

Worked check. Drum: solid cylinder M = 10 kg, R = 0.20 m, so I = (1/2)(10)(0.04) = 0.20 kg·m². Hanging mass m = 5.0 kg on a rope at the rim. Equations: for the mass, mg − T = ma. For the drum, TR = Iα = I(a/R), so T = Ia/R² = 0.20a/0.04 = 5.0a. Substitute: 49 − 5.0a = 5.0a, so a = 4.9 m/s², exactly g/2, and T = 24.5 N. Check limits: if the drum were massless, T would vanish and a = g. If the drum were enormously heavy, a would approach zero and T approach mg. Our answer sits between, as it must. Note T is not mg; assuming tension equals weight is the classic error here, because the mass accelerates.

## 4.3 Physical pendulum and torsional oscillation

A **physical pendulum** is any rigid body swinging about a pivot not at its centre of mass: a hanging sign, a metronome rod, a leg. Gravity's torque is τ = −Mg d sin θ, where d is pivot-to-centre distance. For small angles sin θ ≈ θ, so Iα = −Mg d θ, which is simple harmonic motion with period:

$$ T = 2π√(I / (Mg d)) $$

For a point mass on a light string, I = mL² and d = L, giving T = 2π√(L/g), the familiar result. The general formula shows why a long heavy door swings slowly and why metronomes adjust period by sliding a weight, changing I and d together.

A **torsional pendulum** twists instead: a wire or shaft provides restoring torque τ = −κθ, where κ (kappa) is torsional stiffness in N·m/rad. Period T = 2π√(I/κ). This is how engineers measure unknown moments of inertia: hang the part from a calibrated wire, time the twisting, solve for I. It is also the physics of drive-shaft vibration in vehicles, where κ and I set resonances that must not match engine speeds.

Worked check. A uniform rod L = 1.0 m pivots about one end. I = (1/3)ML², d = L/2. T = 2π√((ML²/3)/(MgL/2)) = 2π√(2L/(3g)) = 2π√(0.068) ≈ 1.64 s. A simple pendulum of length 1.0 m has period 2.0 s. The rod swings faster because its mass is, on average, closer to the pivot than 1.0 m. Sensible.

## 4.4 When the axis is not fixed

The full law is τ = dL/dt about the centre of mass or a fixed point, with L angular momentum (Topic 6). τ = Iα is the fixed-axis special case where I is constant and ω stays along the axis. If the body tumbles freely, I differs by axis and ω need not align with L; motion gets richer, and a tossed phone flipping about its intermediate axis is the famous example. For machines with bearings, fixed-axis τ = Iα is the workhorse. Know its domain: rigid body, fixed axis, constant I. Outside that, return to τ = dL/dt.

One more practical case: starting torque versus running torque. Many loads demand far more torque to break free from rest than to keep turning, because static friction exceeds kinetic friction and because a loaded conveyor, a cold gearbox with thick oil, or a compressor starting against pressure all resist the first movement hardest. A motor sized only for running torque may stall at switch-on, drawing locked-rotor current and overheating. Engineers therefore check two points on the torque-speed curve: breakaway at ω = 0 and operating point at full speed. The τ = Iα calculation covers the acceleration between them, but the endpoints decide whether the machine starts at all. When a machine hums and does not turn, this distinction is usually the diagnosis.

## Exercises — calculation

1. A wheel I = 0.60 kg·m² needs α = 15 rad/s². What net torque is required?
2. Net torque 12 N·m acts on I = 0.40 kg·m² from rest. Find α and ω after 3.0 s.
3. A disc M = 4.0 kg, R = 0.25 m is spun up from rest to 60 rad/s in 4.0 s by a constant torque. Find I, α, and the torque.
4. A 3.0 kg mass hangs from a rope on a drum of I = 0.10 kg·m², R = 0.10 m. Find the mass's acceleration and rope tension.
5. A door M = 18 kg, width 0.90 m, hinges at one edge. A closer applies constant torque 9.0 N·m. Find α, treating the door as a rod about its end. Ignore friction.
6. Find the small-oscillation period of a uniform rod L = 0.60 m pivoted about one end.
7. A torsional pendulum has I = 0.020 kg·m² and period 1.5 s. Find κ.
8. A motor must spin a load I = 2.5 kg·m² from rest to 180 rad/s in 6.0 s against a friction torque of 10 N·m. What motor torque is needed, assumed constant?

## Exercises — essay

1. Explain the analogy between F = ma and τ = Iα, and name two places where the analogy breaks or needs care.
2. In the hanging-mass-and-drum problem, why is rope tension less than the weight? Explain using both equations, not just "because it accelerates".
3. A designer wants a machine to spin up faster. List three distinct changes that achieve it, each tied to a symbol in τ = Iα, with one trade-off for each.

## Solutions

1. τ = Iα = 0.60 × 15 = 9.0 N·m.
2. α = 12/0.40 = 30 rad/s². ω = αt = 90 rad/s.
3. I = (1/2)(4.0)(0.0625) = 0.125 kg·m². α = 60/4.0 = 15 rad/s². τ = 0.125 × 15 ≈ 1.9 N·m.
4. T = Ia/R² = 0.10a/0.01 = 10a. Mass: 29.4 − T = 3.0a, so 29.4 = 13a, a ≈ 2.26 m/s², T ≈ 22.6 N. Less than mg = 29.4 N, as required.
5. I = (1/3)(18)(0.81) = 4.86 kg·m². α = 9.0/4.86 ≈ 1.85 rad/s². Slow, stately closing. Plausible.
6. T = 2π√(2L/(3g)) = 2π√(1.2/29.4) = 2π × 0.202 ≈ 1.27 s.
7. κ = I(2π/T)² = 0.020 × (4.19)² ≈ 0.35 N·m/rad.
8. α = 180/6.0 = 30 rad/s². Net torque needed Iα = 75 N·m, plus 10 N·m friction: motor torque 85 N·m.

## Summary

Net torque equals I times α for fixed-axis rotation. Coupled problems add constraint equations such as a = rα and a separate force equation for each translating mass. Physical and torsional pendulums oscillate with periods set by I, gravity or stiffness, and geometry. The general law behind all of it is τ = dL/dt.

**What you can now do:** set up and solve spin-up, drum-and-mass, and pendulum problems with signs and checks, and state the domain where τ = Iα applies.

**Forward:** Topic 5 adds energy accounting — rotational kinetic energy and work done by torque — completing the force/energy pair you already know from linear mechanics (mech-work-energy).
