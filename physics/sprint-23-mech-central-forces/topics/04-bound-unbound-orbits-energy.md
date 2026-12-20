# 4. Bound and Unbound Orbits: Energy Classification

Throw a ball upward. Below escape speed it returns; at exactly escape speed it coasts to infinity arriving with zero speed; above, it leaves forever with speed to spare. Orbits are the same statement with sideways motion added. One number, the specific energy epsilon, decides bound versus unbound, and its magnitude sets the orbit size. This topic makes that classification precise, derives the vis-viva equation (speed at any point of an orbit), and connects energy to eccentricity. Mission designers live inside these formulas: every launch, transfer, and interplanetary trajectory is an energy budget with direction attached.

Assumptions, stated once: two-body gravity, no drag, no thrust, no third body, point masses (or spherically symmetric bodies outside their surfaces). epsilon = (1/2)v² − mu/r, mu = G(m₁+m₂) for relative motion, approximately GM for a light satellite. Zero of potential at infinity, as in PHYS-018.

## Classification

From Topic 3's u_eff curve for gravity, with epsilon the horizontal line:

- **epsilon < 0: bound.** The line cuts u_eff at two turning points (or touches at the minimum for a circle). r oscillates between periapsis r_p and apoapsis r_a forever in the ideal model. Orbit shape: ellipse (Topic 5), eccentricity e < 1.
- **epsilon = 0: marginally unbound.** One turning point; particle arrives from infinity, swings around periapsis, returns to infinity with zero residual speed. Parabola, e = 1. A mathematical boundary; real trajectories are never exactly parabolic, but "nearly parabolic" comets exist.
- **epsilon > 0: unbound.** One turning point; particle comes from infinity with speed v_inf = √(2 epsilon), deflects, leaves with the same speed magnitude. Hyperbola, e > 1. Interstellar visitors (1I/'Oumuamua, 2I/Borisov) and spacecraft on escape trajectories live here; v_inf is called hyperbolic excess speed, written v-infinity in mission design.

Energy sets size through the **semi-major axis** a, defined for bound orbits by

$$epsilon = -mu/(2a), \quad a = (r_p + r_a)/2$$

For unbound orbits the same formula gives negative a by convention; many texts define a positive for hyperbolas with epsilon = +mu/(2a). State your convention. Here a from epsilon = −mu/(2a) is used, so hyperbola a is negative; magnitudes are what matter.

Rearranging epsilon = (1/2)v² − mu/r = −mu/(2a) gives the **vis-viva equation** (Latin, "living force"):

$$v² = mu (2/r − 1/a)$$

Speed depends only on current r and orbit size a, not on where in the orbit or on e separately. Circular orbit: r = a, v² = mu/r, recovered. Escape at radius r: set epsilon = 0, v_esc = √(2 mu/r) = √2 × v_circ at that r. At Earth's surface v_esc ≈ 11.2 km/s; at 7000 km radius, v_circ ≈ 7.54 km/s and v_esc ≈ 10.67 km/s.

Eccentricity connects energy and angular momentum:

$$e = √(1 + 2 epsilon h²/mu²)$$

Check the cases: epsilon = −mu²/(2h²) (circular minimum) gives e = 0. epsilon = 0 gives e = 1. epsilon positive gives e > 1. For fixed h, raising epsilon stretches the ellipse until it opens. For fixed epsilon (fixed a), raising h toward its circular maximum makes e shrink toward 0: same size orbit, rounder shape, period unchanged since T depends only on a.

## Worked check 1: speeds on an elliptical satellite orbit

Perigee 6870 km, apogee 7870 km, a = 7370 km, mu_E = 3.984×10¹⁴. epsilon = −mu/(2a) ≈ −2.70×10⁷ J/kg (bound, as expected). Vis-viva at perigee: v_p² = mu(2/6.87×10⁶ − 1/7.37×10⁶) = 3.984×10¹⁴ × (2.911×10⁻⁷ − 1.357×10⁻⁷) = 3.984×10¹⁴ × 1.554×10⁻⁷ ≈ 6.19×10⁷, v_p ≈ 7869 m/s. At apogee: 2/7.87×10⁶ = 2.541×10⁻⁷ and 1/7.37×10⁶ = 1.357×10⁻⁷, so v_a² = mu × 1.184×10⁻⁷ ≈ 4.72×10⁷ and v_a ≈ 6869 m/s. (Do arithmetic in the open like this; a slipped digit is the most common orbit-calculation failure.) Check with h: r_p v_p = 6.87×10⁶ × 7869 ≈ 5.41×10¹⁰; r_a v_a = 7.87×10⁶ × 6869 ≈ 5.41×10¹⁰. Equal, as Topic 1 demands. Two independent routes agreeing is the check that matters.

How much delta-v to escape from perigee? v_esc at 6870 km = √(2mu/r_p) ≈ 10,770 m/s. Needed increase: 10,770 − 7869 ≈ 2900 m/s, applied tangentially at perigee where speed is highest. Burning at high speed buys more energy per unit delta-v (the Oberth effect, Appendix A.4): energy gain per unit mass from a small tangential burn delta-v is approximately v × delta-v.

## Worked check 2: interstellar visitor

An object passes Earth region with v_inf = 26 km/s relative to the Sun (roughly 'Oumuamua's hyperbolic excess). epsilon = (1/2)(2.6×10⁴)² = 3.38×10⁸ J/kg, positive: unbound, no return. At r = 1 AU from the Sun, mu_Sun = 1.327×10²⁰ m³/s², vis-viva generalised: v² = v_inf² + 2 mu_Sun/r = (2.6×10⁴)² + 2 × 1.327×10²⁰/1.496×10¹¹ = 6.76×10⁸ + 1.774×10⁹ = 2.45×10⁹, v ≈ 49.5 km/s. Solar gravity sped it up from 26 to about 49.5 km/s at Earth's distance; it will give that energy back climbing out. Eccentricity was measured near 1.20 for 'Oumuamua — clearly hyperbolic, clearly not a Solar System native. The classification is not academic; it identified the first known interstellar object.

> **Misconception:** "Bound means the object is captured forever, and epsilon < 0 guarantees it stays." In the ideal two-body model, yes. In reality, third bodies (Moon, Sun, Jupiter), drag, radiation pressure, and tides change epsilon over time. A satellite in low orbit has epsilon < 0 yet re-enters in years because drag removes energy. Conversely, a hyperbolic flyby can become bound if it sheds energy to a third body or atmosphere (aerocapture, gravity assist). Energy classification is a snapshot within a stated model, not a prophecy. Always name the model.

Also note: epsilon alone does not fix the orbit. Same epsilon, different h gives different e and different periapsis — one orbit may miss Earth, another with identical energy may impact it. Energy sets size; angular momentum sets shape and closest approach. Both numbers, always.

## Exercises

1. Satellite in circular orbit r = 8000 km around Earth. Find v, epsilon, and v_esc at that radius.
2. A probe at r = 7000 km moves tangentially at 9.00 km/s. Compute epsilon, classify, and find a. Is the point periapsis, apoapsis, or neither? (Compare v with v_circ there.)
3. Same radius, tangential speed 11.0 km/s. Classify and find v_inf.
4. Elliptical orbit a = 20,000 km, e = 0.50 around Earth. Find r_p, r_a, period, and speeds at both apsides.
5. Using e = √(1 + 2 epsilon h²/mu²), find e for epsilon = −2.70×10⁷ J/kg, h = 5.41×10¹⁰ m²/s, mu = 3.984×10¹⁴. Compare with (r_a − r_p)/(r_a + r_p) for 7870/6870 km.
6. A comet has a = 17.8 AU, e = 0.967 around the Sun. Find epsilon in J/kg (mu_Sun = 1.327×10²⁰, 1 AU = 1.496×10¹¹ m) and perihelion speed via vis-viva. (r_p = 0.59 AU.)
7. How much tangential delta-v at r = 7000 km circular orbit raises epsilon to zero? How much raises a to 14,000 km (transfer ellipse with perigee 7000 km)? Use vis-viva at perigee.
8. Two orbits around Earth share a = 10,000 km. Orbit A is circular; orbit B has e = 0.60. Compare periods, epsilon, h, and periapsis radii. Which risks atmospheric drag?

## Solutions

1. v = √(mu/r) = √(3.984×10¹⁴/8.00×10⁶) = √(4.98×10⁷) ≈ 7057 m/s. epsilon = −mu/(2r) ≈ −2.49×10⁷ J/kg. v_esc = √2 × 7057 ≈ 9980 m/s.
2. epsilon = (1/2)(9000)² − 3.984×10¹⁴/7.00×10⁶ = 4.05×10⁷ − 5.69×10⁷ = −1.64×10⁷ J/kg. Bound. a = mu/(2|epsilon|) = 3.984×10¹⁴/3.28×10⁷ ≈ 1.214×10⁷ m = 12,140 km. Speed exceeds v_circ = 7544 m/s and motion is tangential, so r is increasing from a minimum: this point is periapsis. Apoapsis r_a = 2a − r_p ≈ 17,280 km.
3. epsilon = (1/2)(11,000)² − 5.69×10⁷ = 6.05×10⁷ − 5.69×10⁷ = 3.6×10⁶ J/kg. Positive, unbound hyperbola. v_inf = √(2 epsilon) ≈ 2680 m/s. Modest excess: barely escaping.
4. r_p = a(1−e) = 10,000 km; r_a = a(1+e) = 30,000 km. T = 2π√(a³/mu) = 2π√(8.00×10²¹/3.984×10¹⁴) = 2π√(2.008×10⁷) ≈ 2π × 4481 ≈ 28,150 s ≈ 7.82 h. v_p: v² = mu(2/1.00×10⁷ − 1/2.00×10⁷) = mu × 1.50×10⁻⁷ = 5.976×10⁷, v_p ≈ 7730 m/s. v_a: v² = mu(2/3.00×10⁷ − 1/2.00×10⁷) = mu × 1.667×10⁻⁸ = 6.64×10⁶, v_a ≈ 2577 m/s. Check h: 1.00×10⁷ × 7730 = 7.73×10¹⁰; 3.00×10⁷ × 2577 = 7.73×10¹⁰. Agrees.
5. 2 epsilon h²/mu² = 2 × (−2.70×10⁷) × (5.41×10¹⁰)²/(3.984×10¹⁴)² = −5.40×10⁷ × 2.927×10²¹/1.587×10²⁹ = −5.40×10⁷ × 1.844×10⁻⁸ ≈ −0.996. Then e = √(1 − 0.996) = √0.004 ≈ 0.063, near the geometric e = 1000/14,740 ≈ 0.068; small differences are rounding in epsilon and h. The formula is sensitive near e = 0 because it subtracts two near-equal numbers — a numerical warning worth remembering.
6. a = 17.8 × 1.496×10¹¹ = 2.663×10¹² m. epsilon = −mu/(2a) = −1.327×10²⁰/5.326×10¹² ≈ −2.49×10⁷ J/kg. r_p = 0.59 AU = 8.83×10¹⁰ m. v_p² = mu(2/r_p − 1/a) = 1.327×10²⁰ × (2.265×10⁻¹¹ − 3.75×10⁻¹³) ≈ 1.327×10²⁰ × 2.228×10⁻¹¹ ≈ 2.956×10⁹, v_p ≈ 54.4 km/s. Matches PHYS-018's Halley figure.
7. Escape: delta-v = v_esc − v_circ = 10,669 − 7544 ≈ 3125 m/s. Transfer a = 14,000 km, perigee speed v² = mu(2/7.00×10⁶ − 1/1.40×10⁷) = mu × 2.143×10⁻⁷ = 8.54×10⁷, v ≈ 9241 m/s. Delta-v ≈ 9241 − 7544 ≈ 1697 m/s. Note escape costs less than twice the transfer burn, though a doubles then goes to infinity: energy, not a, is the currency, and epsilon goes as −1/a.
8. Same a: same period T = 2π√(a³/mu) ≈ 9950 s ≈ 2.76 h, same epsilon = −mu/(2a) ≈ −1.99×10⁷ J/kg. A: r_p = 10,000 km, h = √(mu a) ≈ 6.31×10¹⁰. B: r_p = a(1−e) = 4000 km, below Earth's surface — it impacts; h_B = h_A√(1−e²) = 0.80 h_A ≈ 5.05×10¹⁰. Same energy, radically different fate. Orbit B is not viable; drag is the least of its problems.

## Essay prompts

1. Mission designers quote v-infinity and delta-v, not energy. Explain the translation between epsilon, v_inf, and burn cost, and why a small burn at perigee (Oberth) beats the same burn at apoapsis for escaping. Use numbers from this topic.
2. "'Oumuamua had e = 1.20, so it came from another star." Unpack the inference: what was measured, what model was assumed, and what alternative explanations had to be excluded?
3. Energy classification assumes two bodies. Describe a realistic scenario where epsilon < 0 yet the object escapes, and one where epsilon > 0 yet it becomes bound. What agent changes epsilon in each?

## Summary

epsilon = (1/2)v² − mu/r classifies orbits: negative bound ellipse, zero parabola, positive hyperbola with v_inf = √(2 epsilon). Size from epsilon = −mu/(2a); speed anywhere from vis-viva v² = mu(2/r − 1/a); shape from e = √(1 + 2 epsilon h²/mu²). Energy sets size, angular momentum sets shape; both are needed, and both are model-dependent snapshots.

What you can now do: classify any orbit from (r, v), compute a, apsides, speeds, escape delta-v, and v_inf.

Forward link: Topic 5 derives the orbit shape r(θ) itself — the conic section — and Topic 6 assembles Kepler's laws as theorems.
