# 6. Constraints and Lagrange Multipliers

Eliminating constraints is elegant until you need the force in the rod, the load on a bearing, or the normal force that tells you whether a block stays on a surface. Lagrange multipliers keep redundant coordinates, add one unknown multiplier λ per constraint equation, and return constraint forces as part of solution. Same word "Lagrange", different tool from Topic 4: multipliers also appear in optimisation (maximise f subject to g = 0), and mechanics version is close cousin. This topic: formulation, sign conventions stated explicitly, worked pendulum tension and wedge normal force, and when to eliminate versus multiply.

## Formulation

Use coordinates that may be redundant (e.g. x, y for pendulum instead of θ), with constraint equations f_k(q, t) = 0, k = 1…m. Equations of motion:

$$d/dt \, (\partial L / \partial q_i') - \partial L / \partial q_i = \Sigma_k \lambda_k \, \partial f_k / \partial q_i$$

together with f_k = 0. Unknowns: q_i(t) and λ_k(t). Right-hand side is generalised constraint force. Sign convention: some books write minus λ; λ sign then flips. Physics (force vector) is same if you track convention. This sprint uses plus λ as written; state your convention in any work you submit, because bare λ value without convention is meaningless.

Why form ∂f/∂q? Constraint force must be perpendicular to allowed motion (ideal constraint, no work in allowed displacement δq satisfying Σ (∂f/∂q_i)δq_i = 0). Vector with components λ ∂f/∂q_i is perpendicular to all such δq. Geometry dictates form; λ magnitude is whatever dynamics requires. This is same reason optimisation multipliers work: gradient of constraint is normal to constraint surface.

## Worked example 1: pendulum tension

Coordinates x, y (y up), constraint f = x² + y² − a² = 0. L = (1/2)m(x'² + y'²) − m g y.
Equations: m x'' = λ (2x); m y'' + m g = λ (2y). Constraint force components: (2λx, 2λy), radial direction, as rod force must be.
Solve without full θ(t): multiply first by x, second by y, add: m(x x'' + y y'') + m g y = 2λ(x² + y²) = 2λ a².
Differentiate constraint twice: x² + y² = a² → x x' + y y' = 0 → x x'' + y y'' = −(x'² + y'²) = −v².
So −m v² + m g y = 2λ a², λ = m(g y − v²)/(2a²).
Constraint force magnitude: |2λ| a (since √(x²+y²) = a) = m|g y/a − v²/a|... careful: 2|λ|a = m|g y − v²|/a. At bottom y = −a: force = m(g a + v²)/a = m g + m v²/a upward (λ negative, force components 2λ(x,y): at bottom (0,−a), force y-component 2λ(−a) positive). That is tension T_tension = m g + m v²/a: weight plus centripetal requirement. Numbers: m = 0.5 kg, a = 1 m, v = 3.13 m/s at bottom (Topic 5): tension = 0.5 × 9.81 + 0.5 × 9.80 ≈ 4.91 + 4.90 ≈ 9.81 N, double weight. Rod, string, and pivot must be sized for dynamic load, not static weight — factor two here, more for larger swings. At release point θ₀ = 60°, v = 0, y = −a cos60° = −0.5a: tension magnitude m g cosθ₀ = 0.5 × 9.81 × 0.5 ≈ 2.45 N, matching radial component of weight. Checks pass at both ends.

## Worked example 2: block on fixed incline, normal force

Coordinates x horizontal, y vertical. Constraint: block on plane angle α: f = y + x tanα − const = 0 (plane descending as x increases; choose const so f = 0 on surface). L = (1/2)m(x'²+y'²) − m g y.
Equations: m x'' = λ tanα; m y'' + m g = λ. Constraint force: (λ tanα, λ), perpendicular to plane (plane direction (cosα, −sinα); dot with force: λ tanα cosα − λ sinα = 0. Yes.)
Differentiate constraint twice: y'' + x'' tanα = 0. Substitute x'' = λ tanα/m, y'' = λ/m − g: λ/m − g + λ tan²α/m = 0, λ(1 + tan²α)/m = g, λ = m g cos²α.
Normal force magnitude N = |λ|√(tan²α + 1) = m g cos²α / cosα = m g cosα. Familiar result, derived systematically. α = 30°, m = 2 kg: N = 2 × 9.81 × 0.866 ≈ 17.0 N, below weight 19.6 N. Acceleration along plane: x'' = λ tanα/m = g cos²α tanα = g sinα cosα ≈ 4.25 m/s² horizontal component; along-slope a = x''/cosα = g sinα ≈ 4.91 m/s². Consistent with Topic 5.

## When multipliers earn their keep

- Constraint force is design quantity: rod tension, bearing loads, normal force for friction limit μ_s N or contact check N > 0.
- Constraint is awkward to eliminate: closed kinematic loops, many bodies with joint constraints — simulation software (multibody dynamics) keeps Cartesian coordinates plus multipliers, solving large sparse systems numerically. Your hand problems eliminate; industrial codes often multiply. Both are Lagrangian mechanics.
- Constraint changes over time or contact is intermittent: multiplier sign tells whether constraint pushes or would need to pull (string going slack, block leaving surface). If required N < 0 for unilateral contact, assumed constraint fails; motion changes regime. Always check sign for strings (tension ≥ 0) and surfaces (N ≥ 0).

Cost: more unknowns, differential-algebraic equations (DAEs) instead of pure ODEs, sign-convention traps. For hand analysis with easy coordinates, eliminate first, recover forces after (Topic 5). For force-first questions or messy geometry, multipliers.

Optimisation cousin, one paragraph: maximise f(x,y) subject to g(x,y) = 0; at optimum ∇f = λ∇g, gradients parallel, because moving along constraint curve must not change f to first order. Mechanics: constraint force along ∇f because it must do no work along constraint. Same geometry, different λ meaning (shadow price versus force scale). Recognising shared structure helps memory; do not mix formulas.

> **Misconception:** "λ is the constraint force." Not generally. Force components are λ ∂f/∂q_i; λ alone depends on how f is written. Rewrite constraint f = x² + y² − a² as f̃ = (x²+y²−a²)/(2a) and λ doubles, force unchanged. Report forces, not bare multipliers, and state f and sign convention if you report λ.

## Exercises

1. Pendulum m = 1 kg, a = 0.5 m, released from rest at θ₀ = 90°. Find tension at release, at θ = 45° (need v there), and at bottom.
2. Block m = 3 kg on fixed incline α = 20°. Using multiplier method outline or known result, find N and along-slope acceleration. Maximum static friction μ_s = 0.3: does it slide if released?
3. Particle constrained to fixed circle radius R in horizontal plane, speed v constant (no tangential force). Set up multipliers in x, y, find λ and constraint force magnitude. Relate to centripetal force.
4. Atwood via multipliers: coordinates y₁, y₂ (depths), constraint f = y₁ + y₂ − L = 0, L_lagrangian = (1/2)m₁y₁'² + (1/2)m₂y₂'² + m₁g y₁ + m₂g y₂ (V = −m g y). Derive equations, solve for λ, identify tension. m₁ = 5, m₂ = 3 numeric.
5. String pendulum (not rod) released from rest at θ₀ = 120° from downward vertical. Compute required tension at release from formula T = m g cosθ₀ + m v²/a. Interpret negative value; describe actual initial motion.
6. Bead on fixed hoop, θ coordinate eliminated constraint. If hoop is wire bead threaded on, constraint force can be either sign. At top of hoop with speed v, find radial constraint force needed (Newton radial). For v² = gR/2, v² = gR, v² = 2gR, state direction.
7. Constraint rewritten: pendulum f̃ = √(x²+y²) − a = 0. Compute ∂f̃/∂x, ∂f̃/∂y on constraint, and relation between λ̃ and force magnitude. Compare with f = x²+y²−a² version.
8. Two constraints: particle on fixed sphere x²+y²+z² = R² and plane z = h (latitude circle). Write multiplier equations structure; how many unknowns, how many equations?

## Solutions

1. Tension formula T_t = m g cosθ + m v²/a. Release θ = 90°, v = 0: T_t = 0. At 45°: drop height a(cos45° − cos90°)?? Height risen from bottom: a(1−cosθ); energy from release: (1/2)m v² = m g a(cosθ − cosθ₀) = m g a cos45°, v² = 2 × 9.81 × 0.5 × 0.707 ≈ 6.94, v ≈ 2.63 m/s. T_t = 1 × 9.81 × 0.707 + 1 × 6.94/0.5 ≈ 6.94 + 13.88 ≈ 20.8 N. Bottom: v² = 2 g a = 9.81, T_t = m g + m v²/a = 9.81 + 19.62 ≈ 29.4 N = 3 m g. Dynamic factor three.
2. N = m g cos20° ≈ 3 × 9.81 × 0.940 ≈ 27.7 N. a_slope = g sin20° ≈ 3.35 m/s² if sliding. Static check: needed friction m g sin20° ≈ 10.1 N; max μ_s N ≈ 0.3 × 27.7 ≈ 8.3 N. Needed exceeds max: slides.
3. f = x²+y²−R². m x'' = 2λx, m y'' = 2λy. As pendulum derivation without gravity: −m v² = 2λR², λ = −m v²/(2R²). Force magnitude 2|λ|R = m v²/R toward centre. Centripetal force recovered.
4. Equations: m₁y₁'' − m₁g = λ; m₂y₂'' − m₂g = λ (∂f/∂y_i = 1). Constraint y₁'' + y₂'' = 0. Solve: y₁'' = (m₁−m₂)g/(m₁+m₂) as before. λ = m₁(y₁'' − g) = −2m₁m₂g/(m₁+m₂). Numeric: −2×5×3×9.81/8 ≈ −36.8 N. Constraint force on m₁ is λ (in +y₁ direction, i.e. downward depth direction) = −36.8 N, meaning 36.8 N upward: tension. Magnitude matches Topic 5. Sign depends on coordinate direction; magnitude is physics.
5. T_t = m g cos120° = −0.5 m g < 0. String cannot push; required inward force unavailable. Bob initially falls like projectile under gravity, string slack, until string tautens again (with impulsive tension if inextensible idealisation). Rod would push and follow circle; string does not. Constraint type matters.
6. Radial inward positive: m g (at top, weight inward) + F_wire_inward = m v²/R, so F_inward = m(v²/R − g). v² = gR/2: F_inward = −0.5 m g, wire pushes outward (bead would fall inside if unthreaded). v² = gR: zero. v² = 2gR: F_inward = +m g, wire pulls inward.
7. ∂f̃/∂x = x/√(x²+y²) = x/a on constraint; similarly y/a. Force = λ̃ (x/a, y/a), magnitude |λ̃|. So λ̃ itself is signed force magnitude (negative for tension toward centre with this convention). Cleaner f, cleaner λ. Choice of f scaling changes λ, not force.
8. Coordinates x,y,z plus λ₁, λ₂: 5 unknowns. Equations: 3 multiplier equations + 2 constraints = 5. Structure m x'' = 2λ₁x, m y'' = 2λ₁y, m z'' + m g = 2λ₁z + λ₂ (if gravity −z). Solvable in principle; elimination to angle around latitude circle is easier by hand.

## Essay prompts

1. Eliminate versus multiply: give decision criteria with examples from this sprint and from mechanism simulation software. What information does each route hide?
2. λ depends on how constraint equation is scaled, yet constraint force does not. Explain why this is not a defect, using optimisation shadow-price analogy or units.
3. Unilateral constraints (string, surface) can fail when multiplier sign flips. Explain how you detect regime change and why idealised models need this check before trusting solution.

## Summary

Multipliers keep redundant coordinates: d/dt(∂L/∂q_i') − ∂L/∂q_i = Σ λ_k ∂f_k/∂q_i, plus f_k = 0. Constraint force is λ∇f, perpendicular to allowed motion; λ alone depends on f scaling and sign convention. Use for design forces, contact checks, messy constraints; eliminate when coordinates are easy and forces secondary.

What you can now do: set up multiplier equations, extract tension/normal force, check sign for unilateral constraints, and choose eliminate-versus-multiply deliberately.

Forward link: Topic 7 returns to eliminated coordinates and finds conserved momenta when L ignores a coordinate (mech-lagrangian; multipliers return in multibody engineering appendix).
