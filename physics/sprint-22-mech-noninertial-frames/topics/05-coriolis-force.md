# 5. Coriolis Force

Slide a puck across a rotating turntable, aiming at a mark on the far side. The puck curves sideways in the turntable frame and misses, although on a frictionless surface no horizontal real force acts on it. That sideways deflection, present only when the object moves in the rotating frame, is the **Coriolis force**. It is small on Earth for a thrown ball and decisive for hurricanes, ocean currents, and long-range ballistics. The difference is scale: time of flight and distance travelled.

## Definition and direction

From Topic 3, the Coriolis term is

$$F_Cor = −2m Ω × v'$$

where **v'** is velocity measured in the rotating frame. Magnitude: 2mΩv' sin of the angle between **Ω** and **v'**. Direction: perpendicular to both, given by the cross product with its minus sign. Three immediate consequences. First, no motion in S', no Coriolis force; a parked car feels centrifugal only. Second, motion parallel to **Ω** gives no Coriolis force; dropping a stone at the pole, **v'** parallel to **Ω**, no sideways deflection from this term. Third, Coriolis force is always perpendicular to **v'**, so it does no work in the rotating frame: it changes direction of motion in S', never speed in S'. Like a magnetic force q**v** × **B**, to which it is mathematically similar, it steers without energising.

Direction rule for Earth: in the northern hemisphere, moving objects deflect to the **right** of their velocity; in the southern hemisphere, to the **left**. Verify once with vectors rather than trusting memory. At a northern mid-latitude, **Ω** has an upward component. Object moving north, **v'** north: **Ω**_up × **v'**_north points west (up cross north = west, by right-hand rule with east-north-up axes: x cross y = z, so z cross y = −x). Then −2m times that points east: right of northward motion. Correct. In the southern hemisphere the upward component of **Ω** is negative, and the deflection flips to the left. A town at 6.4° south, is southern hemisphere but close to the equator, so horizontal deflection of horizontal motion is weak there; the numbers below show how weak.

## The Coriolis parameter f

For horizontal motion on Earth, only the vertical component of **Ω** deflects horizontally. Define the **Coriolis parameter**

$$f = 2Ω sin φ$$

with φ latitude, positive north. Horizontal Coriolis acceleration magnitude is |f| times horizontal speed, directed right (north) or left (south) of motion. Values: at φ = 45°, f = 2 × 7.292×10⁻⁵ × 0.707 ≈ 1.03×10⁻⁴ s⁻¹. At φ = 30°, f ≈ 7.29×10⁻⁵ s⁻¹. At At φ = −6.4°, f ≈ −1.63×10⁻⁵ s⁻¹. At the equator, f = 0: no horizontal deflection of horizontal motion, which is why hurricanes do not form within about 5° of the equator — the rotation needed to organise them is absent. The timescale 1/|f| tells you when Coriolis matters: at 45°, about 9700 s, near 2.7 hours. Motions lasting much less than that barely deflect; motions lasting comparable or longer are dominated by it. A thrown ball flies 2 s. A weather system lives days. That ratio, not any mystery, separates the regimes. The dimensionless version is the **Rossby number**, Ro = U/(|f|L) for speed U and length scale L: Ro much larger than 1 means Coriolis negligible, Ro near or below 1 means it rules.

## Worked example 1: deflection of a projectile

A shell is fired north at 500 m/s at latitude 45° N, flight time 40 s. Horizontal Coriolis acceleration = f × v = 1.03×10⁻⁴ × 500 ≈ 0.0515 m/s² eastward (right of north). Treating it as constant for an estimate, sideways displacement = (1/2) a t² = 0.5 × 0.0515 × 1600 ≈ 41 m. That is a miss by tens of metres, and naval gunnery historically corrected for it; the famous Falklands anecdote, guns calibrated in the northern hemisphere shooting consistently to one side in the southern, is this term with sign flipped. Check the regime: flight 40 s against 1/f near 9700 s, ratio small, so constant-acceleration estimate is fine and deflection is a correction, not a restructuring of the trajectory.

Now the same estimate for a ball thrown at 20 m/s at latitude 6.4° S, flight 2 s: a = |f| v = 1.63×10⁻⁵ × 20 ≈ 3.3×10⁻⁴ m/s²; displacement = 0.5 × 3.3×10⁻⁴ × 4 ≈ 6.5×10⁻⁴ m, under a millimetre. Coriolis does not affect your throwing, your football, or your workshop. Anyone blaming it at that scale is wrong by orders of magnitude, and now you can prove it.

## Worked example 2: eastward and westward motion changes weight

