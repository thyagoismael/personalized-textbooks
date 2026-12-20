# Topic 2 — Redshift, Distances, and Lookback Time

Topic 1 treated redshift as a speedometer. That works nearby, but the most interesting galaxies are not nearby: we routinely observe galaxies at z = 1, 2, or higher, and the cosmic microwave background comes from z ≈ 1090. At those redshifts the simple formulas break, and several different notions of "distance" — which coincide locally — come apart. This topic builds the correct picture: redshift measures how much the universe has expanded since the light was emitted, distances must be defined by how they are measured, and looking far away is literally looking back in time.

## Cosmological redshift

In an expanding universe, a photon's wavelength stretches in proportion to the scale factor a(t), the number that tracks how large a given comoving separation has become (Topic 3 defines it properly). If light is emitted when the scale factor is a_emit and observed today when it is a₀, then

$$ 1 + z = a₀ / a_emit $$

This is the fundamental relation. A galaxy at z = 1 emitted its light when the universe was half its present size; at z = 3, when it was one quarter; the microwave background at z ≈ 1090 was emitted when the universe was about one eleven-hundredth of its present scale. Redshift is therefore a direct measurement of the expansion factor, and only indirectly — through a model of the expansion history — a distance or an age.

Contrast this with the special-relativistic Doppler shift, 1 + z = √((1 + β)/(1 − β)) for a source receding at β = v/c through static space. For small z both formulas give v ≈ cz, which is why they are confused. For z = 1, the Doppler formula gives β = 0.6, while the cosmological interpretation says the scale factor doubled during the light's journey, and the galaxy's present recession velocity in the standard model is actually greater than c. Neither number is "the velocity" in a naive sense; the cosmological one is the physically meaningful description, because the galaxy is (to good approximation) at rest in its local comoving frame and space expanded around it.

## Comoving coordinates

Cosmologists separate expansion from local motion using **comoving coordinates**: each galaxy that moves only with the expansion keeps a fixed comoving coordinate, like a fixed grid reference on an expanding map, while its physical (proper) distance from us grows as a(t) times the comoving distance. Peculiar velocities are motions relative to the comoving grid. This is why we say galaxies are not, in general, flying through space: their comoving positions barely change, and the growth of proper distance is the growth of a(t).

## Three distances that matter

Because space expands while light travels, "how far away is that galaxy?" has several defensible answers, each tied to a measurement:

- **Luminosity distance** d_L, defined so that observed flux F and intrinsic luminosity L obey F = L/(4π d_L²). This is what standard candles measure. Expansion dims light twice over — each photon loses energy by (1 + z) and photons arrive at a rate reduced by (1 + z) — giving d_L = (1 + z) × (comoving distance) in a flat universe.
- **Angular diameter distance** d_A, defined so that an object of physical size L subtending angle θ satisfies L = d_A θ. Because the object was closer when its light left, d_A = (comoving distance)/(1 + z). A striking consequence: angular size does not shrink forever with redshift. Beyond z ≈ 1.5, objects of fixed physical size start to appear larger again, because they were so much closer at emission.
- **Comoving distance**, the present-day proper distance to the object (in a flat model), equal to √(d_L d_A) by the relations above. This "where is it now" distance can exceed c times the age of the universe, because space expanded while the light travelled.

The ratio d_L/d_A = (1 + z)² is a clean, testable prediction of expanding-space cosmology, confirmed by observations.

## Lookback time and the observable universe

Light travels at finite speed, so distant objects are seen as they were. The **lookback time** is the time between emission and reception. For nearby galaxies it is roughly d/c; for distant ones it must be computed from the expansion history. In the standard model: a galaxy at z = 1 is seen as it was about 7.8 billion years ago, when the universe was about 6.0 billion years old; at z = 2, lookback is about 10.3 billion years; the microwave background, z ≈ 1090, has a lookback of essentially the full 13.8 billion years, emitted 380,000 years after the Big Bang.

The most distant matter we can see emitted its light 13.8 billion years ago, yet its present comoving distance is about 46 billion light-years (14,000 Mpc), because space expanded during the journey. The observable universe is therefore a sphere about 93 billion light-years across — much larger than twice 13.8 billion. This is not a contradiction and involves no motion faster than light through local space: at every point of its journey, the light moved at c relative to local comoving observers, but the space behind it kept expanding.

Beyond the observable universe lies more universe we cannot see, because light from there has not had time to reach us. Whether the whole universe is finite or infinite is unknown; the observable part is all that is directly accessible.

## The distance ladder

How are distances actually measured across these scales? By a **distance ladder** of overlapping methods, each calibrated by the previous: parallax for nearby stars (accurate to thousands of parsecs with space telescopes); Cepheid variables, whose period–luminosity relation reaches tens of megaparsecs; Type Ia supernovae, standardizable by their light-curve shape, reaching across the observable universe; and, for the early universe, the sound horizon imprinted on the microwave background and on galaxy clustering, a standard ruler of about 147 Mpc. Each rung carries systematic uncertainties, which is why the Hubble tension of Topic 1 is hard to resolve: the local ladder and the early-universe ruler disagree by about 8 percent in H₀, more than either side's claimed errors.

