# Topic 1 — The Expanding Universe and Hubble's Law

In the 1920s astronomers settled a basic question: are the fuzzy spiral nebulae clouds inside our own Milky Way, or separate galaxies far beyond it? Edwin Hubble's distance measurements to the Andromeda nebula, using Cepheid variable stars whose period reveals their luminosity, placed it far outside the Milky Way. At the same time, spectra of distant galaxies showed their familiar spectral lines shifted toward longer, redder wavelengths. In 1929 Hubble combined distances and redshifts and found a simple pattern: the farther a galaxy is, the larger its redshift, in direct proportion. That proportionality is the observational foundation of modern cosmology. It says the universe is not static. On the largest scales, space itself is expanding, and galaxies are carried apart by that expansion.

## Redshift and recession

When light from a galaxy reaches us, we compare the wavelengths of known atomic transitions — for example the hydrogen-alpha line, emitted at 656.3 nm in the laboratory — with the wavelengths actually observed. The **redshift** z is defined by

$$ z = (λ_obs − λ_emit) / λ_emit $$

so that λ_obs = (1 + z) λ_emit. A galaxy with z = 0.1 has every spectral line stretched by ten percent. For small z, this looks like an ordinary Doppler shift from a source receding at speed v ≈ cz, and that approximation is useful nearby. It is not the correct interpretation at large z, as Topic 2 explains: cosmological redshift is the stretching of light's wavelength by expanding space during its journey, not simply motion through static space. Still, astronomers often quote a **recession velocity** v = cz for nearby galaxies, with the understanding that it is a convenient shorthand.

**Hubble's law** states that recession velocity is proportional to distance d:

$$ v = H₀ d $$

The constant H₀, the **Hubble constant**, is the present-day expansion rate. Its units, kilometres per second per megaparsec, say how much faster a galaxy recedes for each extra megaparsec of distance. One parsec is 3.26 light-years; one megaparsec (Mpc) is about 3.26 million light-years. Current measurements cluster near H₀ ≈ 70 km/s/Mpc, though two careful methods disagree somewhat: measurements of the early universe, chiefly from the cosmic microwave background, give about 67.4 km/s/Mpc, while local distance-ladder measurements using Cepheids and supernovae give about 73 km/s/Mpc. This disagreement, the **Hubble tension**, is an open problem. In this sprint we use H₀ = 70 km/s/Mpc for arithmetic unless stated otherwise, and we keep in mind an uncertainty of roughly five percent.

## What expansion means

Hubble's law has a property that puzzled early readers: every galaxy appears to recede from us, and faster the farther away it is. Does that put us at the centre? No. Consider dots drawn on a rubber sheet that is stretched uniformly, or raisins in rising dough. From any one raisin, all others move away, with speed proportional to separation, because each interval of dough between raisins grows by the same fraction. Uniform expansion looks the same from every location. There is no centre of expansion within space; the expansion is a change in the scale of space itself, described quantitatively by the scale factor a(t) in Topic 3.

Equally important is what does not expand. Atoms, planets, stars, and galaxies are bound systems held together by electromagnetic or gravitational forces; their sizes are set by those forces, not by the cosmic scale factor. Even galaxy clusters, the largest gravitationally bound structures, do not expand. Expansion is measurable only between objects not bound to each other, on scales of millions of light-years and up. The Andromeda galaxy, 2.5 million light-years away, is actually approaching us at about 110 km/s because the local gravitational attraction within our Local Group overwhelms the tiny Hubble flow at that distance: H₀d for d ≈ 0.77 Mpc is only about 54 km/s.

## The Hubble time and Hubble distance

Because H₀ has units of inverse time, its reciprocal is a timescale, the **Hubble time**:

$$ t_H = 1 / H₀ $$

For H₀ = 70 km/s/Mpc, converting megaparsecs to kilometres (1 Mpc = 3.086 × 10¹⁹ km) gives t_H ≈ 4.41 × 10¹⁷ s ≈ 14.0 billion years. If galaxies had always receded at today's rate, they would all have been together one Hubble time ago. The true age of the universe, 13.8 billion years, is close to this number because two effects nearly cancel: gravity slowed the expansion early on, which makes the universe younger than t_H, while recent acceleration makes it older than a purely decelerating model would give. The closeness is partly coincidence, but the order of magnitude is no accident: H₀ sets the age scale of the universe.

Multiplying by the speed of light gives the **Hubble distance** c/H₀ ≈ 4,280 Mpc ≈ 14.0 billion light-years. Galaxies beyond this distance recede, in the expansion sense, faster than light. That does not violate relativity, because recession velocity is not motion through local space; no galaxy overtakes a light beam in its own neighbourhood. Topic 2 returns to this point, which is essential for understanding how we can see galaxies whose present distance exceeds 14 billion light-years.

## Evidence beyond Hubble's original data

Hubble's 1929 sample was small and his distances were later found to be systematically too small — his H₀ was about 500 km/s/Mpc, seven times the modern value, because two different types of Cepheid had been confused. The law itself survived every improvement. Modern confirmations include: Type Ia supernovae, standardizable candles visible across billions of light-years, which trace the expansion history and revealed its acceleration (Topic 8); the cosmic microwave background, whose temperature and structure match a hot, dense, expanding early universe (Topic 5); and the observed abundances of light elements, matching predictions for nuclear reactions in the first minutes (Topic 6). A static universe would need separate explanations for each of these. Expansion explains all of them with one framework.

