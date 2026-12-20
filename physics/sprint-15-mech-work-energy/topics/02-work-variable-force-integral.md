# 2. Work by a Variable Force: The Work Integral

Stretch a spring and the force grows as you pull: the first centimetre is easy, the last is hard. Push a cart up a ramp that steepens, and the needed force changes along the way. Topic 1 assumed a constant force and a straight displacement. Real forces vary with position, and paths curve. The fix is the standard calculus move: cut the motion into tiny pieces where the force is nearly constant, add the small works, and take the limit. That limit is an integral — the single most important formula in this sprint.

## Building the integral

Divide the path into small displacements Δ**r**_i. On each piece, treat **F** as constant, so the small work is ΔW_i ≈ **F**_i · Δ**r**_i. Sum and let the pieces shrink:

W = ∫ **F** · d**r**,

the **line integral** of force along the path. In one dimension, with force F(x) along x, this is W = ∫ F(x) dx from x₁ to x₂. Graphically, work is the signed area under the F-versus-x curve between the endpoints: area above the axis positive, below negative. That picture alone solves many problems — if someone hands you a force graph, you need areas, not formulas.

Two consequences follow immediately. First, work generally depends on the path, not just the endpoints, because the integral accumulates along the route actually taken. (Topic 4 is about the special forces where it does not.) Second, only the component of force tangent to the path contributes, since **F** · d**r** picks out the parallel part at each step. A force that stays perpendicular to a curving path — gravity on a satellite in circular orbit, the normal force on a roller-coaster car — does zero work over the whole path, however long.

## Worked example 1: a growing force

A force F(x) = 10 + 2x newtons (x in metres) pushes an object from x = 0 to x = 4 m. Work: W = ∫₀⁴ (10 + 2x) dx = [10x + x²]₀⁴ = 40 + 16 = 56 J. Check by area: the graph is a trapezoid with heights 10 N and 18 N over width 4 m, area = (10 + 18)/2 × 4 = 56 J. Agreement. Check magnitude: average force 14 N over 4 m gives 56 J — the average-force shortcut works exactly when F varies linearly, and only then.

## Worked example 2: stretching a spring

An ideal spring exerts F = −kx, where x is displacement from equilibrium and k the spring constant in N/m. You stretch it slowly from 0 to X, applying +kx at each point. Your work: W = ∫ from 0 to X of kx dx = (1/2)kX². The spring's own work is the negative: −(1/2)kX², because its force opposes the stretch. With k = 200 N/m and X = 0.10 m: W = 0.5 × 200 × 0.01 = 1.0 J. Note the square: double the stretch, four times the work. The last centimetre costs far more than the first, which matches your hands. This (1/2)kX² returns in Topic 5 as elastic potential energy — the integral is where it comes from, not a formula to memorise blindly.

## Paths in two and three dimensions

With components, **F** · d**r** = Fₓ dx + F_y dy + F_z dz, integrated along the path. If the path is given as a function — say y as a function of x — substitute and reduce to one integral. Example: **F** = (3x, 2) N, path along the x-axis from (0, 0) to (4, 0). Here dy = 0, so the y-component does nothing: W = ∫₀⁴ 3x dx = 24 J. Move instead from (0,0) up to (0, 3) first, then across to (4, 3): the vertical leg gives ∫ 2 dy = 6 J (Fₓ = 0 there since x = 0), the horizontal leg 24 J as before, total 30 J. Same endpoints, different work — path dependence in action, with a force that is not conservative (its y-component is constant while Fₓ grows with x; Topic 4 gives the test).

A practical warning: the integral is over the path of the point where the force acts. For a rigid body rotating or a rope unrolling, that point may move differently from the centre of mass. In this sprint, objects are particles or translate without rotating, so one path suffices.

> **Misconception:** "Work is average force times distance, always." Only if "average" means the integral average, (1/d)∫F dx — which is what you are trying to compute. The common version, averaging the endpoint forces, works only for linear F(x). For F = 4x² from 0 to 3 m, endpoint average is (0 + 36)/2 = 18 N, giving 54 J; the integral gives ∫₀³ 4x² dx = 36 J. The endpoint shortcut overestimates by half. When F is nonlinear, integrate or estimate the area honestly.

