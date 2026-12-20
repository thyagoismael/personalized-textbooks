# 7. Rolling motion: translation and rotation together

A wheel rolling down a road does two things at once: its centre moves forward, and it spins. Neither alone describes it. Rolling is the marriage of the linear mechanics you already know with this sprint's rotation, joined by one constraint. Get rolling right and you understand vehicles, ball bearings, yo-yos, and why a hoop loses a downhill race to a solid sphere of the same mass.

## 7.1 The no-slip condition: v_cm = Rω

**Rolling without slipping** means the contact point is instantaneously at rest relative to the ground. The centre moves at v_cm; rotation gives the contact point a backward tangential speed Rω relative to the centre. For these to cancel, v_cm = Rω. Differentiating, a_cm = Rα. This constraint is the hinge of every rolling problem. It holds when static friction is sufficient to prevent sliding; it fails on ice, during burnouts, and in locked-wheel skids, which is precisely when control is lost.

Velocity of any point is centre velocity plus rotational velocity. The top of a rolling wheel moves at v_cm + Rω = 2v_cm, twice the car's speed. The contact point moves at zero. Points in between trace cycloid curves. This is why the top of a tyre wears air faster and why a stone stuck in the tread flings off so violently at the top of its arc.

Worked check. A bicycle wheel R = 0.35 m, bike at 7.0 m/s. ω = v/R = 20 rad/s, about 190 rpm. Top of wheel: 14 m/s. Contact point: 0. A speedometer counting wheel revolutions uses exactly v = Rω, which is why fitting different tyre sizes corrupts its reading: R changed, calibration did not.

> **Misconception:** "Friction opposes motion, so friction on a rolling wheel points backward and slows it." Static friction opposes slipping at the contact, not motion of the centre. For a driven wheel it points forward — it is what pushes the car. For a wheel rolling down a slope it points up the slope, providing the torque that spins the wheel up. Direction must be derived, never assumed.

## 7.2 Energy of rolling

Total kinetic energy splits: K = (1/2)Mv_cm² + (1/2)I_cmω². With ω = v_cm/R and I_cm = cMR², where c is the shape coefficient from Topic 3 (hoop 1, disc 1/2, solid sphere 2/5), this becomes K = (1/2)Mv²(1 + c). The factor (1 + c) is the tax rotation levies on motion. A hoop pays double: half its energy is rotational. A solid sphere pays 1.4 times the translational-only value.

Rolling down a height h from rest, energy conservation gives Mg h = (1/2)Mv²(1 + c), so v = √(2gh/(1 + c)). Mass and radius cancel; only shape matters. Solid sphere: v = √(2gh/1.4) ≈ 1.20√(gh). Disc: √(2gh/1.5) ≈ 1.15√(gh). Hoop: √(gh). Sliding block without friction: √(2gh) ≈ 1.41√(gh), fastest of all, because it pays no rotation tax.

Worked check. All roll down h = 1.4 m. Sphere: v = √(2 × 9.8 × 1.4/1.4) = √19.6 ≈ 4.43 m/s. Hoop: v = √(9.8 × 1.4) ≈ 3.70 m/s. The sphere wins by about 20% in speed. Note static friction did no work in the ideal model — the contact point does not move, so no energy is dissipated — yet without friction there would be no torque and no rolling. Friction enables the energy split without consuming energy. That sentence confuses many students; sit with it until it does not.

## 7.3 Dynamics on an incline

Force and torque equations for a body rolling down slope angle θ: along the slope, Mg sin θ − f = Ma_cm, where f is static friction up the slope. About the centre, friction provides the torque: fR = I_cmα = I_cm(a_cm/R). Solving, a_cm = g sin θ/(1 + c). Sphere: a = (5/7)g sin θ ≈ 0.71g sin θ. Hoop: a = (1/2)g sin θ. Friction magnitude f = (c/(1 + c))Mg sin θ, and the no-slip condition requires enough static friction: μ_s ≥ (c/(1 + c))tan θ. Steep slope, smooth surface, hoop shape: the combination that breaks rolling into sliding.

Worked check. A solid sphere rolls down a 30° slope. a = (5/7)(9.8)(0.50) = 3.5 m/s². Required μ_s ≥ (2/7)tan 30° ≈ 0.286 × 0.577 ≈ 0.165. Ordinary surfaces provide that easily; ice at μ_s near 0.05 would not, and the sphere would slide and spin rather than roll cleanly.

An alternative method takes torques about the instantaneous contact point, where friction and normal force have no lever arm. Then Mg sin θ × R = I_contact α, with I_contact = I_cm + MR² by parallel axis. Same answer, fewer equations. Choosing the torque point cleverly is a transferable skill: eliminate unknown forces by putting the pivot where they act.

## 7.4 Rolling resistance and real wheels

