# Topic 2 — Falling In: Redshift, Tides, and the Singularity

Two observers watch the same fall into a black hole and tell irreconcilable-sounding stories. The distant observer sees the infaller slow down, redden, and fade, never quite crossing the horizon. The infaller crosses in finite time by their own clock, perhaps noticing nothing dramatic at the horizon itself, and then has a strictly limited time before reaching the singularity. Both accounts are correct; they are descriptions of the same spacetime from different vantage points, related by the way gravity distorts clocks and light. This topic works through gravitational redshift near a horizon, the tidal forces that decide whether the fall is survivable, and what the singularity does and does not mean.

## Clocks and redshift near the horizon

A clock held stationary at radius r outside a Schwarzschild black hole ticks, relative to a distant clock, at the rate

$$ dτ/dt = √(1 − r_s/r) $$

where τ is the stationary clock's proper time and t is distant-observer time. At r = 2r_s the factor is √(1/2) ≈ 0.71; at r = 1.1r_s it is √0.091 ≈ 0.30; at r = 1.01r_s it is about 0.10. Light emitted by the stationary source is redshifted by the same factor, because its frequency is set by the emitter's clock. The gravitational redshift z, defined by λ_observed/λ_emitted = 1 + z, is

$$ 1 + z = 1/√(1 − r_s/r) $$

At r = 1.5r_s, z ≈ 0.73; at r = 2r_s, z ≈ 0.41; as r approaches r_s, z grows without bound. This is the extreme limit of the gravitational redshift measured in laboratories and in satellite clocks, where the effect is parts in 10¹⁰ rather than factors of several.

An infalling observer is not stationary, and the full calculation combines gravitational redshift with Doppler shift from the inward motion. The conclusion survives: signals sent outward at equal proper-time intervals arrive at the distant observer at ever-longer intervals, ever more redshifted and dimmer. The distant observer never receives a signal from the crossing event itself, because light emitted at or inside the horizon cannot reach them. In that operational sense the infaller freezes and fades at the horizon. But this is a statement about signals reaching far away, not about the infaller's experience. The infaller's own clock records a finite, often short, time to cross. There is no contradiction, any more than in special relativity's twin paradox: different worldlines accumulate different proper times, and "when did the crossing happen?" has no observer-independent answer using distant simultaneity.

## Tidal forces: spaghettification and its limits

What can actually kill an infaller is not the horizon but tidal forces: the difference in gravitational pull across the body's extent. For a body of length L falling radially, the stretching acceleration between head and feet is approximately

$$ Δa ≈ 2GML/r³ $$

the same tidal formula as for ocean tides, now in a far stronger field. At the horizon, r = r_s = 2GM/c², this becomes Δa ≈ c⁶L/(4G²M²), falling as 1/M². For a 10 M_sun black hole and L = 2 m, the tidal acceleration across a human body at the horizon is about 2 × 10⁸ m/s² — twenty million times Earth's gravity, and lethal long before arrival; the body is stretched into a thin stream, the process nicknamed spaghettification. For a 10⁶ M_sun black hole the same figure is about 0.02 m/s², utterly negligible, and for Sagittarius A∗ about 0.001 m/s². Crossing the horizon of a supermassive black hole would be locally unremarkable; the violence is postponed to smaller radii, where tides grow as 1/r³ and eventually destroy anything.

This inverse-square dependence on mass is a recurring theme: small black holes are violent and hot, large ones are gentle and cold at their horizons. It follows directly from r_s ∝ M. The horizon of a big black hole is far from the mass concentration in the only sense that matters, the local curvature, which scales as 1/M² there.

## Inside: a one-way trip with a deadline

Inside the horizon, decreasing r is compulsory, but the infaller still has choices about how to move in the angular directions and can fire rockets. Those choices affect how much proper time remains before r = 0, but they cannot prevent arrival. The maximum possible proper time from horizon to singularity, achieved by a particular free-fall trajectory, is

$$ τ_max = πGM/c³ $$

For a 10 M_sun black hole this is about 1.5 × 10⁻⁴ s, a tenth of a millisecond. For Sagittarius A∗ it is about 67 s. For M87∗, about 10⁵ s, roughly 28 hours. Firing rockets to "resist" the fall generally shortens the remaining proper time, just as in special relativity accelerating can reduce elapsed proper time between events; inside a black hole, the singularity is in your future the way next Tuesday is, and struggling mainly gets you there sooner by your own clock.

The singularity itself is where the classical theory breaks down: curvature invariants diverge, geodesics end, and general relativity offers no prediction for what, if anything, replaces it. It is better thought of as a moment of time than a place in space — inside the horizon, r = 0 lies in the future of every worldline. Whether quantum gravity resolves singularities into something else, such as a bounce or a remnant, is unknown. Penrose's singularity theorems show that, under reasonable energy conditions, singularities are a generic prediction of general relativity once a trapped surface forms, not an artefact of perfect spherical symmetry. Cosmic censorship is the conjecture, still unproven in full generality, that singularities are always hidden behind horizons, so that the breakdown never contaminates predictions for outside observers.

## What the outside world sees instead

Because the infaller's light is so strongly redshifted, an outside observer watching matter fall in sees it fade exponentially fast, with a characteristic time of order r_s/c: about 10⁻⁴ s for a 10 M_sun black hole, about 40 s for Sagittarius A∗. In practice, infalling gas does not fall silently: it heats in an accretion flow and radiates before crossing, which is how black holes become visible at all (Topic 3). The horizon itself emits nothing classically. This is why the first direct images of black holes show glowing gas around a dark shadow rather than a surface: the darkness is precisely the absence of any surface to reflect or emit light, combined with the capture of light rays that pass too close.