The horizontal component of **Ω** couples horizontal motion to vertical Coriolis acceleration: the **Eötvös effect**. Moving east at speed u at latitude φ reduces apparent gravity by about 2Ωu cos φ (plus a u²/R term). At the equator, an aircraft flying east at 250 m/s: reduction = 2 × 7.292×10⁻⁵ × 250 ≈ 0.0365 m/s², about 0.37% of g; flying west increases apparent gravity by the same. Precision gravimeters on ships and aircraft correct for this; uncorrected, a survey line flown east and back west would show a false gravity difference of 0.073 m/s², enormous by geophysics standards. In inertial terms: eastward flight increases the required centripetal acceleration toward Earth's axis, so less of gravity is left to press you into the seat. Same event, two frames.

A related classic: a stone dropped from height h deflects east, because as it falls it keeps the eastward inertial velocity of the release point, which is larger than the ground speed below... precisely, in the Earth frame the Coriolis term from downward **v'** with the horizontal component of **Ω** gives eastward acceleration 2Ω cos φ × v_down. For h = 100 m at the equator: fall time 4.52 s, integrating gives eastward deflection near (1/3)Ω cos φ × g t³ ≈ (1/3)(7.292×10⁻⁵)(9.81)(92) ≈ 0.022 m. Two centimetres, measured in the 19th century in mine shafts. Small, real, and a clean test of Earth's rotation that needs no astronomy.

> **Misconception:** "Water draining in a sink swirls clockwise in the southern hemisphere and counterclockwise in the northern, proving Coriolis." At sink scale this is false in practice. Drainage lasts seconds over tens of centimetres; Rossby number is huge; the swirl direction is set by basin shape, residual motion from filling, and how the plug is pulled. Careful laboratory experiments with large, still tanks left to settle for a day do show the Coriolis direction, which proves the opposite point: you must engineer away every larger effect before the tiny term appears. Hurricanes swirl by Coriolis because they are hundreds of kilometres wide and live for days. Scale decides.

## Coriolis in rotating machinery

On a turntable at Ω = 1 rad/s, a puck sliding at 1 m/s feels Coriolis acceleration 2Ωv' = 2 m/s², plainly visible. In engineering, Coriolis appears wherever fluid moves in rotating passages: centrifugal pump and turbine impellers, where relative flow velocity in the rotating frame is deflected and blade shapes are designed around it; and in **Coriolis mass flow meters**, which deliberately vibrate a tube and measure the twist produced by Coriolis force on the flowing fluid, giving mass flow rate directly. The same term that organises hurricanes is a precision instrument when Ω and geometry are controlled. That is the pattern of this whole sprint: fictitious forces are small on Earth and large in machines, and the formula does not care which.

## Exercises

1. Compute f at latitudes 0°, 6.4° S, 30° N, 45° N, and 90° N. Give 1/|f| in hours where defined.
2. A puck slides at 0.80 m/s on a turntable rotating at Ω = 1.5 rad/s, moving radially outward in S'. Compute Coriolis acceleration magnitude and direction relative to rotation. What real force would be needed to keep it moving radially in S'?
3. An aircraft flies north at 200 m/s at latitude 30° N for one hour, pilot holding heading by compass but not correcting for Coriolis drift of the air mass... simplify: compute Coriolis acceleration and the sideways displacement if uncorrected for 3600 s with constant acceleration. Comment on whether constant acceleration is a good model over an hour.
4. Estimate Coriolis deflection of a bullet fired east at 800 m/s at latitude 45° N, flight time 1.2 s, considering horizontal deflection. Also state the vertical Eötvös change in apparent gravity during flight.
5. A river flows south at 1.0 m/s at latitude 45° N. Which bank does Coriolis press water against, and with what acceleration? Compare with g and comment on claims about riverbank erosion.
6. Compute Rossby number for: (a) a sink, U = 0.1 m/s, L = 0.3 m, f = 1×10⁻⁴ s⁻¹; (b) a hurricane, U = 30 m/s, L = 3×10⁵ m, f = 5×10⁻⁵ s⁻¹; (c) a thrown ball, U = 20 m/s, L = 40 m, f = 1.6×10⁻⁵ s⁻¹. Interpret each.
7. A stone is dropped from 50 m at latitude 45°. Estimate eastward deflection using (1/3)Ω cos φ g t³ with t from free fall. Repeat at the equator and at the pole, and explain the pole result with vectors.
8. Show that Coriolis force does no work in the rotating frame, and reconcile with the merry-go-round ball of Topic 3, whose speed in S' stays 6.0 m/s while its direction changes. Where does the ball's inertial-frame energy come from, given no real horizontal force acts?

## Solutions

