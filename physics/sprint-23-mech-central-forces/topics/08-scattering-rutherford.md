# 8. Scattering and Rutherford Scattering (Introduction)

Fire a beam of particles at a target and count how many emerge at each angle. From that angular pattern, infer the force inside the target — a region far too small to see. That is scattering, the workhorse of nuclear and particle physics, and its classical theory is exactly this sprint's hyperbola geometry with new vocabulary: impact parameter, scattering angle, cross-section. In 1909 Geiger and Marsden, in Rutherford's laboratory, found alpha particles bouncing back from gold foil at large angles, roughly 1 in 8000. No diffuse "plum pudding" atom could do that. A tiny, dense, charged nucleus could, and the numbers matched Coulomb repulsion quantitatively. This topic derives that result and its gravitational twin, gravitational focusing.

Setup: particle comes from far away (infinity, in the model) with speed v_inf, energy epsilon = (1/2)v_inf² positive, aimed at a fixed centre (or reduced-mass relative motion, Topic 2). **Impact parameter** b is the perpendicular distance from the centre to the incoming asymptote line — how far off-centre the aim is. b = 0 is head-on. Angular momentum per unit mass h = b v_inf. The trajectory is a hyperbola (attractive gravity) or hyperbola branch bending away (repulsive Coulomb). **Scattering angle** theta_s is the angle between incoming and outgoing velocity directions. Goal: theta_s as function of b, then invert to count particles.

## Derivation for inverse-square force

From Topic 5, hyperbola eccentricity e and deflection delta (= theta_s) obey delta = 2 arcsin(1/e), equivalently tan(delta/2) = 1/√(e²−1). Also e² = 1 + 2 epsilon h²/mu² for gravity with mu = GM; for repulsive Coulomb, replace mu by −k q Q/m in signed formulas, or work with magnitudes: define alpha = k q Q/m (positive for repulsion, units m³/s² like mu). Then e² = 1 + (b v_inf²/alpha)²... verify: 2 epsilon h²/alpha² = v_inf² (b v_inf)²/alpha² = (b v_inf²/alpha)². Yes. So √(e²−1) = b v_inf²/alpha, and

$$tan(theta_s/2) = alpha / (b v_inf²), \quad b = (alpha/v_inf²) cot(theta_s/2)$$

For gravity (attractive), same magnitude with alpha = mu: tan(theta_s/2) = mu/(b v_inf²). Large b or fast particle: small deflection, nearly straight. Small b: large deflection, up to 180 degrees head-on for repulsion (particle reverses), while attractive head-on means collision with the centre (or capture/impact with a real body).

Counting: particles with impact parameter between b and b+db scatter into angles between theta_s and theta_s+d theta_s. The **differential cross-section** d sigma/d Omega (area per unit solid angle; sigma here is cross-section, not to confuse with other uses) follows from area element 2π b db mapping to solid angle element 2π sin(theta_s) d theta_s:

$$d sigma/d Omega = (b / sin theta_s) |db/d theta_s| = (alpha/(2 v_inf²))² × 1/sin⁴(theta_s/2)$$

That is the **Rutherford formula**. Note the sin⁻⁴(theta_s/2) blow-up at small angles: most particles deflect slightly (large b is common, area grows with b), few scatter backward. Total cross-section diverges because Coulomb force has infinite range — every particle deflects at least a little. Real atoms screen the nuclear charge with electrons at large distances, cutting off small-angle divergence. Models announce their limits if you read them.

## Worked check 1: alpha particle on gold

Alpha particle: charge 2e, mass 6.64×10⁻²⁷ kg, kinetic energy 5.0 MeV = 5.0×10⁶ × 1.602×10⁻¹⁹ J = 8.01×10⁻¹³ J. Gold nucleus charge 79e. alpha_coef = k (2e)(79e)/m_alpha; easier with energy: head-on closest approach r_min = k(2e)(79e)/E. k e² = 8.988×10⁹ × (1.602×10⁻¹⁹)² ≈ 2.307×10⁻²⁸ J·m. Numerator: 158 × 2.307×10⁻²⁸ ≈ 3.645×10⁻²⁶ J·m. r_min = 3.645×10⁻²⁶/8.01×10⁻¹³ ≈ 4.55×10⁻¹⁴ m = 45.5 fm. Gold nuclear radius is about 7 fm, so a 5 MeV alpha never touches the nucleus; pure Coulomb scattering holds, which is why the formula worked. Impact parameter for 90-degree scattering: b = (alpha/v_inf²) cot(45°) and alpha/v_inf² = r_min/2 (since E = (1/2)m v_inf² and r_min = k q Q/E = 2 alpha/v_inf²). So b(90°) = 22.8 fm. Tiny target area π b² ≈ 1.63×10⁻²⁷ m² per nucleus for scattering beyond 90 degrees... order-of-magnitude only, but it explains why backscattering was rare (about 1 in 8000 through foil many atoms thick) yet nonzero. Rutherford's reported reaction — like firing a shell at tissue paper and having it bounce back — was quantitatively justified.

