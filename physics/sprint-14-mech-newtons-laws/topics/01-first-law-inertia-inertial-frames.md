# 1. Newton's First Law, Inertia, and Inertial Frames

A bus brakes hard. You lurch forward, even though nobody pushed you forward. A cup on the dashboard slides toward the windshield. From the sidewalk, the explanation is dull: the bus slowed down, you and the cup kept moving at the old speed until the seat belt, the dashboard, or friction slowed you too. Nothing threw you forward. Your velocity simply did not change on its own.

That dull explanation is the foundation of mechanics. Kinematics (the previous sprint) described motion: position, velocity, acceleration. Dynamics, starting here, explains why velocity changes. The answer will always be: a net force. If velocity is not changing, the net force is zero, however fast the motion is.

## Forces, in one paragraph

A **force** is a push or a pull exerted by one object on another. It is a vector: it has a magnitude, measured in newtons (N), and a direction. Gravity pulls a stone toward Earth. A rope pulls a bucket up. A floor pushes up on your feet. Friction drags backward on a sliding crate. The **net force** on an object, written F_net or ΣF, is the vector sum of all forces acting *on that object*. Forces the object exerts on other things do not enter its own sum. That distinction will matter constantly.

## The first law

**Newton's first law:** if the net force on an object is zero, its velocity is constant. Rest is just the special case of constant velocity equal to zero.

Read it in both directions. Zero net force implies no acceleration. Also, no acceleration implies zero net force, even if individual forces are large. A book resting on a table has gravity pulling down and the table pushing up; they cancel. A parachutist falling at constant speed (Topic 7) has gravity and air drag canceling. A truck cruising at a steady 80 km/h on a flat road has engine thrust balancing friction and drag. In each case forces exist; their sum is zero.

**Inertia** is the tendency of an object to keep its velocity unless a net force acts. It is not a force, and it is not stored motion. It is measured by **mass**, in kilograms. A loaded wheelbarrow is harder to start, harder to stop, and harder to turn than an empty one, because it has more mass. On the Moon, where gravity is weaker, the same wheelbarrow would weigh less but would be just as hard to accelerate sideways. Mass and weight are different quantities; Topic 5 separates them.

> **Misconception:** "Moving objects naturally slow down and stop, so motion needs a continuous force to maintain it." This was Aristotle's view, and everyday experience seems to support it: stop pedaling and the bicycle stops. But the bicycle stops because friction and air drag exert a backward net force, not because motion expires. Remove those forces — a puck on smooth ice, a spacecraft far from planets — and the motion continues at constant velocity with no engine at all. Force is needed to *change* velocity, not to *have* velocity.

## Inertial frames

Velocity is measured relative to a **reference frame**: a choice of origin, axes, and clock. A passenger is at rest relative to the bus and moving at 15 m/s relative to the sidewalk. Both descriptions are correct.

An **inertial frame** is one in which Newton's laws hold in their simple form: zero net force means constant velocity, with no extra invented forces. A frame moving at constant velocity relative to an inertial frame is also inertial. The sidewalk, the bus cruising steadily, and a train at constant speed are all (approximately) inertial, and physics done in any of them gives the same accelerations.

A braking bus is *not* an inertial frame. Inside it, you accelerate forward with no forward force on you, which violates the first law — unless you invent a fictitious "throwing force." That invention is a sign the frame is accelerating. The same happens in a turning car, where passengers feel flung outward, and on a merry-go-round. The clean fix is to analyze the motion from an inertial frame (the sidewalk) and let real forces do the work. Engineers sometimes deliberately work in accelerating frames and add fictitious forces on purpose — rotating machinery is one case — but in this sprint we stay in inertial frames unless stated otherwise.

Earth itself rotates and orbits, so a laboratory fixed to Earth is not perfectly inertial. For falling stones, crates, and vehicles, the error is tiny and we ignore it. For long-range artillery, weather systems, and Foucault pendulums, it is not ignorable. Knowing which approximation you are making is part of the physics.

## Worked example 1: the drifting probe

A space probe far from any planet moves at 12 km/s relative to the Sun, engines off. Where is it in one day, and what force keeps it moving?

No force keeps it moving; that is the point. With negligible net force, velocity stays 12 km/s. Distance = v t = 12,000 m/s × 86,400 s ≈ 1.04×10⁹ m, about a million kilometres. Check: units are m/s × s = m, correct. The size is large because a day is long and 12 km/s is fast; Earth itself travels about 2.6 million km per day around the Sun, so the order of magnitude is sane.

## Worked example 2: is the net force zero?

A crate slides across a floor, slowing from 6.0 m/s to 4.0 m/s in 2.0 s. A second crate is pushed across the same floor at a constant 3.0 m/s. Which has zero net force?

The first crate accelerates: a = (4.0 − 6.0)/2.0 = −1.0 m/s². Its velocity changes, so the net force is not zero; friction exceeds any push. The second crate has constant velocity, so its net force is zero: the push exactly balances friction. Note the trap: the second crate is being pushed and still has zero *net* force. Check the limiting case: if friction vanished, the first crate would not slow at all, and the second would need no push.

## Worked example 3: the turning car, two frames

