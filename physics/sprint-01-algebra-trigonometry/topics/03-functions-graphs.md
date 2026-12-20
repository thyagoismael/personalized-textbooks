# 3. Functions and graphs

A taxi fare depends on distance: R$6 plus R$2.50 per kilometre. Give me a distance and I give you exactly one fare. That dependence — one output for each input — is a function, and it is the central object of physics. Position is a function of time. Current is a function of voltage. Pressure is a function of temperature and volume. When physicists say "how does X depend on Y", they are asking for a function, and its graph is often the fastest way to see the answer.

## 3.1 What a function is

A **function** is a rule that assigns to each input exactly one output. We write f(x), read "f of x": the output of function f when the input is x. The set of allowed inputs is the **domain**. The set of outputs produced is the **range**.

The taxi fare: f(d) = 6 + 2.50 d, where d is distance in km and f(d) is fare in reais. f(0) = 6, the fixed charge. f(10) = 31. Each distance gives one fare. If a rule gave two fares for the same distance, it would not be a function, and it would not be a usable fare table either.

Notation trap: f(x) does not mean f times x. It means "the output of f at x". The parentheses mark application of a rule, not multiplication.

> **Misconception:** "f(x) is f multiplied by x, so f(2) and 2f are the same kind of thing." No. f is not a number. It is a machine. f(2) is what comes out when 2 goes in.

## 3.2 Graphs: the function made visible

The **graph** of f is the set of points (x, f(x)) plotted with input horizontal, output vertical. A graph answers questions at a glance: Is the output growing? Faster or slower over time? Where does it cross zero? Where is it largest?

Reading a graph is a skill with a procedure. Pick an input, go up to the curve, then across to the output axis. Pick an output, go across to the curve, then down. Slope and intercepts, defined next, extract numbers from the picture.

A vertical line test follows from the definition: if a vertical line crosses a curve twice, that input has two outputs, so the curve is not the graph of a function of x. A circle fails this test. That is why a circle is written x² + y² = r², a relation, not y as a function of x — each x (except the extremes) gives two y values, top and bottom.

## 3.3 Linear functions and slope

A **linear function** has the form f(x) = m x + b. Its graph is a straight line. The number b is the **intercept**: the output at x = 0, where the line crosses the vertical axis. The number m is the **slope**: how much the output changes per unit increase of input.

$$ m = (change in output) / (change in input) = Δy / Δx $$

The symbol Δ (delta) means "change in": Δy = y₂ − y₁. Slope carries units: output unit divided by input unit. For the taxi, m = 2.50 R$/km and b = R$6. The slope is the per-kilometre price. In a position-versus-time graph, slope is velocity. In a voltage-versus-current graph, slope is resistance. Slope is almost always the physically interesting quantity, because it is a rate or a proportionality constant.

Worked example. A tank contains 200 litres and drains at 3 litres per minute (Topic 2, exercise 8). V(t) = 200 − 3t. Intercept 200 litres: the starting volume. Slope −3 L/min: negative because volume decreases. The graph crosses zero at t ≈ 67 minutes: the tank is empty. Every feature of the line means something physical. Train yourself to read all three: intercept, slope, zero crossing.

Parallel lines have equal slopes. A steeper line has larger |m|. A horizontal line has slope 0: output does not depend on input. A vertical line is not a function at all.

## 3.4 Quadratic and other shapes you will meet

A **quadratic function**, f(x) = a x² + b x + c, graphs as a parabola: a U shape if a > 0, an upside-down U if a < 0. Its lowest or highest point is the **vertex**. Topic 8 solves quadratics properly. For now, recognise the shape: projectile height versus time is an upside-down parabola; kinetic energy versus speed is a U (only the right half, since speed here is non-negative).

Other shapes to recognise on sight:

| Form | Name | Behaviour | Physics example |
|---|---|---|---|
| f(x) = m x + b | linear | constant rate | position at constant velocity |
| f(x) = a x² | quadratic | grows faster and faster | distance in free fall vs time |
| f(x) = k/x | inverse | decays, steep near zero | pressure vs volume (fixed temperature) |
| f(x) = aˣ | exponential | multiplies by a constant each step | charging capacitor, population growth |
| f(x) = log x | logarithm | grows slower and slower | decibel scale, pH |
| f(x) = sin x | sine | oscillates between −1 and 1 | waves, alternating current |

Topic 4 covers exponentials and logarithms. Topics 5 and 6 cover sine and cosine. The table is a map: when a graph appears in physics, first name its family. The family tells you the behaviour before any calculation.

## 3.5 Proportionality: direct, inverse, square

