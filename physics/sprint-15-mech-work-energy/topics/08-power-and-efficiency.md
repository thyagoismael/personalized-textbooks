# 8. Power and Efficiency

Two motors lift the same load to the same shelf. One takes a minute, the other five seconds. The work is identical; the motors are not. **Power** is the rate of doing work — how fast energy is transferred — and it, not energy, is what sizes motors, engines, wiring, and electricity bills' demand charges. **Efficiency** is the fraction of input power (or energy) that emerges as useful output. Together they close this sprint: work and energy say how much, power says how fast, efficiency says how much is wasted on the way.

## Definitions

Average power: P_avg = W/Δt, work over the time taken. Instantaneous power: P = dW/dt. Since dW = **F** · d**r**, dividing by dt gives

P = **F** · **v**,

force dotted with velocity — Topic 1's dot product again, now with velocity instead of displacement. Only the force component along the velocity transfers energy at that instant. Units: the watt, 1 W = 1 J/s. Also common: kilowatt (1000 W), horsepower (1 hp ≈ 746 W), and for energy billing the kilowatt-hour: 1 kWh = 1000 W × 3600 s = 3.6 × 10⁶ J = 3.6 MJ. A kWh is energy, not power, despite the name's look; confusing them is the standard billing error.

Human scale: a person sustains roughly 75–100 W of mechanical output (a strong cyclist a few hundred watts, briefly over 1000 W). A kettle is about 2000 W electrical. A small car engine peaks near 100 kW. Brazil's Itaipu plant is about 14 GW installed. These anchors make power estimates checkable: if your calculation says a hand-cranked hoist needs 5 kW, you have made an error, because no human supplies that.

## Worked example 1: hoist motor sizing

Lift 500 kg by 10 m in 20 s at constant speed. Useful work = mgh = 500 × 9.8 × 10 = 49,000 J. Useful power = 49,000/20 = 2450 W. If the motor-plus-gearbox efficiency is 70%, required input power = 2450/0.70 = 3500 W electrical. Energy drawn: 3500 W × 20 s = 70,000 J ≈ 0.019 kWh — trivial on a bill, but the wiring, breaker, and motor must handle 3.5 kW during the lift. Power sizes equipment; energy sizes bills. Keep the two quantities, and their units, rigorously separate in every calculation you do from now on. Check: 2450 W is about 3.3 hp useful, plausible for a small hoist; input 4.7 hp equivalent. A human at 100 W would need 490 s, over eight minutes, for the useful work alone — which is why hoists exist.

## Worked example 2: power at speed

A car cruising at 25 m/s (90 km/h) against combined drag and rolling resistance of 800 N needs P = F·v = 800 × 25 = 20,000 W = 20 kW at the wheels, continuously, just to maintain speed (ΔK = 0; engine work replaces friction losses, Topic 7). At 25% engine efficiency, fuel power is 80 kW; the other 60 kW leaves as exhaust and radiator heat. Double the speed and drag force roughly quadruples (drag ∝ v²), so required power grows roughly as v³ — eightfold. That cubic is the deep reason high speed is expensive, and why reducing drag coefficient pays so well in vehicle design.

## Efficiency

Efficiency e = useful output / total input, for energy or for power over the same interval; e is between 0 and 1 for any real converter (heat pumps, which move heat rather than convert work, quote a coefficient of performance above 1 — a different quantity, not a violation). Losses become thermal energy: friction, electrical resistance (I²R heating), turbulence, sound. Efficiencies in series multiply: motor 0.90 driving gearbox 0.80 gives overall 0.72, not 0.85. Chains of conversion are taxed at every link, which is why direct mechanical drive often beats clever multi-stage schemes, and why a power station at 40% feeding a motor at 90% delivers 36% of fuel energy as shaft work before transmission losses.

Efficiency also depends on operating point: motors, engines, and pumps have a best-efficiency load and speed, and run poorly far from it. Sizing equipment near its efficient point — not merely big enough — is core engineering judgement. Nameplate power is a maximum, not a recommendation.

> **Misconception:** "A more powerful motor uses more energy to do the same job." Not necessarily. Power is rate; energy is power × time. A 3.5 kW hoist lifting for 20 s and a 0.35 kW hoist lifting for 200 s use the same energy if efficiencies match. The powerful motor finishes sooner and may even use less energy if its efficiency at that load is better. What a bigger motor does demand is bigger supply capacity — cables, breakers, demand charges. Confusing kW with kWh leads to both wrong bills and wrong equipment.

