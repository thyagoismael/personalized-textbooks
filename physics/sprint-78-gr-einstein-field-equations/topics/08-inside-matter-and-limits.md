# Topic 8 — Inside Matter, Stellar Limits, and Where the Theory Ends

So far the sprint has lived outside masses, in the vacuum Schwarzschild geometry. But the field equations also govern the interior of stars, where T_{μν} is nonzero and pressure, density, and geometry must be solved together, each determining the others. That interior problem has a startling consequence with no Newtonian analogue: there is a maximum mass for a static star, and a maximum compactness beyond which no static configuration exists at all. Pressure, which supports a star, also gravitates, so beyond a point adding pressure to hold the star up only helps it collapse. This closing topic states the interior equations in words, draws the limits they imply, and ends by marking where general relativity itself is expected to break down — the boundary of the theory this sprint has built.

## The interior solution and the TOV equation

Inside a static spherical star, the metric takes a Schwarzschild-like form but with the mass parameter replaced by the mass enclosed within radius r, m(r), and with a time coefficient that varies with r according to the pressure. The enclosed mass grows as

$$ dm/dr = 4π r^{2} ρ(r) $$

formally as in Newton, though ρ here is total energy density divided by c^{2}. Hydrostatic equilibrium — pressure gradient balancing gravity — becomes the Tolman–Oppenheimer–Volkoff (TOV) equation,

$$ dP/dr = −G(ρ + P/c^{2})(m(r) + 4πr^{3}P/c^{2})/(r(r − 2Gm(r)/c^{2})) $$

Every correction to the Newtonian version, dP/dr = −Gρm(r)/r^{2}, is visible: ρ is augmented by P/c^{2} because pressure has energy; m(r) is augmented by 4πr^{3}P/c^{2} because pressure gravitates; and the denominator r(r − r_s(r)) strengthens gravity as compactness grows. In the Sun all three corrections are parts per million. In a neutron star they are tens of percent, and they conspire: the harder pressure pushes out, the more it weighs. Integrating the TOV equation outward from a chosen central density, with a model of how pressure depends on density (the equation of state), gives a star of definite mass and radius. Varying the central density traces a family of stars — and that family ends.

## Maximum mass and maximum compactness

For neutron stars, the mass rises with central density to a maximum, somewhere around two to three solar masses depending on the uncertain equation of state of dense nuclear matter, then turns over: beyond the maximum, configurations are unstable and collapse to black holes. The heaviest well-measured neutron stars are about 2.1–2.35 solar masses, setting a floor under the maximum; the lightest black holes found in gravitational-wave mergers sit a few solar masses above, and the gap between is an active research frontier. The existence of a maximum is a pure general-relativistic effect. Newtonian gravity with a stiff enough equation of state would let a star of any mass support itself; Einstein's equations forbid it, because the support itself gravitates.

A second, cleaner limit needs no equation of state at all. Buchdahl's theorem (1959) proves that a static spherical star with density not increasing outward must satisfy

$$ R > (9/8) r_s $$

that is, its radius must exceed nine-eighths of its Schwarzschild radius, or equivalently its surface redshift must be finite, z less than 2. For a 1.4-solar-mass star, r_s ≈ 4.13 km, so R must exceed about 4.65 km; real neutron stars, at 11–13 km, sit comfortably above the bound but within a factor of three of it. No static ball of matter, however exotic its composition, can be squeezed arbitrarily close to its horizon while remaining static: before that, pressure demands become infinite and collapse is unavoidable. The horizon is not approached by building ever denser static stars; it is reached only dynamically, by collapse, which the next sprint examines.

## The equations as a whole: what has been established

Step back. One tensor equation, with one constant fixed by Newton, has yielded: Mercury's anomalous 43 arcseconds per century; light deflection of 1.75 arcseconds at the solar limb, twice the Newtonian value; clock rates varying with height, engineered into satellite navigation; redshift of spectral lines from white dwarfs and neutron stars; a maximum neutron-star mass; and, with the cosmological constant, an accelerating universe. The same equations predict gravitational waves and black holes, the subjects of the next two sprints, and the expanding universe of the cosmology sprint. No free parameters were adjusted along the way. That unity — one equation, many domains — is the strongest argument the theory has, stronger than any single test.

It is equally important to state what the equations do not do. They do not say what matter is: T_{μν} must be supplied by other physics — fluid mechanics, electromagnetism, nuclear physics, quantum fields. They do not explain the value of Λ, or why the universe began in the smooth state cosmology requires. And they are classical: spacetime is a smooth geometry, matter a smooth source, with no quantum fluctuations of either.

## Where general relativity breaks down

Two regimes signal the theory's limits. First, singularities: inside black holes and at the beginning of the universe, the equations predict curvature growing without bound, densities and tidal forces diverging. A theory predicting its own infinities is announcing the edge of its validity. Second, the quantum regime: when curvature reaches the Planck scale — lengths near 10^{−35} m, densities near 10^{97} kg/m^{3} — quantum fluctuations of geometry itself should matter, and a quantum theory of gravity is needed. No complete, experimentally confirmed such theory exists; string theory and loop quantum gravity are the leading research programmes. Between the tested domain and the Planck scale lies an enormous range where general relativity is expected to hold and continues to be tested: strong-field binaries, gravitational-wave polarisations, the shadow of black holes, and precision clock comparisons all probe for the first crack. So far, the equation of Topic 1 stands.