**Directly proportional** means y = k x: double x, double y. The graph is a line through the origin. **Inversely proportional** means y = k/x: double x, halve y. **Proportional to the square** means y = k x²: double x, quadruple y — the scaling law from Topic 1.

These sentences are predictions. "Kinetic energy is proportional to the square of speed" predicts that a car at 60 km/h has four times the kinetic energy of the same car at 30 km/h, and therefore needs roughly four times the braking distance. That is why speed limits are not bureaucratic decoration. Proportionality statements let you reason about changes without knowing the constant k at all.

## 3.6 Domain: where the function makes sense

Mathematics allows f(d) = 6 + 2.50 d for negative d. Reality does not. The physical domain is d ≥ 0. Similarly, √(x) requires x ≥ 0 in real numbers, and 1/x forbids x = 0. Stating the domain is part of defining the function. In physics, a formula applied outside its domain is how you get negative masses and temperatures below absolute zero: arithmetic that succeeded and physics that failed.

## Summary

A function assigns one output to each input. Its graph shows dependence at a glance. For a line, intercept is the starting value, slope is the rate (with units), and the zero crossing is where the output vanishes. Recognise the families — linear, quadratic, inverse, exponential, logarithm, sine — and read proportionality statements as predictions about change. State the domain.

**What you can now do:** evaluate and interpret f(x), extract slope and intercept with units from a formula or two points, name a graph's family, and predict how an output scales when the input doubles.

**Used later in:** kinematics (position, velocity as slope), calculus (derivative as slope, PHYS-002), and every graph in physics.

## Calculation exercises

1. For f(x) = 4x − 7, find f(0), f(3), and the value of x where f(x) = 13.
2. A line passes through (2, 11) and (6, 23). Find its slope and equation. What is the output at x = 0?
3. A spring stretches according to F = 200 x, with F in newtons and x in metres. What is the slope, with units? How much force stretches it 0.05 m? How far does 30 N stretch it?
4. Water volume in a tank: V(t) = 500 − 25 t, litres and minutes. Interpret intercept and slope. When is the tank empty? Sketch the graph in words: axes, two points, shape.
5. Kinetic energy E = (1/2) m v² with m = 2 kg, so E = v² (joules, v in m/s). Compute E at v = 5, 10, 20 m/s. By what factor does E grow when v doubles? When v triples?
6. Pressure and volume obey P = 120/V (kPa, litres). Compute P at V = 2, 4, 8 litres. What happens to P when V doubles?
7. For g(x) = x² − 4x + 3, compute g(0), g(1), g(2), g(3), g(4). Where is the vertex (lowest point)? For which x is g(x) = 0?
8. A phone plan costs R$30 per month plus R$0.10 per minute of calls. Write the cost function. How many minutes make the bill R$55? What is the slope, in units?

## Solutions

1. f(0) = **−7**. f(3) = 12 − 7 = **5**. 4x − 7 = 13 gives 4x = 20, **x = 5**.
2. Slope m = (23 − 11)/(6 − 2) = 12/4 = **3**. Using y = 3x + b with (2, 11): 11 = 6 + b, b = 5. Equation: **y = 3x + 5**. Output at x = 0 is **5**.
3. Slope = **200 N/m**. F = 200 × 0.05 = **10 N**. x = 30/200 = **0.15 m**.
4. Intercept **500 litres**: starting volume. Slope **−25 L/min**: draining rate. Empty when 25 t = 500, **t = 20 minutes**. Graph: straight line from (0, 500) down to (20, 0).
5. E(5) = **25 J**, E(10) = **100 J**, E(20) = **400 J**. Doubling v multiplies E by **4**. Tripling multiplies by **9**.
6. P(2) = **60 kPa**, P(4) = **30 kPa**, P(8) = **15 kPa**. Doubling V **halves** P.
7. g(0) = **3**, g(1) = **0**, g(2) = **−1**, g(3) = **0**, g(4) = **3**. Vertex at **x = 2**, value −1. Zeros at **x = 1 and x = 3**. Note the symmetry around x = 2.
8. C(m) = 30 + 0.10 m (reais, m in minutes). 30 + 0.10 m = 55 gives 0.10 m = 25, **m = 250 minutes**. Slope **R$0.10 per minute**.

## Essay prompts

1. Explain to a shopkeeper what the slope of a cost-versus-quantity graph means, and why two products can have the same cost today but different slopes. What decision does the slope inform?
2. A position-versus-time graph is a horizontal line. Then it becomes a steep line. Then it curves, getting steeper. Describe the motion in words for each part, without using the word "graph".
3. "Energy is proportional to the square of speed" lets you predict braking distances without knowing any constant. Explain how, and state what extra information you would need for an absolute distance in metres.
