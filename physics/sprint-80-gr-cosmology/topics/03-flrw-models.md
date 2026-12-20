# Topic 3 — FLRW Models: A Homogeneous, Isotropic Universe

General relativity relates the geometry of spacetime to its matter and energy content. Applying it to the whole universe requires a model of that content and geometry simple enough to solve. The FLRW models — named for Friedmann, Lemaître, Robertson, and Walker — are that model: they assume the universe, smoothed over sufficiently large scales, is the same everywhere and in every direction, and they describe its expansion with a single function of time, the scale factor. Almost everything in this sprint is a consequence of this framework plus an inventory of what the universe contains.

## The cosmological principle

The **cosmological principle** states that on large enough scales the universe is **homogeneous** (the same at every location) and **isotropic** (the same in every direction). This is false on small scales — stars, galaxies, and clusters are gross inhomogeneities — but becomes accurate when averaged over regions hundreds of millions of light-years across. Galaxy surveys show structure (filaments, walls, voids) up to scales of roughly 100–300 Mpc, beyond which the distribution approaches uniformity. The microwave background is isotropic to one part in 100,000 once our own motion is subtracted, strong evidence that the early universe was extremely smooth.

Isotropy around us alone would permit a spherically symmetric universe centred on us. Homogeneity follows if we add the Copernican assumption that our location is not special: if every observer sees isotropy, the universe must be homogeneous. The FLRW models are the most general spacetimes satisfying both properties.

## The FLRW metric

The geometry is captured by the **FLRW metric**, which gives the spacetime interval ds between nearby events:

$$ ds² = −c² dt² + a(t)² [dr² / (1 − k r²) + r² dΩ²] $$

Here t is **cosmic time**, the time kept by comoving observers (those moving only with the expansion); r is a comoving radial coordinate; dΩ² abbreviates the angular part; and a(t) is the **scale factor**. We conventionally set a = 1 today (a₀ = 1), so a = 0.5 means all comoving separations were half their present proper size. The constant k describes spatial curvature: k = +1 for positively curved, spherical space (finite volume, no edge); k = 0 for flat, Euclidean space; k = −1 for negatively curved, hyperbolic space. Observations indicate the universe is very close to flat, |Ω_k| below about 0.005 in the notation of Topic 4, so we mostly use k = 0.

Note what the metric says: spatial distances are a(t) times comoving coordinate distances. A galaxy at fixed comoving coordinate r has proper distance a(t) × (comoving distance) from us, growing purely because a grows. Light travels along ds² = 0, which is how the distance formulas of Topic 2 are derived.

## The Hubble parameter

The expansion rate at time t is the **Hubble parameter**:

$$ H(t) = (da/dt) / a $$

Today's value is the Hubble constant, H(t₀) = H₀. H is not constant over cosmic history: it was much larger in the past (the early universe expanded far faster in fractional terms) and decreases with time in most models, even when expansion accelerates. "Acceleration" refers to the second derivative: expansion accelerates when d²a/dt² > 0, meaning the recession velocity of a given comoving galaxy increases, even though H itself may fall. Keeping H(t), da/dt, and d²a/dt² conceptually separate prevents most confusions in popular accounts.

## A short history of a(t)

In the standard model the scale factor behaves as follows. It begins near zero at the Big Bang, 13.8 billion years ago — "near" because general relativity itself is expected to break down at extremely early times, before about 10⁻⁴³ s, where quantum gravity should take over. Expansion is initially decelerating under the gravity of radiation and then matter. About 5 billion years ago, dark energy began to dominate and expansion started accelerating (Topic 8). In the future, a(t) grows ever faster, approaching exponential growth if dark energy is a cosmological constant.

Simple exact solutions illustrate the possibilities. A flat universe containing only matter has a(t) ∝ t^(2/3). Only radiation: a(t) ∝ t^(1/2). Only a cosmological constant: a(t) ∝ exp(Ht) with H constant — de Sitter space. The real universe passes through radiation-like, then matter-like, then Lambda-like behaviour in sequence, because the components dilute at different rates (Topic 4).

## Cosmic time and simultaneity

FLRW models come with a natural notion of "now" across the universe: surfaces of constant cosmic time t, on which density and temperature are uniform. This does not contradict relativity's relativity of simultaneity; it reflects the symmetry of this particular solution. Comoving observers everywhere agree on cosmic time by measuring, for example, the microwave background temperature, which is a universal clock: T = 2.725 K / a. When we say the universe is 13.8 billion years old, we mean cosmic time elapsed since a ≈ 0, as measured by comoving clocks like our own (approximately — our peculiar motion and local gravity make tiny corrections).

## Why symmetry is such a powerful assumption

It is worth pausing on how much work the cosmological principle does. Without it, Einstein's equations for the universe would be hopelessly general: density and geometry could vary arbitrarily from place to place, and no finite set of observations could pin down the whole. With homogeneity and isotropy, the entire large-scale geometry collapses to one function a(t) and one curvature constant, and the matter content to a few densities and pressures. That drastic simplification is what makes cosmology a quantitative science rather than a catalogue. It is also falsifiable: had surveys found density rising systematically in one direction, FLRW models would have failed. Instead, every deeper survey has found the universe smoother on large scales. The pattern is familiar from thermodynamics: a gas is not literally uniform molecule by molecule, yet pressure and temperature describe it superbly, and fluctuations around the average carry additional information. FLRW cosmology is the thermodynamics of the universe, with perturbations as its statistical mechanics.