> **Misconception:** With a stiff enough material, a static star of any mass and compactness could be built, holding itself up against gravity. In general relativity pressure gravitates, so support adds to the load: there is a maximum neutron-star mass, and Buchdahl's theorem bounds compactness for any static star regardless of composition. A second error is treating singularities as physical predictions of infinite density; they are better read as the classical theory signalling where it ceases to apply and quantum gravity must take over.

## Worked examples

**Example 1 — TOV corrections in the Sun versus a neutron star.** At the Sun's centre, P/c^{2} ≈ 2.5×10^{16}/9×10^{16} ≈ 0.28 kg/m^{3} against ρ ≈ 1.5×10^{5} kg/m^{3}: a correction of 2×10^{−6}. In a neutron-star core with ρ = 10^{18} kg/m^{3} and P = 10^{34} Pa, P/c^{2} ≈ 1.1×10^{17} kg/m^{3}, an 11 percent correction to the density term alone, with comparable corrections in the other factors. Newtonian stellar structure is excellent for the Sun and inadequate for neutron stars.

**Example 2 — Buchdahl bound and surface redshift.** At the Buchdahl limit R = (9/8)r_s, the surface clock factor is √(1 − r_s/R) = √(1 − 8/9) = 1/3, so z = 3 − 1 = 2. A static star's surface light can be redshifted by at most a factor of three in wavelength. A 1.4-solar-mass neutron star with R = 12 km has z ≈ 0.24, far below the bound; an object observed with surface z above 2 could not be a static star at all.

**Example 3 — Planck density.** The Planck length is about 1.6×10^{−35} m and the Planck mass about 2.2×10^{−8} kg, giving a density near 2.2×10^{−8}/(1.6×10^{−35})^{3} ≈ 5×10^{96} kg/m^{3}. Nuclear density is about 2.8×10^{17} kg/m^{3}. The ratio is about 10^{79}: quantum-gravity effects are expected only at densities seventy-nine orders of magnitude beyond anything in a neutron star, which is why classical general relativity can be trusted throughout astrophysics as currently observed.

## Exercises

1. For a 2.0-solar-mass neutron star, compute r_s and the Buchdahl minimum radius. If its actual radius is 12 km, compute its surface redshift z.
2. In the TOV equation, identify the three relativistic corrections to Newtonian hydrostatic equilibrium and estimate each one's fractional size at the centre of the Sun.
3. A hypothetical static star has surface redshift z = 1.5. Is it allowed by Buchdahl's theorem? What is R/r_s? What if z = 2.5?
4. The heaviest measured neutron star is about 2.35 solar masses. What does its existence imply about the equation of state, and what would a confirmed 3.5-solar-mass pulsar imply?
5. Compute the compactness GM/(Rc^{2}) for a 1.4-solar-mass, 12 km neutron star and for the same mass at the Buchdahl radius. Express the Buchdahl compactness as a fraction.
6. State two regimes where general relativity is expected to break down, and the physical reason in each case.

### Solutions

1. r_s = 2.0 × 2.95 km = 5.91 km. Buchdahl minimum R = (9/8) × 5.91 ≈ 6.65 km. At R = 12 km, r_s/R ≈ 0.492, 1 + z = 1/√(1 − 0.492) = 1/0.713 ≈ 1.403, so z ≈ 0.40.
2. Corrections: ρ → ρ + P/c^{2}; m(r) → m(r) + 4πr^{3}P/c^{2}; denominator r^{2} → r(r − 2Gm(r)/c^{2}). At the Sun's centre P/(ρc^{2}) ≈ 2×10^{−6}, and compactness terms are of order GM/(Rc^{2}) ≈ 2×10^{−6}: all corrections are parts per million.
3. z = 1.5 gives 1 + z = 2.5, so √(1 − r_s/R) = 0.4, 1 − r_s/R = 0.16, R/r_s = 1/0.84 ≈ 1.19, which exceeds 9/8 = 1.125: allowed, barely. z = 2.5 exceeds the maximum z = 2: forbidden for any static star.
4. It requires the dense-matter equation of state to be stiff enough to support 2.35 solar masses against the TOV limit, ruling out soft models. A 3.5-solar-mass pulsar would push the maximum above most current equation-of-state predictions, forcing very stiff matter or new physics.
5. GM/(Rc^{2}) = r_s/(2R) = 4.13/24 ≈ 0.172. At the Buchdahl radius R = (9/8)r_s, compactness = 1/(2 × 9/8) = 4/9 ≈ 0.444, the maximum for a static star.
6. Singularities inside black holes and at the cosmic beginning, where predicted curvature diverges; and the Planck regime, where quantum fluctuations of geometry should become important and a quantum theory of gravity is required.

## Essay prompts

1. "Pressure supports a star, yet pressure also gravitates." Develop this into an explanation of the maximum neutron-star mass and Buchdahl's theorem, and contrast with what Newtonian gravity permits.
2. One equation with no free parameters accounts for Mercury, light bending, satellite clocks, and stellar limits. Assess the strength of this unity as evidence, and state clearly where the theory is expected to fail and why.
