# Topic 1 — Electric Charge, Conservation, and Quantisation

Rub a plastic comb on dry hair and hold it near small pieces of paper. The paper jumps to the comb, sometimes sticks for a second, then falls away. Nothing visible crossed the gap. Yet a force acted at a distance, strong enough to lift paper against gravity. A charged balloon sticks to a wall. A fuel truck drags a metal chain or uses a grounding cable before fuel flows, because a spark in fuel vapour is a fire. These are not three tricks. They are one quantity appearing in different materials: **electric charge**.

This sprint starts electrostatics: charges at rest, or moving so slowly that magnetic effects can be ignored. Electrostatic discharge, charged dust, powder coating, photocopiers, lightning protection, and high-voltage insulation all begin with the rules in this topic.

## What charge is, operationally

**Electric charge**, symbol q or Q, is the property of matter that makes it exert and respond to electric forces. Its SI unit is the **coulomb**, symbol C. One coulomb is a large amount of separated charge in everyday static electricity: a rubbed comb typically carries nanocoulombs, 10⁻⁹ C, while lightning may transfer tens of coulombs. Charge is a scalar: it has magnitude and sign, but no direction. Force and field, introduced later, are vectors.

There are two signs, called **positive** and **negative** by convention. Like signs repel; unlike signs attract. The electron carries negative charge, the proton positive charge of equal magnitude. A neutron has zero net charge, although it contains charged quarks whose charges sum to zero. Ordinary matter is almost exactly neutral because positive and negative charges cancel. That cancellation is why gravity, absurdly weaker between elementary particles, dominates planets: mass does not cancel, charge does.

The elementary charge magnitude is

$$ e = 1.602176634 × 10⁻¹⁹ C $$

exactly, by the present SI definition. An electron has q = −e. A proton has q = +e. An ion missing two electrons has q = +2e; an ion with three extra electrons has q = −3e. **Quantisation** means the net charge of an isolated object is an integer multiple of e:

$$ q = Ne, N = 0, ±1, ±2, ... $$

Quarks carry ±e/3 or ±2e/3, but are confined inside protons and neutrons, so free objects show integer multiples of e. Yet 1.0 μC still means about 6.24 × 10¹² elementary charges, so macroscopic charge looks continuous.

> **Misconception:** "Charging creates charge." Rubbing a comb does not manufacture electrons. It transfers electrons between hair and comb. One object gains exactly what the other loses. If both are included in the system, total charge is unchanged.

## Conservation of charge

**Conservation of charge** states that the total electric charge of an isolated system is constant. Charge can move, separate, and recombine. It is not created or destroyed in ordinary processes. Even when particles are created or annihilated in high-energy physics, total charge is conserved: an electron and a positron, charges −e and +e, can appear together because their sum is zero.

This is a bookkeeping law, like conservation of energy, but with signs. Suppose a glass rod starts neutral and ends at +30 nC after rubbing with silk. The silk must end at −30 nC, assuming no charge escaped to air or hands. If you measure only +25 nC on the rod later, the missing 5 nC went somewhere: moisture, air ions, fingers, or the support. Conservation tells you to look for the path, not to declare the law broken.

Conservation also explains grounding. **Ground** is a conductor large enough to accept or supply charge without changing much. A positive sphere grounded gains electrons until neutral; a negative sphere loses excess electrons to ground. Charge spreads, never vanishes.

## Conductors, insulators, and charging methods

A **conductor** contains charges that can move through the material: electrons in copper, aluminium, and steel; ions in salt water and in a battery electrolyte. An **insulator**, also called a dielectric in electrical contexts, holds its charges in place: dry plastic, glass, rubber, ceramic, and dry wood. Real materials sit on a spectrum. Humid wood, dirty plastic, and skin conduct enough to ruin a static-electricity demonstration. Semiconductors, such as silicon, have conductivity controlled by impurities, temperature, and light; they are the working material of electronics, but for electrostatics problems they are usually treated according to the question asked.

In a metal, mobile charges are electrons; positive nuclei stay in the lattice. A positive metal object has lost electrons. In liquids and gases, ions of both signs may move, with identical net accounting.

There are three basic charging methods. **Friction** transfers electrons between surfaces in contact; which material gains electrons depends on their electron affinities, summarised roughly by a triboelectric series. **Conduction** charges by direct contact: touch a charged metal sphere to an identical neutral sphere and, by symmetry, each ends with half the original charge. **Induction** charges without contact: bring a charged rod near a neutral conductor, charges inside separate, connect the conductor to ground while the rod is present, remove the ground, then remove the rod. The conductor keeps a net charge opposite in sign to the rod. Induction is how a charged balloon sticks to a neutral wall: charges in the wall surface polarise, the nearer opposite charge wins because it is closer, and attraction results.

**Polarisation** is the separation or alignment of charge within a neutral object or molecule. A water molecule is a permanent electric dipole, Topic 5 and Topic 8: one end slightly negative, the other slightly positive. In many insulators an external charge distorts electron clouds, creating induced dipoles. The object remains neutral overall, yet it can be attracted to either sign of charge. That is why paper jumps to a comb whether the comb is positive or negative.

> **Misconception:** "A neutral object cannot feel an electric force." Neutral means net charge zero, not no charges inside. If positive and negative charges inside separate by even a tiny distance, the nearer charge experiences a stronger force. Neutral paper, walls, and dust are attracted to charged objects for exactly this reason.

## Charge density: preparing for continuous distributions