A car turns left at constant speed. The passenger feels pressed against the right door. Explain from the sidewalk frame.

From the sidewalk, the passenger's velocity direction must rotate leftward; that change requires a net force toward the left (toward the center of the turn). The door and seat friction supply it, pushing the passenger left. The passenger's body, by inertia, tends to continue straight, so relative to the car it drifts right until the door stops that drift. There is no outward force on the passenger. The feeling of being flung out is the feeling of the door pushing in. Check: if the door vanished mid-turn, the passenger would move in a straight line tangent to the turn, not radially outward — exactly what inertia predicts.

## What the first law buys you

Before calculating anything, the first law is a diagnostic. If an object moves with constant velocity (including rest), write ΣF = 0 and use it as an equation. If it accelerates, the net force points in the direction of the acceleration — not necessarily in the direction of motion. A ball thrown upward moves up while its net force (gravity) points down; that is why it slows. Direction of velocity and direction of net force are independent facts, linked only through how velocity changes.

## Exercises

Calculation and reasoning exercises. Attempt each before reading the solutions.

1. A hockey puck slides on ice at 9.0 m/s and, 6.0 s later, at 7.5 m/s in the same direction. Find its average acceleration, state the direction of the net force, and name the likely force responsible.
2. A delivery van cruises in a straight line at a constant 20 m/s. The engine provides 900 N of forward thrust. Find the total backward force from friction and drag, and the net force.
3. A spacecraft moves at 7.5 km/s with engines off and negligible gravity. How far does it travel in 10 minutes? What net force acts on it?
4. Two identical pushes are applied, separately, to a 2 kg cart and a 10 kg cart on a frictionless track. The 2 kg cart accelerates at 3.0 m/s². Predict the acceleration of the 10 kg cart, using inertia reasoning (Topic 2 will formalize it).
5. A stone is thrown straight up. At the top of its flight its velocity is zero for an instant. Is the net force zero at that instant? What is its acceleration? Explain in one or two sentences.
6. A passenger in a car accelerating forward feels pressed into the seat. From the roadside frame, what real force accelerates the passenger forward, and why does it feel like a backward push?
7. An elevator rises at a constant 2.0 m/s carrying a 60 kg person. Is the net force on the person zero? Compare the upward force from the floor with the person's weight (use g = 9.8 m/s²).
8. A 0.50 kg ball rolls in a circle at constant speed, held by a string. Its speed never changes. Is its velocity constant? Is the net force zero? If the string breaks, describe the path.

## Solutions

1. a = (7.5 − 9.0)/6.0 = −0.25 m/s². The net force points opposite the motion; it is kinetic friction (plus a little air drag). Check: small deceleration, as expected on ice.
2. Constant velocity means ΣF = 0, so backward forces total 900 N. The net force is zero, not 900 N. Check: if thrust exceeded drag, the van would speed up.
3. Distance = 7,500 m/s × 600 s = 4.5×10⁶ m = 4,500 km. Net force is (approximately) zero; no engine is needed to maintain velocity.
4. Same force, five times the mass, so one fifth the acceleration: 0.60 m/s². Mass measures resistance to acceleration.
5. No. Gravity still acts, so the net force is downward and a = 9.8 m/s² downward, even at the instant v = 0. Zero velocity is not zero acceleration; the velocity is changing from upward to downward through zero.
6. The seat back pushes the passenger forward; that push is the net force causing the forward acceleration. It feels like being pressed back because the seat must push hard on the body to change its velocity; in the car's accelerating frame one would invent a backward fictitious force, which is the sign that frame is non-inertial.
7. Yes, constant velocity means zero net force. Weight = mg = 60 × 9.8 = 588 N downward, so the floor pushes up with 588 N. Equal, not greater, despite the upward motion.
8. Speed is constant but velocity is not, because direction changes. So acceleration is nonzero (toward the center) and the net force is nonzero, supplied by the string tension. If the string breaks, the ball flies off along the tangent, in a straight line, keeping the velocity it had at release.

## Essay prompts

1. Explain to a shopkeeper, without equations, why a loaded cart is hard to start and hard to stop, and why both difficulties are the same property. Then say what would change if the shop were on the Moon.
2. "If I stop pushing, it stops, so Aristotle was right for everyday life." Attack or defend this claim. Where exactly does everyday experience mislead, and what experiment separates the two views?
3. A friend says the outward fling in a turning car proves there is an outward force. Give the inertial-frame explanation, and describe an observation (string breaking, door opening, a loose object on the dashboard) that decides between the two accounts.

## Summary

Zero net force means constant velocity; constant velocity means zero net force. Inertia, measured by mass, is resistance to changes in velocity, not a force. Newton's laws in simple form hold in inertial frames; accelerating frames require fictitious forces and are best avoided in this sprint. Velocity direction and net-force direction are separate facts.

**What you can now do:** decide from a motion description whether the net force is zero; give its direction when it is not; explain lurching, drifting, and flinging without inventing forces; state what mass measures.

**Forward link:** Topic 2 makes the link quantitative: ΣF = ma. The first law is then the special case ΣF = 0, and every later topic — friction, tension, drag, connected bodies — is bookkeeping of what goes into ΣF. Used later in mech-work-energy and mech-momentum-collisions.