> **Misconception:** Time stops at the horizon, so nothing ever really falls in and black holes never actually form. This confuses the distant observer's signal-based description with physical reality. The infaller crosses in finite proper time, and the mass-energy they carried is thereafter part of the black hole for all exterior purposes: orbits, lensing, and gravitational waves respond to the total mass regardless of the redshifted view of the crossing. A related error is picturing the singularity as a tiny dense ball sitting at the centre, which one might orbit or avoid. Inside the horizon it is a future boundary, not a location; avoiding it is exactly as impossible as avoiding tomorrow.

## Worked examples

**Example 1 — Redshift from a hovering probe.** A probe hovers (with powerful engines) at r = 3r_s and transmits at 100 MHz. The redshift factor is 1/√(1 − 1/3) = 1/0.816 ≈ 1.225, so z ≈ 0.225 and the received frequency is 100/1.225 ≈ 81.6 MHz. Its clock also runs at 0.816 of the distant rate: one hour aboard is about 73 minutes for the distant observer. Hovering closer, at r = 1.1r_s, the factor becomes 3.32 and the signal arrives at 30 MHz.

**Example 2 — Tides at two horizons.** Using Δa ≈ 2GML/r_s³ with L = 2 m: for M = 10 M_sun, r_s ≈ 29.5 km, giving Δa ≈ 2 × 6.67 × 10⁻¹¹ × 1.99 × 10³¹ × 2/(2.95 × 10⁴)³ ≈ 2.1 × 10⁸ m/s². For M = 10⁶ M_sun, the 1/M² scaling divides this by (10⁵)² = 10¹⁰, giving about 0.021 m/s². The stellar-mass horizon is lethal; the supermassive one is gentler than the tides the Moon raises across a human body by only a modest factor.

**Example 3 — Time inside.** For Sagittarius A∗, M = 4.3 × 10⁶ M_sun, so τ_max = πGM/c³ = π × 6.67 × 10⁻¹¹ × 4.3 × 10⁶ × 1.99 × 10³⁰/(3.00 × 10⁸)³ ≈ 67 s. Even with optimal free fall, an astronaut crossing that horizon has about a minute of proper time left. For M87∗ the same formula gives about 1.0 × 10⁵ s ≈ 28 hours — time for a last day of experiments, but no reprieve.

## Exercises

1. Compute the clock-rate factor √(1 − r_s/r) and redshift z for a stationary source at r = 1.5r_s, 2r_s, and 10r_s.
2. A spectral line with rest wavelength 656 nm (hydrogen alpha) is emitted by gas hovering at r = 2r_s. At what wavelength is it observed far away?
3. Estimate the tidal acceleration across a 2 m astronaut at the horizon of a 30 M_sun black hole, using the 10 M_sun value 2.1 × 10⁸ m/s² and the 1/M² scaling.
4. At what black hole mass is the horizon tidal acceleration across 2 m equal to Earth's gravity, 9.8 m/s²? Use the 10 M_sun value.
5. Compute τ_max = πGM/c³ for a 10⁶ M_sun black hole and for a 10⁹ M_sun black hole, in seconds and in convenient units.
6. A distant observer receives flashes from an infaller, emitted every second of infaller proper time. Qualitatively, how do the arrival intervals and flash colours evolve, and why does the observer never see the crossing?

### Solutions

1. At 1.5r_s: √(1 − 2/3) = 0.577, z = 1/0.577 − 1 ≈ 0.73. At 2r_s: √0.5 ≈ 0.707, z ≈ 0.41. At 10r_s: √0.9 ≈ 0.949, z ≈ 0.054. Even ten horizon radii out, clocks run 5 percent slow.
2. 1 + z = 1/√(1 − 1/2) = 1.414, so λ_observed = 656 × 1.414 ≈ 928 nm, shifted from red into the near-infrared.
3. Tripling the mass divides tides by 9: Δa ≈ 2.1 × 10⁸/9 ≈ 2.3 × 10⁷ m/s². Still millions of g; stellar-mass horizons remain lethal.
4. Δa ∝ 1/M², so M = 10 M_sun × √(2.1 × 10⁸/9.8) = 10 × √(2.1 × 10⁷) ≈ 10 × 4600 ≈ 4.6 × 10⁴ M_sun. Above a few tens of thousands of solar masses, horizon crossing is tidally survivable.
5. τ_max scales linearly with M: for 10 M_sun it is 1.5 × 10⁻⁴ s, so 10⁶ M_sun gives 15 s, and 10⁹ M_sun gives 1.5 × 10⁴ s ≈ 4.3 hours. (Using M87∗ at 6.5 × 10⁹ M_sun gives the 28 hours quoted earlier.)
6. Arrival intervals grow without bound and the flashes shift to longer wavelengths and lower intensity: gravitational redshift plus the increasing light-travel delay. The crossing flash itself, emitted at r = r_s, never escapes, so the observer sees an ever-fading, ever-slowing approach but no crossing event. The infaller nevertheless crosses in finite proper time.

## Essay prompts

1. Reconcile the two descriptions of infall — freezing and fading for the distant observer, finite-time crossing for the infaller — without invoking any contradiction. Which description is relevant for predicting what a telescope sees, and which for what the infaller experiences?
2. "The singularity is a moment in time, not a place in space." Explain this claim using the causal structure inside the horizon, and discuss what it implies for ideas about avoiding, orbiting, or observing the singularity.