When charge is spread over an object, three densities are useful. **Linear charge density** λ = Q/L, unit C/m, for a rod or wire. **Surface charge density** σ = Q/A, unit C/m², for a sheet or sphere surface. **Volume charge density** ρ = Q/V, unit C/m³, for a charged solid or cloud. These are averages if the distribution is uniform; in general λ, σ, and ρ can vary with position, and total charge is an integral: Q = ∫λ dx, ∫σ dA, or ∫ρ dV. Topics 6 and 7 use λ and σ constantly. Keep the units attached; most electrostatics errors are unit or power-of-ten errors, not concept errors.

Prefixes: 1 mC = 10⁻³ C, 1 μC = 10⁻⁶ C, 1 nC = 10⁻⁹ C. Convert to coulombs before substituting; unconverted microcoulombs make Coulomb forces wrong by 10¹².

## Worked checks

**Check 1 — counting electrons.** A comb carries −50 nC. How many excess electrons is that? N = |q|/e = (50 × 10⁻⁹ C)/(1.602 × 10⁻¹⁹ C) ≈ 3.1 × 10¹¹ electrons. Units cancel, as a count must. The number is huge and the charge is tiny; both facts come from e being small. Check by magnitude: 10¹⁹ electrons would be about 1.6 C, so 10¹¹ electrons should be about 10⁻⁸ C. It matches.

**Check 2 — sharing charge.** A metal sphere at +8.0 μC touches an identical neutral sphere, then they separate. By symmetry each carries +4.0 μC. Total before: +8.0 μC. Total after: +4.0 + +4.0 = +8.0 μC. Conservation holds. If the spheres were different sizes, charge would not split equally; the larger sphere takes more, a fact capacitance will quantify later.

**Check 3 — surface density.** A sphere of radius 5.0 cm carries 2.0 μC spread over its surface. Area A = 4πr² = 4π(0.050 m)² = 0.0314 m². σ = Q/A = 2.0 × 10⁻⁶/0.0314 ≈ 6.4 × 10⁻⁵ C/m². Units: C/m², correct for σ. Limiting case: double the radius at fixed Q and σ falls by a factor of four, because area grows as r².

## Calculation exercises

1. An object has charge −3.2 μC. How many excess electrons does it carry?
2. A rod ends at +45 nC after rubbing. What is the charge of the cloth if the pair was isolated and initially neutral? How many electrons moved, and in which direction?
3. Two identical conducting spheres carry +6.0 μC and −2.0 μC. They touch and separate. Find the charge on each.
4. A wire 2.0 m long carries uniform λ = 5.0 nC/m. Find total charge. A 0.30 m section is cut off; how much charge is on it?
5. A plate 0.20 m by 0.10 m carries uniform σ = 3.0 μC/m² on one face. Find Q. What σ results if the same Q spreads over twice the area?
6. How many coulombs is the charge of 1.0 mol of electrons? Use Avogadro's number 6.022 × 10²³ mol⁻¹. This quantity is the Faraday constant; compare its size with static charges.
7. A sphere of radius 10 cm has σ = 1.0 × 10⁻⁵ C/m². Find Q.
8. An ion has charge +2e and mass about 40 atomic mass units, 1 u = 1.66 × 10⁻²⁷ kg. Find its charge in coulombs and its charge-to-mass ratio in C/kg.

## Essay prompts

1. Explain to a shopkeeper why a fuel tanker is grounded before unloading, using conservation and movement of charge. Why does the charge not simply disappear into the ground?
2. "Neutral means electrically inert." Attack this claim using polarisation and the balloon-on-wall example. Why does attraction happen for both signs of balloon charge?
3. Charge is quantised, yet engineers treat it as continuous. When is each picture the right tool? Give one case where discreteness matters and one where it is irrelevant.

## Solutions

1. N = 3.2 × 10⁻⁶/1.602 × 10⁻¹⁹ ≈ 2.0 × 10¹³ excess electrons.
2. Cloth: −45 nC. Electrons moved from rod to cloth: N = 45 × 10⁻⁹/1.602 × 10⁻¹⁹ ≈ 2.8 × 10¹¹.
3. Total +4.0 μC, split equally: +2.0 μC each. Note that contact first neutralises −2.0 μC of the +6.0 μC; the remaining +4.0 μC shares.
4. Q = λL = 5.0 × 10⁻⁹ × 2.0 = 1.0 × 10⁻⁸ C = 10 nC. Section: 5.0 × 10⁻⁹ × 0.30 = 1.5 nC.
5. A = 0.020 m², Q = 3.0 × 10⁻⁶ × 0.020 = 6.0 × 10⁻⁸ C = 60 nC. Twice the area: σ halves to 1.5 μC/m².
6. Q = 6.022 × 10²³ × 1.602 × 10⁻¹⁹ ≈ 9.65 × 10⁴ C. One mole of separated electrons is an enormous charge; chemistry moves it gradually through circuits, never as a static lump.
7. A = 4π(0.10)² = 0.126 m². Q = 1.0 × 10⁻⁵ × 0.126 = 1.26 × 10⁻⁶ C ≈ 1.3 μC.
8. q = 2 × 1.602 × 10⁻¹⁹ = 3.20 × 10⁻¹⁹ C. Mass = 40 × 1.66 × 10⁻²⁷ = 6.64 × 10⁻²⁶ kg. q/m ≈ 4.8 × 10⁶ C/kg. Large q/m is why electric fields steer ions and electrons easily.

## Summary

Charge comes in two signs, is quantised in units of e = 1.602 × 10⁻¹⁹ C, and is conserved: charging moves charge, never creates it. Conductors let charge move, insulators hold it, and neutral objects still respond through polarisation. Densities λ, σ, and ρ describe spread-out charge. You can now count elementary charges, apply conservation to sharing and grounding, and convert prefixes and densities without unit errors. Forward: Topic 2 gives the force between two charges, Coulomb's law, the quantitative core of the whole sprint.