There is also a direct check that expansion is real and not, say, light losing energy en route ("tired light"). In an expanding universe, distant events should appear slowed down by the factor (1 + z): a supernova at z = 1 should evolve, as we watch it, at half speed. Observations of distant Type Ia supernovae confirm exactly this time dilation. Tired-light models predict no such effect and are ruled out.

> **Misconception:** The Big Bang was an explosion at a point in space, and galaxies are flying outward from that point like shrapnel, with us near the centre. In the standard model there is no centre and no edge: space expanded everywhere, and every observer sees distant galaxies recede. A related error is that expansion stretches everything, including rulers and atoms, so it should be unmeasurable. Bound systems do not expand; only the separations between unbound objects grow, which is why the effect is seen between galaxies but not within them.

## Worked examples

**Example 1 — Distance from redshift.** A galaxy has z = 0.05. Its recession velocity is approximately v = cz = (3.00 × 10⁵ km/s)(0.05) = 15,000 km/s. Hubble's law gives d = v/H₀ = 15,000/70 ≈ 214 Mpc, about 700 million light-years. The small-z approximation is good here; corrections are of order z², a few tenths of a percent.

**Example 2 — Hubble time.** Compute 1/H₀ for H₀ = 70 km/s/Mpc. Convert: H₀ = 70 km/s per 3.086 × 10¹⁹ km, so 1/H₀ = 3.086 × 10¹⁹/70 s = 4.41 × 10¹⁷ s. Dividing by 3.156 × 10⁷ s/yr gives 1.40 × 10¹⁰ yr, or 14.0 billion years. If H₀ were 67.4, the Hubble time would be 14.0 × 70/67.4 ≈ 14.5 billion years; if 73, about 13.4 billion years. The Hubble tension thus translates directly into a few-percent age uncertainty.

**Example 3 — Local Group check.** Andromeda is 0.77 Mpc away. The Hubble flow there is H₀d = 70 × 0.77 ≈ 54 km/s of recession. Its observed radial velocity is about −110 km/s (approaching). The difference, roughly −164 km/s, is its **peculiar velocity** — motion due to local gravity — superposed on the expansion. Peculiar velocities of a few hundred km/s are typical, which is why Hubble's law is clean only for galaxies far enough that H₀d greatly exceeds a few hundred km/s, say beyond 50 Mpc.

## Exercises

1. A galaxy shows hydrogen-alpha (656.3 nm) observed at 722.0 nm. Compute z, the approximate recession velocity, and the Hubble-law distance for H₀ = 70 km/s/Mpc.
2. A galaxy cluster is 100 Mpc away. What recession velocity does Hubble's law predict? If its measured velocity is 7,300 km/s, what peculiar velocity is implied?
3. Compute the Hubble time and Hubble distance for H₀ = 67.4 and for H₀ = 73 km/s/Mpc. Compare with the age of the universe, 13.8 billion years.
4. Two galaxies are separated by 10 Mpc. How fast does their separation grow? If the expansion rate stayed constant, how long until their separation doubles? (Hint: the doubling time is ln 2 / H₀ only if growth is exponential; first try the linear estimate and comment.)
5. A supernova at z = 0.5 brightens and fades over 20 days in its own rest frame. Over what period do we observe the same evolution? What would a tired-light model predict?
6. Explain quantitatively why the Moon does not recede from Earth due to cosmic expansion, given that H₀d at the Moon's distance (3.84 × 10⁵ km) is utterly negligible compared with orbital velocities. Compute H₀d in m/s.

### Solutions

1. z = (722.0 − 656.3)/656.3 = 65.7/656.3 ≈ 0.100. v ≈ cz ≈ 30,000 km/s. d = 30,000/70 ≈ 429 Mpc ≈ 1.40 billion light-years.
2. v = 70 × 100 = 7,000 km/s. The measured excess, 300 km/s, is the line-of-sight peculiar velocity — typical for a cluster in a gravitational potential well.
3. t_H scales as 1/H₀: for 67.4, t_H = 14.0 × 70/67.4 ≈ 14.5 Gyr and c/H₀ ≈ 4,450 Mpc; for 73, t_H ≈ 13.4 Gyr and c/H₀ ≈ 4,110 Mpc. The true age 13.8 Gyr lies between, consistent with early deceleration plus late acceleration.
4. Separation grows at H₀ × 10 Mpc = 700 km/s. Linear extrapolation: to grow by another 10 Mpc = 3.086 × 10²⁰ km at 700 km/s takes 4.41 × 10¹⁷ s = 14.0 Gyr, the Hubble time. In reality H changes with time; with constant H (exponential expansion) the doubling time would be ln 2/H₀ ≈ 9.7 Gyr.
5. Observed duration = (1 + z) × 20 days = 30 days. Tired light predicts 20 days, since photons merely lose energy. Observations match the 30-day prediction, confirming expansion.
6. H₀ = 70 km/s/Mpc = 2.27 × 10⁻¹⁸ s⁻¹. At d = 3.84 × 10⁸ m, H₀d = 8.7 × 10⁻¹⁰ m/s, under a millimetre per year — and even this formal number does not apply, because the Earth–Moon system is gravitationally bound and its size is set by orbital dynamics, not by the scale factor.

## Essay prompts

1. "Every galaxy recedes from us, so we must be at the centre." Refute this carefully using the raisin-bread or rubber-sheet picture, and explain what Hubble's law would look like to an observer in a galaxy 500 Mpc away.
2. The Hubble tension is a disagreement of about 8 percent between two measurement methods. Explain why such a small discrepancy matters for cosmology, what it could indicate, and how you would decide whether it is new physics or unrecognized systematic error.