Differential cross-section at 90 degrees: (alpha/(2v_inf²))²/sin⁴(45°) = (r_min/4)²/0.25 = (1.14×10⁻¹⁴)²/0.25 ≈ 5.2×10⁻²⁸ m²/sr. At 10 degrees sin⁴(5°) ≈ 5.8×10⁻⁵, cross-section about 4300 times larger. Small angles dominate counts; large angles carry the structural information. That trade-off is experimental design in one formula.

## Worked check 2: gravitational focusing

Attractive case, practical consequence: a planet's effective collision cross-section exceeds its geometric disk. Object approaching Earth with v_inf = 10.0 km/s: trajectories with b up to b_max = R_E √(1 + v_esc²/v_inf²) hit Earth, where v_esc = 11.2 km/s at surface. b_max = R_E √(1 + 1.254) = R_E × 1.501. Effective area = π b_max² ≈ 2.25 times geometric. Slow objects are focused strongly; fast ones nearly straight-line. Same formula governs accretion of planetesimals, meteor rates, and why a spacecraft aiming at a planet must aim off-centre by b, not at the centre, to achieve a desired periapsis. Mission targeting is scattering theory run in reverse: choose b to get the hyperbola you want (Topic 5, Worked check 2).

> **Misconception:** "Rutherford scattering proved the nucleus by seeing it, and the formula is exact for atoms." It inferred the nucleus from angular counts fitting Coulomb hyperbola geometry, with closest approach 45 fm still well outside the 7 fm nucleus. Deviations from the formula at higher energy or larger angle, when r_min approaches nuclear size, revealed finite nuclear size and the strong force. Likewise electron screening cuts off small angles. A formula's breakdown region is where new physics lives; Rutherford scattering is the template example.

Quantum note, one paragraph, honestly labelled: remarkably, quantum mechanics gives the same differential cross-section for Coulomb scattering (Mott scattering adds spin and recoil corrections). Classical derivation here is therefore not merely historical. For other potentials classical and quantum cross-sections differ, and later sprints (quantum mechanics) revisit scattering properly.

## Exercises

1. Alpha 5.0 MeV on gold: find b for theta_s = 30, 90, 150 degrees using b = (r_min/2) cot(theta_s/2), r_min = 45.5 fm.
2. Ratio of d sigma/d Omega at 30 degrees to that at 90 degrees, Rutherford formula.
3. Proton (charge e) 1.0 MeV on gold (79e): head-on r_min. Compare with alpha case and explain factors.
4. Spacecraft approaches Mars (mu = 4.283×10¹³ m³/s²) with v_inf = 2.00 km/s, impact parameter b = 10,000 km. Find deflection angle. (tan(theta_s/2) = mu/(b v_inf²).)
5. Object approaches Earth v_inf = 5.0 km/s. Gravitational focusing factor for collision area versus geometric. Repeat for v_inf = 30 km/s.
6. Show h = b v_inf and derive e² = 1 + (b v_inf²/alpha)² from e² = 1 + 2 epsilon h²/alpha².
7. Beam flux 1.0×10¹² particles/m²/s hits foil with 1.0×10²² nuclei/m². Using sigma(>90°) ≈ π b(90°)² with b = 22.8 fm, estimate scattered rate beyond 90 degrees per m² of foil... per unit foil area. State assumptions.
8. Why does total Rutherford cross-section diverge, and what physical effect cuts it off in a real atom? What angle region is affected?

## Solutions

