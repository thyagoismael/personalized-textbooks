# Topic 7 — Weak, Einstein, and Strong Equivalence

"The equivalence principle" is really a family of statements of increasing strength. Keeping them apart matters, because experiments test different members, theories can satisfy some and violate others, and the step from the weakest to the strongest is the step from a curiosity about falling bodies to a theory of spacetime. This topic defines the three standard versions, shows what each forbids, and explains how the locality caveat — tidal effects — fits without contradiction.

## The weak equivalence principle (WEP)

The **weak equivalence principle**, also called universality of free fall, states: the trajectory of a freely falling test body depends only on its initial position and velocity, not on its composition or internal structure. Equivalently m_g = m_i for all materials; equivalently η = 0 (Topic 2). "Test body" means small enough that its own gravity and tidal coupling to its size are negligible, and uncharged, so non-gravitational forces do not intrude. WEP is what Galileo, Newton, Eötvös, and MICROSCOPE test, now at the 10⁻¹⁵ level. It is a statement about falling objects only; it says nothing directly about clocks or light.

## The Einstein equivalence principle (EEP)

The **Einstein equivalence principle** adds two requirements:

- **Local Lorentz invariance:** the outcome of any local non-gravitational experiment is independent of the velocity of the freely falling laboratory in which it is performed. A falling cabin is a special-relativistic inertial frame, full stop: light speed isotropic, particle physics standard.
- **Local position invariance:** the outcome of any local non-gravitational experiment is independent of where and when in the universe the laboratory sits. Atomic spectra, clock rates relative to each other, and constants of nature do not depend on the local gravitational potential.

