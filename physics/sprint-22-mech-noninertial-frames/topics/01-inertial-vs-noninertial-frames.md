# 1. Inertial vs Non-Inertial Frames

Stand in a bus in an equatorial town. The bus brakes hard and your body pitches forward, although nobody pushed you. Stand on a merry-go-round and you feel thrown outward, although the only horizontal real force on you, friction or a handrail, points inward. These are not illusions and they are not new forces of nature. They are what Newton's laws look like when you insist on describing motion from a platform that is itself accelerating. This sprint is the bookkeeping that makes that description exact, so that a rotating Earth, a centrifuge, a weather map, and a spacecraft rendezvous can all be calculated in the frame where the problem is easiest.

## What a reference frame is

A **reference frame** is a choice of origin, three axes, and a clock, used to assign positions and times to events. A position vector **r** has no meaning until you say: measured from where, along which axes, at what time. Two observers in different frames can disagree about velocity and acceleration while agreeing about the event itself. A passenger seated in a train has velocity zero in the train frame and 20 m/s in the ground frame. Both are correct; velocity is a relation between object and frame, not a property the object carries alone.

An **inertial frame** is a frame in which Newton's first law holds in its simple form: a body with no net real force moves at constant velocity, and a body with net real force **F** obeys **F** = m**a**. "Real force" means an interaction with another body: gravity, contact, friction, tension, electromagnetic force. Each real force has a source you can point to and an equal opposite force on that source.

A **non-inertial frame** is a frame that accelerates or rotates relative to an inertial frame. In it, **F** = m**a** with real forces alone fails. Free bodies appear to accelerate for no interaction. The repair, developed in this sprint, is to add **fictitious forces** (also called inertial forces or pseudo-forces): terms proportional to mass, determined entirely by the frame's motion, with no source body and no third-law partner. Add them, and Newton's second law works again in that frame.

## Which frames are inertial in practice?

No laboratory on Earth is perfectly inertial. Earth rotates once per sidereal day, orbits the Sun, and falls in the Galaxy's gravity. The useful question is never "is it inertial?" but "how large is the error if I treat it as inertial, for this measurement, over this time?" A frame fixed to a workshop bench: its acceleration due to Earth's rotation is at most Ω²R ≈ 0.034 m/s², about 0.35% of g. For sizing a shelf bracket that error is invisible. For a precision gravimeter, a long pendulum, a weather forecast, or an inertial navigation system integrating for hours, it is the whole problem.

A frame moving at constant velocity relative to an inertial frame is also inertial. This is **Galilean invariance**: mechanics has no experiment that detects uniform translation. The train at steady 20 m/s on a straight, smooth track is, for mechanical purposes, as good a laboratory as the station. Acceleration is detectable with a plumb line, a spring scale, or your stomach; constant velocity is not. That asymmetry is the physical content of the first law.

## The test: a free body and an accelerometer

Drop a ball in a sealed cabin. If it falls straight to the floor point below your hand, the cabin is not accelerating horizontally. If it lands displaced toward the rear wall, the cabin is accelerating forward, and the displacement measures the acceleration. An **accelerometer** is this test packaged: a small mass on springs whose deflection reports the acceleration of its housing relative to free fall. Note the subtlety: an accelerometer at rest on a table reads about 9.81 m/s² upward, not zero, because the table prevents free fall. One in a falling lift, or in orbit, reads near zero. Accelerometers measure **proper acceleration**, acceleration produced by real non-gravitational forces. This is why orbit feels like weightlessness while gravity there is still strong, a point from the gravitation sprint that returns in Topic 2.

## Worked example 1: how non-inertial is your bench?

Earth's angular speed is Ω = 2π / 86,164 s = 7.292×10⁻⁵ rad/s, using the sidereal day, the rotation period relative to distant stars. At the equator, a point fixed to Earth moves in a circle of radius R = 6.37×10⁶ m, so its centripetal acceleration is

$$a = Ω²R = (7.292×10⁻⁵)² × 6.37×10⁶ ≈ 0.0339 m/s²$$

Check the units: (rad/s)² × m = m/s², radians being dimensionless. Check the size another way: surface speed v = ΩR ≈ 465 m/s, and a = v²/R = 465² / 6.37×10⁶ ≈ 0.0339 m/s². Same. As a fraction of g: 0.0339/9.81 ≈ 0.0035. A bathroom scale at the equator therefore reads about 0.35% less than it would on a non-rotating Earth, before accounting for Earth's equatorial bulge, which adds a similar effect. Topic 7 does this properly.

## Worked example 2: the braking bus

A bus decelerates at 3.0 m/s². In the ground frame, a standing passenger who does not hold on keeps moving at the old speed while the bus slows under them; relative to the bus they accelerate forward at 3.0 m/s². Nothing pushed them. In the bus frame, to make **F** = m**a** work for that passenger, you must invent a forward force m × 3.0 m/s²: for 70 kg, 210 N, about the weight of a 21 kg mass. That invented force is fictitious: no body exerts it, and the passenger exerts no opposite force on anything. But it predicts exactly how hard you must hold the rail. Fictitious does not mean useless or unreal in effect; it means the term belongs to the frame, not to an interaction.

> **Misconception:** "Fictitious forces are fake, so a serious physicist never uses them." Wrong. They are exact terms in a change of coordinates. Weather forecasting, centrifuge design, and spacecraft rendezvous are done in rotating frames precisely because the fictitious terms there are easier to handle than the moving boundaries would be in an inertial frame. The error is not using them; the error is using them in an inertial frame, or forgetting one, or inventing a third-law partner for them.

## Choosing a frame is an engineering decision