Ideal rolling never stops. Real wheels slow because the tyre and surface deform: the contact patch flattens, the normal force shifts forward of the centre, and its torque opposes rotation. This **rolling resistance** is small for hard wheels on hard surfaces — steel train wheels are famously efficient, which is a large part of why railways move freight cheaply — and large for soft tyres on sand. Underinflated tyres flex more, waste more energy as heat, and can overheat to failure at highway speed. Bearing friction adds a further small torque. The ideal model gives the skeleton; these effects are the corrections an engineer budgets for.

A yo-yo is rolling's vertical cousin: it unwinds under gravity with a = g/(1 + c') set by string radius versus body I, then rewinds as rotation converts back. The same equations, with the string playing the role of the ground.

A useful extension is the driven and braked wheel. When a car accelerates, engine torque at the driven wheels tries to spin them faster than rolling allows; static friction at the contact patch points forward and pushes the car, limited by μ_s times the normal load on that axle. Weight transfer under acceleration loads the rear axle and unloads the front, which is why rear-wheel drive launches hard and front-wheel drive spins its tyres. Under braking, weight transfers forward, front brakes do most of the work, and brake proportioning valves exist to match braking torque to available grip at each axle. All of this is Topic 7 plus torque balance about the centre of mass, and it explains handling behaviour that drivers feel but rarely derive.

## Exercises — calculation

1. A wheel R = 0.30 m rolls at v_cm = 12 m/s. Find ω, top-point speed, and contact-point speed.
2. A hoop and a solid sphere roll from rest down h = 2.0 m. Find each final speed.
3. A disc rolls down a 20° incline. Find a_cm and the minimum μ_s for no slipping. (c = 1/2.)
4. A solid cylinder M = 6.0 kg, R = 0.20 m rolls at v_cm = 4.0 m/s. Find total kinetic energy.
5. A ball (solid sphere) rolls up a slope at initial 5.0 m/s. How high does its centre rise before stopping, assuming no slipping and no losses?
6. A car tyre R = 0.32 m: at 100 km/h, find ω in rad/s and rpm. If the speedometer was calibrated for R = 0.30 m tyres, what speed does it display at true 100 km/h?
7. A hoop rolls down a 25° slope. Find a_cm and required μ_s.
8. A yo-yo: M = 0.10 kg, I_cm = 2.0 × 10⁻⁵ kg·m², axle radius 0.0050 m. Using a = g/(1 + I/(Mr²)), find its downward acceleration. Comment on the size.

## Exercises — essay

1. Static friction is essential for rolling yet does no work in the ideal model. Explain both halves carefully.
2. Why does a solid sphere beat a hoop down a ramp regardless of mass and radius? Explain using energy split, not memorised formulas.
3. Explain why trains are energy-efficient freight movers compared with trucks on soft tyres, using rolling resistance, and name one cost trains pay instead.

## Solutions

1. ω = 12/0.30 = 40 rad/s. Top: 24 m/s. Contact: 0.
2. Sphere: v = √(2 × 9.8 × 2.0/1.4) = √28 ≈ 5.29 m/s. Hoop: v = √(9.8 × 2.0) ≈ 4.43 m/s.
3. a = g sin 20°/1.5 = 9.8 × 0.342/1.5 ≈ 2.23 m/s². μ_s ≥ (1/3)tan 20° ≈ 0.121.
4. Translational: 0.5 × 6.0 × 16 = 48 J. Rotational: c = 1/2, so (1/2)Iω² = (1/2)cMv² = 24 J. Total 72 J.
5. K = (1/2)Mv²(1.4) = Mg h, so h = 0.7 × 25/9.8 ≈ 1.79 m. A sliding block would reach 1.28 m; rotation stores extra energy that also converts to height.
6. 100 km/h = 27.8 m/s. ω = 27.8/0.32 ≈ 86.8 rad/s ≈ 829 rpm. Speedometer assumes v = ω × 0.30 = 26.0 m/s ≈ 93.7 km/h. It under-reads.
7. a = (1/2)g sin 25° = 0.5 × 9.8 × 0.423 ≈ 2.07 m/s². μ_s ≥ (1/2)tan 25° ≈ 0.233.
8. I/(Mr²) = 2.0 × 10⁻⁵/(0.10 × 2.5 × 10⁻⁵) = 8.0. a = 9.8/9.0 ≈ 1.1 m/s². The yo-yo falls at about a ninth of g because most energy goes into spin; that slow, controllable fall is the toy working as designed.

## Summary

Rolling without slipping imposes v_cm = Rω and a_cm = Rα. Energy splits between translation and rotation with shape factor (1 + c); incline acceleration is g sin θ/(1 + c); static friction supplies torque, points where the physics requires, and dissipates nothing ideally. Real wheels add rolling resistance from deformation.

**What you can now do:** analyse rolling races, inclines, and wheel speeds; derive friction direction and minimum μ_s; explain speedometer error and rail efficiency.

**Forward:** Topic 8 treats L as a vector under perpendicular torque: gyroscopes and precession, the last piece of mech-rotation before gravitation.