Together with WEP, these say: in a sufficiently small freely falling laboratory, physics is exactly special relativity, everywhere and always. Gravitational redshift (Topic 5) follows from EEP, as does the universality of clock slowing (Topic 6): if two different clock types slowed by different fractions in a potential, comparing them would reveal the potential locally, violating position invariance. Experiments test EEP by looking for variations of fundamental constants with potential (as Earth orbits, the Sun's potential at Earth varies annually by about 3 percent of GM_sun/(r c²) ≈ 10⁻⁸, i.e. ΔΦ/c² ~ 3 × 10⁻¹⁰ over the year — atomic clocks bound any resulting constant drift tightly), by Hughes–Drever-type tests of Lorentz invariance, and by redshift measurements themselves.

A theory satisfying EEP is called a **metric theory**: gravity is described by a spacetime metric, test bodies follow its geodesics, and local physics is special-relativistic. General relativity is the simplest such theory, but not the only one — scalar-tensor theories, for example, can respect EEP while differing from general relativity in how mass generates the metric. That is why redshift and free-fall tests, however precise, do not by themselves prove general relativity; they prove the metric framework. Distinguishing theories inside the framework needs other tests (light deflection, perihelion advance, gravitational waves), previewed in Topic 8.

## The strong equivalence principle (SEP)

The **strong equivalence principle** extends the claim to gravitational physics itself and to self-gravitating bodies: the outcome of any local experiment, gravitational ones included, is independent of the laboratory's velocity and location; and a body's gravitational self-energy contributes equally to its inertial and gravitational mass. Earth, for instance, has gravitational binding energy of about −2.5 × 10³² J, a fraction |U|/Mc² ≈ 4.6 × 10⁻¹⁰ of its mass-energy; the Moon's fraction is far smaller. If self-energy fell differently from other mass-energy, Earth and Moon would fall toward the Sun at slightly different rates — the Nordtvedt effect. Lunar laser ranging (Topic 2) finds no such difference, constraining SEP violation at roughly the 10⁻¹³ level in η terms for whole planets. General relativity satisfies SEP; most alternative metric theories violate it slightly, which makes lunar ranging a sharp discriminator. Pulsar timing in triple systems extends SEP tests to neutron stars, whose self-energy fraction is of order 10 percent — strong-field laboratories no Earth experiment can match.

## Locality, tides, and what "small enough" means

All three principles carry the word local. Tidal accelerations across an extended laboratory are not violations; they are the measurable curvature that remains when the uniform part of gravity is transformed away. The principles assert that as laboratory size and duration shrink, deviations from special relativity shrink to zero — specifically, tidal effects scale with size, so any fixed precision defines a maximum laboratory size, as computed in Topic 3. A violation would be a deviation that does **not** shrink with size: different materials falling differently in the same small cabin, or clock ratios depending on potential. This distinction is what keeps the principle falsifiable rather than vacuous: it predicts exactly which effects must vanish in the small-laboratory limit and which (tides) must not.

There is a quantum frontier as well. Atom interferometers test WEP for quantum superpositions; proposals test whether a particle in a superposition of two heights accumulates phase exactly as EEP predicts, and whether gravitational coupling to quantum systems respects universality. So far, equivalence holds wherever it has been looked for — which is itself a clue any quantum theory of gravity must honour.

Notice the pattern in how the hierarchy was discovered: each level was articulated only after experiments or theories forced the distinction. WEP was implicit in Galileo; EEP is Einstein's 1907 insight made precise; SEP emerged when alternative theories showed that EEP could hold while self-gravitating bodies fell anomalously. The taxonomy is therefore not pedantry — it is a map of the ways gravity could still surprise us, drawn from the structure of the theories that remain alive.

> **Misconception:** Testing free fall to 10⁻¹⁵ proves general relativity. It proves WEP to 10⁻¹⁵. Redshift tests add EEP. Lunar ranging and pulsar timing test SEP. General relativity makes further, separate predictions — the exact amount of light deflection, Mercury's perihelion advance, gravitational-wave polarisations and speed — that equivalence alone does not fix. Precision in one principle does not substitute for testing the others.

## Worked examples

**Example 1 — Self-energy fractions.** Earth's gravitational binding energy is roughly U ≈ −3GM²/(5R) for a uniform sphere. Fraction of mass-energy: |U|/Mc² = 3GM/(5Rc²) = 0.6 × 7.0 × 10⁻¹⁰ = 4.2 × 10⁻¹⁰, using GM/(Rc²) = 7.0 × 10⁻¹⁰ from Topic 6. If self-energy fell with an anomaly factor of, say, 1 part in 10³ different from ordinary mass, Earth's acceleration toward the Sun would differ from the Moon's by roughly 10⁻³ × 4.2 × 10⁻¹⁰ ≈ 4 × 10⁻¹³ fractionally — at the edge of lunar-ranging sensitivity. Hence the Nordtvedt constraint.

**Example 2 — Annual potential variation.** The Sun's potential at Earth: Φ/c² = −GM_sun/(r c²) = −1.33 × 10²⁰/(1.50 × 10¹¹ × 9.0 × 10¹⁶) = −9.9 × 10⁻⁹. Earth's orbit is elliptical with eccentricity 0.017, so r varies by ±1.7 percent and Φ/c² varies by ∓1.7 × 10⁻¹⁰ over the year. If, hypothetically, the fine-structure constant depended on potential with coupling of order unity, clock comparisons would see annual fractional variations of order 10⁻¹⁰. They see none, bounding such couplings below about 10⁻⁶–10⁻⁷ depending on the constant. That is local position invariance at work.

**Example 3 — Classifying experiments.** Pound–Rebka: EEP (redshift). MICROSCOPE: WEP. Lunar laser ranging Nordtvedt test: SEP (plus WEP for Earth–Moon composition). GPS clock offsets: EEP plus special relativity. A hypothetical variation of atomic spectra between ground and satellite clocks beyond the redshift prediction: EEP violation (position invariance). Each experiment has a target principle; none tests everything.

## Exercises

1. State WEP, EEP, and SEP in one sentence each, identifying what each adds beyond the previous.
2. A theory predicts η = 0 exactly but clock rates depend on potential with a coefficient differing by 1 percent from ΔΦ/c² between two clock types. Which principles does it satisfy or violate? What experiment catches it?
3. Compute the Moon's self-energy fraction |U|/Mc² approximately, given GM_moon = 4.90 × 10¹² m³/s² and R_moon = 1.74 × 10⁶ m. Compare with Earth's 4.2 × 10⁻¹⁰ and explain the Nordtvedt leverage.
4. A laboratory of size 1 m in low Earth orbit: estimate tidal acceleration across it. If a WEP test inside claims η sensitivity 10⁻¹⁵, why must tides be modelled rather than treated as a violation?
5. Why does EEP imply that gravitational redshift is the same for all types of clocks and spectral lines? What would a line-dependent redshift signify?
6. A scalar-tensor theory respects EEP but violates SEP by predicting a Nordtvedt effect of η(Earth, Moon) = 10⁻¹². Is it already excluded? Which observations decide?

### Solutions

1. WEP: free-fall trajectories are composition-independent. EEP: WEP plus local Lorentz and position invariance — small falling laboratories obey special relativity everywhere. SEP: EEP extended to gravitational experiments and self-gravitating bodies, whose binding energy falls like any other mass-energy.
2. It satisfies WEP (falling is universal) but violates EEP's local position invariance: comparing the two clock types reveals the potential. Caught by flying both clock types to different potentials (or comparing ground and satellite clocks of different designs) and looking for ratio changes beyond the common ΔΦ/c².
3. GM/(Rc²) = 4.90 × 10¹²/(1.74 × 10⁶ × 9.0 × 10¹⁶) = 3.1 × 10⁻¹¹; times 0.6 gives |U|/Mc² ≈ 1.9 × 10⁻¹¹, about 22 times smaller than Earth's. The difference in self-energy fractions, ≈ 4.0 × 10⁻¹⁰, is the lever: any anomalous falling of self-energy shows up as an Earth–Moon differential acceleration toward the Sun at that fraction times the anomaly factor.
4. Tidal gradient in orbit ≈ 2.6 × 10⁻⁶ m/s² per metre (Topic 4), so across 1 m, Δa ≈ 2.6 × 10⁻⁶ m/s² — vastly larger than η × g = 10⁻¹⁵ × 8.7 ≈ 10⁻¹⁴ m/s². Tides are a known, calculable, position-dependent effect common to all compositions; the WEP signal is composition-dependent at the orbital modulation frequency. Modelling and common-mode rejection separate them; tides shrink with laboratory size, a WEP violation would not.
5. If redshift depended on the emitting system, a falling laboratory could compare two emitters at the same place and detect the potential from their ratio — contradicting position invariance, which requires local physics to be potential-independent. A line-dependent redshift would signal EEP violation: non-gravitational physics coupling to gravity non-universally.
6. Lunar laser ranging constrains η(Earth, Moon) at about 10⁻¹³, so a prediction of 10⁻¹² is excluded by roughly an order of magnitude. Pulsar triple-system timing provides an independent, strong-field check.

## Essay prompts

1. Explain the hierarchy WEP ⊂ EEP ⊂ SEP, giving one experiment per level and one hypothetical violation that each level forbids but the previous allows.
2. "The equivalence principle is unfalsifiable because any deviation can be blamed on tides or insufficient locality." Refute or defend, using the scaling of tidal effects with laboratory size.