You always have two honest options. Option one: work in an inertial frame, use real forces only, and accept that boundaries, axes, or the ground itself move in complicated ways. Option two: work in the frame attached to the machine or the planet, where boundaries are fixed, and pay with fictitious forces. A washing machine drum, a turbine rotor, and Earth's atmosphere are all easier in option two. A satellite orbit is easier in option one, in a frame centred on Earth but not rotating with it. The skill is choosing per problem and stating the choice. Most errors in this subject are frame errors: mixing a velocity from one frame with an acceleration from another in one equation.

A compact summary of the sprint ahead: an accelerating frame adds one fictitious force, −m**A**, where **A** is the frame's acceleration (Topic 2). A rotating frame adds three: centrifugal, Coriolis, and Euler (Topics 4–6), after the transformation rules of Topic 3. Earth combines them all at small magnitude and planetary scale (Topics 7–8).

## Exercises

1. A train moves at constant 25 m/s on a straight track. A passenger tosses a ball vertically at 4.0 m/s relative to the train. In the train frame and in the ground frame, what is the ball's velocity at release, and where does it land relative to the passenger? Neglect air.
2. A car accelerates forward at 2.5 m/s². What fictitious force acts on a 60 kg passenger in the car frame, in magnitude and direction? What real force must the seat exert to keep the passenger fixed in that frame?
3. Compute Earth's Ω from a 24.0 h day instead of the sidereal day, and the percentage error. Which one belongs in rotation formulas, and why?
4. An accelerometer in a lift reads 11.0 m/s² upward while the lift is moving. What is the lift's acceleration relative to the ground, and in which direction? What does it read in free fall?
5. At latitude 45°, the distance to Earth's rotation axis is R cos 45°. Compute the centripetal acceleration of a point fixed to Earth there, and its direction relative to local vertical.
6. A plumb line hangs in a truck accelerating at 1.5 m/s². What angle does it make with the vertical, and toward which side? Use g = 9.81 m/s².
7. A space station orbits at 400 km altitude where g ≈ 8.7 m/s². Explain with frames why an accelerometer aboard reads near zero, and name the frame in which the station is at rest and what fictitious force acts there.
8. A frame rotates once per minute. A point fixed in it at radius 2.0 m: compute its acceleration in an inertial frame. Is treating the frame as inertial acceptable for a measurement needing 1% of g accuracy?

## Solutions

1. Train frame: velocity 4.0 m/s vertical; lands back in the hand. Ground frame: velocity is 25 m/s horizontal plus 4.0 m/s vertical; the ball and passenger share the 25 m/s, so it still lands in the hand. Constant-velocity frames agree on the outcome.
2. Fictitious force = −m**A**: 60 × 2.5 = 150 N backward. The seat must exert 150 N forward (real) so the total in the car frame is zero and the passenger stays fixed. In the ground frame that same 150 N is what accelerates the passenger at 2.5 m/s².
3. Ω = 2π/86,400 = 7.272×10⁻⁵ rad/s, about 0.27% low. The sidereal day is correct: rotation is relative to inertial space, for which distant stars are the practical reference; the solar day includes Earth's orbital motion.
4. Reading = g + a_lift (upward positive) when accelerating upward. 11.0 = 9.81 + a, so a ≈ 1.2 m/s² upward. In free fall it reads zero: housing and proof mass fall together, springs undeflected.
5. Radius to axis = 6.37×10⁶ × 0.707 = 4.50×10⁶ m. a = Ω²r = (7.292×10⁻⁵)² × 4.50×10⁶ ≈ 0.0239 m/s², directed toward the axis, which at 45° is 45° from local vertical, tilted toward the pole-side horizontal. Its vertical component reduces effective g; its horizontal component tilts the plumb line slightly.
6. tan θ = a/g = 1.5/9.81 = 0.153, so θ ≈ 8.7°, bob displaced toward the rear, opposite the acceleration. The string aligns with effective gravity **g** − **A**.
7. In an inertial frame, station and accelerometer both fall toward Earth at 8.7 m/s² under gravity alone; no spring deflection, reading zero. In the station frame (rotating, in free fall), a fictitious force cancels gravity at the centre of mass; residual tidal terms remain across the station.
8. Ω = 2π/60 = 0.105 rad/s. a = Ω²r = 0.105² × 2.0 ≈ 0.022 m/s², which is 0.22% of g. Within a 1% tolerance, treating it as inertial is acceptable for that measurement; it would not be for 0.1% work. Acceptability is a tolerance statement, not a property of the frame.

## Essay prompts

1. Explain to a shopkeeper why he is thrown forward when a bus brakes, without saying any force pushed him forward, and then explain why the bus-frame fictitious force is still a legitimate calculation tool.
2. "Earth's surface is a non-inertial frame, so Newton's laws do not apply in a workshop." Attack or defend this claim with numbers: which workshop measurements would fail, and which would not notice?
3. Constant velocity cannot be detected by mechanical experiments inside a sealed cabin, but acceleration can. Why is that asymmetry important, and what would physics look like if uniform velocity were detectable?

## Summary

A frame is a choice of origin, axes, and clock. In inertial frames, real forces alone give **F** = m**a**; frames at constant relative velocity are equally inertial. Accelerating or rotating frames require fictitious forces: mass-proportional terms with no source body, which make the second law exact in that frame. Earth's surface is non-inertial at the 0.034 m/s² level, negligible for brackets, decisive for gravimeters, weather, and navigation.

What you can now do: state which frame an equation lives in, test whether treating a frame as inertial is within a stated tolerance, and compute the fictitious force in a simple accelerating vehicle.

Forward link: Topic 2 derives −m**A** properly and connects it to apparent weight in lifts and free fall; the rotating-frame machinery of Topics 3–6 is used later in rigid-body dynamics and orbital rendezvous (mech-rigid-body, mech-central-forces).