1. f = 2Ω sin φ, 2Ω = 1.458×10⁻⁴ s⁻¹. Equator: 0. Latitude 6.4° S: f ≈ −1.63×10⁻⁵ s⁻¹, 1/|f| ≈ 17 hours. 30° N: 7.29×10⁻⁵ s⁻¹, 3.8 h. 45° N: 1.03×10⁻⁴ s⁻¹, 2.7 h. Pole: 1.458×10⁻⁴ s⁻¹, 1.9 h.
2. a_Cor = 2Ωv' = 2 × 1.5 × 0.80 = 2.4 m/s², directed backward, opposite rotation, for outward motion with Ω upward: −2**Ω** × **v'**_outward points tangentially backward. To keep radial motion in S', a real sideways force m × 2.4 m/s² forward is needed, e.g. a groove wall; in S that force supplies the increasing tangential velocity as radius grows.
3. a = f v = 7.29×10⁻⁵ × 200 ≈ 0.0146 m/s² eastward. Displacement estimate (1/2) a t² = 0.5 × 0.0146 × (3600)² ≈ 94,600 m. That is not credible as a literal prediction: over an hour the velocity direction, latitude, and f change, the pilot and autopilot correct heading continuously, and air moves with the system. The estimate's value is showing Coriolis is not negligible at aviation timescales without correction; navigation systems include it exactly rather than as constant acceleration.
4. Horizontal deflection: eastward motion at 45° N deflects right, i.e. southward, a = f v = 1.03×10⁻⁴ × 800 ≈ 0.0824 m/s²; displacement = 0.5 × 0.0824 × 1.44 ≈ 0.059 m, about 6 cm. Vertical: Eötvös reduction 2Ωu cos φ = 2 × 7.292×10⁻⁵ × 800 × 0.707 ≈ 0.0825 m/s² less apparent gravity, slightly flatter trajectory. Long-range shooting corrections include both.
5. Southward flow in northern hemisphere deflects right of motion: right of south is west, so water presses against the west bank. Acceleration = f v = 1.03×10⁻⁴ × 1.0 ≈ 1.0×10⁻⁴ m/s², one hundred-thousandth of g. The resulting surface tilt across a 100 m river is about a × width / g ≈ 10⁻⁶ m. Claims that Coriolis decides which bank erodes are not supported at this size; geology and flow geometry dominate.
6. (a) Ro = 0.1/(1×10⁻⁴ × 0.3) ≈ 3300, Coriolis irrelevant. (b) Ro = 30/(5×10⁻⁵ × 3×10⁵) = 30/15 = 2.0, order unity: Coriolis is a leading effect, consistent with organised rotation. (c) Ro = 20/(1.6×10⁻⁵ × 40) ≈ 31,000, irrelevant. Rossby number sorts the regimes in one division.
7. t = √(2h/g) = √(100/9.81) ≈ 3.19 s. Deflection = (1/3)(7.292×10⁻⁵)(cos 45°)(9.81)(3.19)³ ≈ (1/3)(7.292×10⁻⁵)(0.707)(9.81)(32.5) ≈ 0.0055 m, 5.5 mm east. Equator: cos φ = 1, deflection ≈ 7.8 mm. Pole: cos 90° = 0, no eastward deflection; vectors: at the pole **Ω** is vertical, **v'** downward is parallel to **Ω**, cross product zero. Consistent.
8. Power = **F**_Cor · **v'** = −2m(**Ω** × **v'**) · **v'** = 0, since **Ω** × **v'** is perpendicular to **v'**. So speed in S' is unchanged by Coriolis; only direction rotates, as with the ball. In S, no real horizontal force acts, so inertial kinetic energy is constant too; the ball's inertial speed is constant, and what changes between frames is the split of velocity into **v'** plus **Ω** × **r**, not total energy. No energy is created in either frame.

## Essay prompts

1. Explain why hurricanes rotate counterclockwise in the northern hemisphere and clockwise in the southern, and why they do not form at the equator, using f and the direction rule. What supplies the energy, if Coriolis does no work?
2. The sink-drain claim is a scale error. Explain Rossby number to a shopkeeper and use it to sort sink, river, and hurricane into regimes.
3. Coriolis force resembles magnetic force on a moving charge. Compare the two: direction rules, work done, what plays the role of charge and field, and one place the analogy breaks.

## Summary

Coriolis force −2m**Ω** × **v'** acts only on motion within the rotating frame, perpendicular to **v'**, doing no work in that frame. On Earth its horizontal strength is set by f = 2Ω sin φ: negligible for balls and sinks, decisive for weather and oceans, a correction for ballistics and navigation. Rightward deflection in the northern hemisphere, leftward in the southern, vanishing at the equator for horizontal motion.

What you can now do: compute f and deflections, use Rossby number to decide whether Coriolis matters before calculating, and explain hurricane rotation and the Eötvös effect with signs correct.

Forward link: Topic 6 completes the trio with the Euler force for changing rotation; Topic 8 uses f and geostrophic balance for weather and ocean currents (mech-noninertial-frames applied to Earth systems).