1. r_min/2 = 22.75 fm. theta_s=30: cot(15°) = 3.732, b ≈ 84.9 fm. 90: cot(45°) = 1, b ≈ 22.8 fm. 150: cot(75°) = 0.268, b ≈ 6.10 fm. Larger angle, smaller b, closer approach to nucleus.
2. Ratio = sin⁴(45°)/sin⁴(15°) = 0.25/(0.2588⁴) = 0.25/0.00449 ≈ 55.7. Thirty-degree scattering about 56 times more likely per unit solid angle than 90-degree.
3. r_min = k e (79e)/E. k e² = 2.307×10⁻²⁸ J·m; numerator 79 × that = 1.822×10⁻²⁶; E = 1.0 MeV = 1.602×10⁻¹³ J. r_min ≈ 1.14×10⁻¹³ m = 114 fm. Larger than alpha case despite lower charge product (79 vs 158) because energy is 5 times smaller; r_min scales as charge product over energy.
4. mu/(b v_inf²) = 4.283×10¹³/(1.00×10⁷ × 4.00×10⁶) = 4.283×10¹³/4.00×10¹³ = 1.071. theta_s/2 = arctan(1.071) ≈ 47.0 degrees, theta_s ≈ 94 degrees. Strong deflection; check periapsis stays outside Mars in a real design (radius 3390 km) before celebrating.
5. Area factor = 1 + v_esc²/v_inf². v_inf = 5.0: 1 + (11.2/5.0)² = 1 + 5.02 = 6.02. Slow objects: Earth sweeps six times its geometric area. v_inf = 30: 1 + (11.2/30)² = 1.139. Fast objects barely focused.
6. Far away, angular momentum per unit mass about centre = (perpendicular distance) × speed = b v_inf, since velocity is along asymptote. epsilon = v_inf²/2. Then 2 epsilon h²/alpha² = v_inf² b² v_inf²/alpha² = (b v_inf²/alpha)². Hence e² = 1 + (b v_inf²/alpha)².
7. sigma ≈ π (2.28×10⁻¹⁴)² ≈ 1.63×10⁻²⁷ m² per nucleus. Fraction scattered = nuclei per area × sigma = 1.0×10²² × 1.63×10⁻²⁷ = 1.63×10⁻⁵. Rate = flux × fraction ≈ 1.0×10¹² × 1.63×10⁻⁵ = 1.63×10⁷ per second per m² of foil. Assumptions: thin foil, single scattering, no screening or energy loss, all nuclei exposed. Order-of-magnitude estimate; real foil geometry and detector solid angle refine it.
8. Coulomb force infinite range: arbitrarily large b still gives nonzero small deflection, and area element 2π b db grows without bound, so total sigma diverges at small theta_s. Electron screening: at distances beyond atomic size (about 10⁻¹⁰ m), net charge seen is near zero, force drops faster, cutting off deflections below roughly the angle corresponding to b of atomic size. Small-angle region affected; large-angle Rutherford formula untouched.

## Essay prompts

1. Reconstruct Rutherford's inference: what did plum-pudding predict for large-angle alpha scattering, what was observed, and why did Coulomb hyperbola geometry fit? Include the role of r_min versus nuclear size.
2. Gravitational focusing and Rutherford scattering share mathematics with opposite signs. Compare: deflection formulas, cross-sections, and one practical consequence of each (planet accretion or mission targeting versus nuclear structure).
3. "The breakdown of a formula is where new physics lives." Defend with two examples from this sprint (Rutherford at small r_min, Kepler precession) and state how you would decide breakdown is new physics rather than experimental error.

## Summary

Scattering: h = b v_inf, hyperbola deflection tan(theta_s/2) = alpha/(b v_inf²) with alpha = mu (gravity) or k q Q/m (Coulomb magnitude), differential cross-section (alpha/(2v_inf²))²/sin⁴(theta_s/2) — Rutherford formula. Alpha-gold: r_min ≈ 45.5 fm at 5 MeV, b(90°) ≈ 22.8 fm, backscattering rare but real. Gravitational focusing multiplies collision area by 1 + v_esc²/v_inf².

What you can now do: compute deflection from impact parameter, closest approach, Rutherford cross-section ratios, and focusing factors.

Forward link: scattering returns in quantum mechanics (wave scattering, Born approximation) and in celestial mechanics as gravity assists; central-force machinery here is the classical foundation.