## Energy accounting over time

Power integrated over time is energy: W = ∫P dt, the area under a power-versus-time graph, exactly parallel to Topic 2's area under force-versus-position. A household's daily consumption is that area; a solar panel's output curve integrated gives daily kWh. Whenever a graph's axes are power and time, or force and distance, the area is an energy. This single pattern — area equals accumulated transfer — underlies half of applied physics.

## Power, torque, and rotating machinery

Rotating shafts transmit power as P = τω, torque times angular velocity, the rotational twin of P = **F** · **v**. A motor's nameplate pairs a power with a speed, implying its torque: 3.5 kW at 1500 revolutions per minute (ω ≈ 157 rad/s) means torque near 22 N·m. Gearboxes trade torque against speed at nearly constant power, minus their efficiency loss — the rotational version of the ramp's force-for-distance trade in Topic 4. This is why a vehicle needs gears: the engine delivers useful power only in a band of speeds, and gearing matches wheel speed to that band while multiplying torque for climbing. Electric motors, with high torque from standstill, need fewer gears. Whenever a specification gives power without speed, or torque without speed, it is incomplete; P = τω is the check that exposes it. Rotation itself is a later sprint (mech-rotation); the power relation is worth fixing now because nameplates everywhere assume it.

## Exercises

1. 600 J of work done in 3 s. Average power?
2. A 500 N force acts along the velocity of an object moving at 12 m/s. Instantaneous power?
3. Lift an 80 kg person 5 m in 10 s at constant speed. Useful power?
4. A motor draws 2.0 kW electrical at 75% efficiency. Output power, and useful work in 60 s?
5. How many joules in 1 kWh? A 100 W bulb running 10 h uses how many kWh?
6. A pump lifts 1000 kg of water per minute by 10 m. Useful power? (Ignore kinetic energy of outflow.)
7. A car needs 800 N against resistance at 25 m/s. Wheel power? Fuel power at 25% efficiency?
8. A system chains a 90%-efficient motor, 80%-efficient gearbox, and 95%-efficient belt. Overall efficiency? Input needed for 684 W output?

## Solutions

1. P = 600/3 = 200 W.
2. P = F·v = 500 × 12 = 6000 W = 6 kW.
3. W = mgh = 80 × 9.8 × 5 = 3920 J; P = 3920/10 = 392 W. (Well above sustainable human output — it is a lift, not stairs.)
4. Output = 0.75 × 2000 = 1500 W. Work in 60 s = 1500 × 60 = 90,000 J = 90 kJ.
5. 1 kWh = 3.6 × 10⁶ J. Bulb: 0.1 kW × 10 h = 1 kWh.
6. Per minute, work = mgh = 1000 × 9.8 × 10 = 98,000 J; P = 98,000/60 ≈ 1633 W ≈ 1.6 kW useful, before efficiency losses.
7. P_wheels = 800 × 25 = 20 kW. Fuel power = 20/0.25 = 80 kW.
8. e = 0.90 × 0.80 × 0.95 = 0.684. Input = 684/0.684 = 1000 W. (The numbers were chosen to land cleanly; check by multiplying back.)

## Essay prompts

1. Explain kW versus kWh to a shopkeeper reading his electricity bill, using a hoist or a freezer as the example. Which one does he pay for, and which one can trip his breaker?
2. Required power against air drag grows roughly as v³. Explain the chain (drag force, then P = F·v) and one design or policy consequence.
3. Efficiencies in series multiply. Give a real chain of at least three conversions between a fuel or the grid and useful work, estimate each efficiency, and state where the largest loss sits and whether it is avoidable in principle.

## Summary

Power is the rate of energy transfer: P_avg = W/Δt, instantaneous P = **F** · **v**, measured in watts; 1 kWh = 3.6 MJ of energy. Efficiency is useful output over input, between 0 and 1, multiplying in series, with losses becoming thermal energy. Power sizes equipment; energy sizes bills. Keep the two quantities, and their units, rigorously separate in every calculation you do from now on.

What you can now do: compute average and instantaneous power, size a motor for a lift or a cruise, convert between kW, hp, and kWh, and chain efficiencies.

Forward link: momentum and collisions (mech-momentum-collisions) is the next sprint; power returns in circuits (P = VI) and thermodynamics.