## Numerical and graphical work

When no formula exists — a measured force curve from a test rig — work is still the area. Count squares, use trapezoids, or sum F_i Δx in a spreadsheet. This is how engineers get the energy absorbed by a crash structure or a bow: integrate the measured force-displacement curve. The definition W = ∫F dx is not just theory; it is a measurement procedure.

## Choosing variables and limits

Most integral errors are bookkeeping errors: wrong variable, wrong limits, or a force law written for a different origin. Before integrating, state what x measures and from where. For a spring, x from equilibrium makes F = −kx; if x instead measures total length, the law becomes F = −k(x − L₀) and the integral changes form, though the physical work between two states must come out the same. Limits must match the variable: integrating F(x) from x₁ to x₂, in that order — reversing them flips the sign, correctly describing the reverse motion. If the force is given as a function of time rather than position, F(t) cannot be integrated over x directly; you need x(t) to change variables, or a different method entirely (impulse, next sprint). That distinction — force as function of position suits work-energy, force as function of time suits momentum — is a reliable tool-selection rule. Finally, keep symbols until the last step: integrating (10 + 2x) symbolically and substituting limits at the end exposes structure (the x² term) that early number-crunching hides, and makes unit checks possible term by term.

## Exercises

1. F(x) = 5x N, from x = 0 to x = 3 m. Work?
2. F(x) = 12 − 2x N, from x = 0 to x = 4 m. Work? Check by trapezoid area.
3. F(x) = 4x² N, from x = 0 to x = 3 m. Work?
4. Show the integral reproduces Topic 1 for constant F = 30 N from x = 2 to x = 7 m.
5. A force graph: F rises linearly from 0 to 60 N over 0 to 3 m, then stays 60 N from 3 to 5 m. Work from 0 to 5 m, by areas.
6. **F** = (2x, 3) N; path along y = 1 from x = 0 to x = 4. Work?
7. Spring k = 200 N/m stretched from x = 0.10 m to x = 0.20 m. Work you do, and work the spring does.
8. F(x) = 6/(1 + x) N, from x = 0 to x = 3 m. Work? (Integral of 1/(1+x) is ln(1+x).)

## Solutions

1. ∫₀³ 5x dx = (5/2)(9) = 22.5 J.
2. ∫₀⁴ (12 − 2x) dx = [12x − x²]₀⁴ = 48 − 16 = 32 J. Trapezoid: heights 12 and 4, width 4, area 32 J. Agrees.
3. ∫₀³ 4x² dx = (4/3)(27) = 36 J.
4. ∫₂⁷ 30 dx = 30 × 5 = 150 J = F·d, as required.
5. Triangle: (1/2)(3)(60) = 90 J. Rectangle: (2)(60) = 120 J. Total 210 J.
6. dy = 0, so W = ∫₀⁴ 2x dx = 16 J. The constant 3 N y-component does no work.
7. Your work = (1/2)k(0.20² − 0.10²) = 100 × (0.04 − 0.01) = 3.0 J. Spring's work = −3.0 J. Note: stretching the second 10 cm costs three times the first.
8. W = 6[ln(1+x)]₀³ = 6 ln 4 ≈ 6 × 1.386 ≈ 8.32 J.

## Essay prompts

1. Explain why work is an area under a force-displacement graph, starting from cutting the motion into small pieces. Why does the sign of the area matter?
2. Two routes between the same endpoints gave different works in this topic. What property of a force would make the route irrelevant, and why would that property be physically precious? (Guess ahead of Topic 4.)
3. A crash-test engineer integrates a measured force-crush curve to get absorbed energy. Explain the procedure and one way the measurement could mislead if the force is sampled too coarsely.

## Summary

For a variable force or curved path, work is the line integral W = ∫ **F** · d**r**, in one dimension ∫F(x) dx, equal to the signed area under the F–x graph. Only the tangential component contributes. Work generally depends on the path. Stretching a spring costs (1/2)kX².

What you can now do: compute work for position-dependent forces by integration or area, handle component forces along simple paths, and check results with average-force and limiting-case reasoning.

Forward link: Topic 3 connects net work to speed; the line integral itself is the same object as in vector calculus (math-vector-calculus) and returns for electric fields.