> **Misconception:** The FLRW model assumes the universe is literally smooth, so galaxy formation contradicts it. The model describes the average, large-scale behaviour; small departures from smoothness — density fluctuations of order 10⁻⁵ in the early universe — grow under gravity into galaxies and clusters, and are studied as perturbations on the FLRW background. A second misconception: a(t) = 0 means the universe was a point in pre-existing space. In the model, space itself is described by the metric; a → 0 is the limit where all comoving separations shrink to zero, not an explosion into surrounding emptiness. What, if anything, preceded or replaces that limit is an open question in quantum gravity.

## Worked examples

**Example 1 — Temperature as a clock.** The microwave background temperature scales as T = T₀/a with T₀ = 2.725 K. At recombination, T ≈ 3,000 K, so a = 2.725/3,000 ≈ 9.1 × 10⁻⁴, corresponding to z = 1/a − 1 ≈ 1,100, matching the observed z ≈ 1090. During nucleosynthesis (Topic 6), T ≈ 10¹⁰ K, so a ≈ 2.7 × 10⁻¹⁰: the observable universe was then about 46 billion light-years × 2.7 × 10⁻¹⁰ ≈ 12 light-years across — roughly the size of the region containing the nearest few stars today, compressed to stellar-core temperatures and far higher densities.

**Example 2 — Matter-only universe.** If a ∝ t^(2/3), then H = (da/dt)/a = 2/(3t). Setting H = H₀ today gives age t₀ = 2/(3H₀) = (2/3) × 14.0 Gyr ≈ 9.3 Gyr for H₀ = 70 — too young, since the oldest stars are about 12–13 billion years old. This was a historical argument against a matter-only flat universe and one reason dark energy, which lengthens the age for a given H₀, fits better: the standard model gives 13.8 Gyr.

**Example 3 — Recession velocity from the metric.** A galaxy at comoving distance χ has proper distance D = aχ, so its recession velocity is dD/dt = (da/dt)χ = H D — Hubble's law, now derived rather than assumed, valid at any distance with H = H(t). For D = 6,000 Mpc today, v = 70 × 6,000 = 420,000 km/s = 1.4c. The galaxy is at rest in comoving coordinates; the superluminal number is growth of proper distance, permitted as discussed in Topic 2.

## Exercises

1. At what scale factor and redshift was the microwave background temperature 27.25 K? 272.5 K? What were typical conditions at the latter epoch in broad terms?
2. For a radiation-only flat universe, a ∝ t^(1/2). Derive H(t) and the age in terms of H₀. Why is this age even more discrepant with stellar ages than the matter-only value?
3. A galaxy is at comoving distance 1,000 Mpc. Compute its proper distance and recession velocity today, and when a was 0.5 (using H at that epoch ≈ 120 km/s/Mpc for the standard model; note the recession velocity then).
4. Explain why surfaces of constant cosmic time do not violate special relativity, and how a comoving observer could in principle determine cosmic time locally.
5. If spatial curvature were positive (k = +1), what would happen to the total volume of space, and to the paths of initially parallel light rays? What do observations say about k?
6. The density fluctuation amplitude at recombination was about 10⁻⁵. Roughly how large must fluctuations grow to form galaxies (nonlinear, amplitude ~1), and why does this require dark matter (preview of Topic 7)?

### Solutions

1. a = T₀/T: 27.25 K → a = 0.1, z = 9; 272.5 K → a = 0.01, z = 99. At z = 99 the universe was about 17 million years old (standard model), dark, with neutral gas beginning to collapse into the first structures; no stars yet.
2. H = (da/dt)/a = 1/(2t), so t₀ = 1/(2H₀) ≈ 7.0 Gyr for H₀ = 70. Radiation decelerates expansion more strongly (pressure adds to gravity), so extrapolating today's rate backward reaches a = 0 sooner. The real universe was radiation-dominated only briefly, so this model never applied to the whole history.
3. Today D = 1,000 Mpc, v = 70,000 km/s ≈ 0.23c. At a = 0.5, D = 500 Mpc and v = H D ≈ 120 × 500 = 60,000 km/s. Interesting: recession velocity was smaller then despite larger H, because the galaxy was closer; with late acceleration it grows again in future.
4. Relativity forbids a preferred frame in the laws of physics, not in a particular solution. The matter distribution itself defines comoving frames and cosmic time; any observer can measure the local CMB temperature T and infer a = T₀/T, hence cosmic time via the model.
5. Positive curvature means finite volume without boundary (like the surface of a sphere, one dimension up) and initially parallel rays converge. Observations constrain the universe to be flat within about half a percent, so if curved, the curvature radius is far larger than the observable universe.
6. Growth factor needed ~10⁵. Baryonic fluctuations could not grow before recombination (coupled to photons), leaving only a factor of about 1,000 in scale factor since then — insufficient. Dark matter fluctuations, decoupled from photons, began growing earlier and provided the gravitational wells baryons later fell into.

## Essay prompts

1. The cosmological principle is an assumption elevated to a working principle. What evidence supports it, on what scales does it fail, and what would cosmology look like if our location were genuinely special?
2. "The universe has no centre and no edge, yet it expanded from a hot dense state." Explain how both halves are consistent in FLRW models, distinguishing the observable universe from the whole universe.