> **Misconception:** "The most distant galaxies are 13.8 billion light-years away, because the universe is 13.8 billion years old." The light travelled for 13.8 billion years, but the emitting matter is now about 46 billion light-years away; expansion stretched the separation during the journey. The reverse error is also common: concluding that recession faster than c violates relativity. Recession velocity is the rate of growth of proper distance between comoving observers, not a velocity through local space, and special relativity's limit applies only to the latter.

## Worked examples

**Example 1 — Scale factor from redshift.** A quasar at z = 6.0: 1 + z = 7, so its light was emitted when a was 1/7 ≈ 0.143 of today's value. In the standard model that corresponds to a universe about 0.9 billion years old — less than a billion years after the Big Bang, yet the quasar already hosts a black hole of a billion solar masses, a genuine puzzle for structure formation.

**Example 2 — Doppler versus cosmological.** For z = 1, the special-relativistic Doppler formula gives β = ((1+z)² − 1)/((1+z)² + 1) = (4 − 1)/(4 + 1) = 0.6, so v = 0.6c. The naive v = cz gives v = c, already absurd. In the standard cosmological model the galaxy's present recession velocity is about 1.5c, its comoving distance is about 3,300 Mpc, and its lookback time is 7.8 Gyr. Three different "speeds" — only the expansion interpretation is consistent.

**Example 3 — Luminosity and angular diameter distances.** A galaxy at z = 1 has comoving distance 3,300 Mpc. Then d_L = (1+z) × 3,300 = 6,600 Mpc and d_A = 3,300/2 = 1,650 Mpc. A galaxy 30 kpc across subtends θ = L/d_A = 0.030/1,650 rad ≈ 1.8 × 10⁻⁵ rad ≈ 3.7 arcseconds. Its flux is that of an identical galaxy at 6,600 Mpc in static space — four times dimmer than the comoving distance alone would suggest, the extra (1+z)² factor.

## Exercises

1. Compute the scale factor at emission, as a fraction of today's, for z = 0.5, 2, 9, and 1090.
2. A spectral line emitted at 121.6 nm (hydrogen Lyman-alpha) is observed at 486.4 nm. What is z? In what part of the spectrum is the observed line?
3. Using the Doppler formula, find β for z = 2 and z = 9. Why do cosmologists reject these as descriptions of the galaxies' motion?
4. A standard candle at z = 1 has d_L = 6,600 Mpc. By what factor is its flux reduced compared with the same candle at comoving distance 3,300 Mpc in a static universe? Account for the two physical causes.
5. An object 10 kpc across is observed at z = 2, where the comoving distance is about 5,200 Mpc. Compute d_A and its angular size in arcseconds. Compare with the same object at z = 1 from Example 3 and comment.
6. The particle horizon is 46 billion light-years away now. Light from it left 13.8 billion years ago. Explain in a few sentences how both numbers can be true without anything exceeding c locally.

### Solutions

1. a_emit/a₀ = 1/(1+z): z = 0.5 → 0.667; z = 2 → 0.333; z = 9 → 0.100; z = 1090 → 9.2 × 10⁻⁴.
2. 1 + z = 486.4/121.6 = 4.0, so z = 3.0. 486 nm is visible blue-green light; ultraviolet Lyman-alpha from distant galaxies is routinely observed with optical telescopes for exactly this reason.
3. β = ((1+z)²−1)/((1+z)²+1): z = 2 → (9−1)/(9+1) = 0.80; z = 9 → (100−1)/(100+1) ≈ 0.98. Cosmologists reject these because the galaxies are essentially at rest in comoving coordinates; the redshift accumulated from expansion along the photon's path, and present recession velocities can exceed c, which no Doppler velocity can.
4. Flux scales as 1/d_L², so the reduction factor is (3,300/6,600)² = 1/4. One factor of (1+z) = 2 comes from each photon's energy being redshifted; the other from the arrival rate of photons being slowed by time dilation.
5. d_A = 5,200/3 ≈ 1,733 Mpc. θ = 0.010/1,733 ≈ 5.8 × 10⁻⁶ rad ≈ 1.2 arcseconds. At z = 1 a 30 kpc object gave 3.7 arcseconds, i.e. 1.23 arcseconds per 10 kpc — nearly the same. Angular size bottoms out near z ≈ 1.5 and then grows, as predicted.
6. The emitting matter was much closer when the light left, and space expanded while the light travelled, carrying the source to its present 46-billion-light-year distance. At each instant the light moved at c past local comoving observers; the extra distance is growth of space itself, not motion through space.

## Essay prompts

1. "Distance" in cosmology splits into luminosity, angular-diameter, and comoving distances that agree locally but diverge at high z. Explain why this splitting is unavoidable in an expanding universe, and what observation would falsify the predicted relation d_L/d_A = (1+z)².
2. We see the universe as it was, never as it is. Discuss how this lookback affects cosmology as a science: what can we know about the present-day distant universe, and what must be inferred rather than observed?
