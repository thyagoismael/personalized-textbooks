# Topic 6 — Clocks in Gravitational Fields

Gravitational redshift can be read in two ways. Either photons lose energy as they climb, or clocks at the bottom tick slower than clocks at the top, so the light they emit is born at a lower frequency. The equivalence principle insists these are the same statement: there is no experiment that separates "photon tiredness" from "clock rate." This topic takes the clock reading seriously. Time itself runs at different rates at different heights — measurably, usefully, and unavoidably: the satellite navigation system in a phone would drift into uselessness within hours if engineers ignored it. Of all general relativity's predictions, this is the one embedded deepest in daily technology.

## The clock-rate formula

Place two identical clocks at heights differing by h in field g, and compare them by exchanging light signals. The lower clock's ticks, sent upward, arrive redshifted by Δν/ν = −gh/c² (Topic 5), so the upper observer measures the lower clock ticking slow by that fraction. The general statement, with Φ the gravitational potential:

$$ Δτ/τ = ΔΦ/c² $$

A clock deeper in the potential (more negative Φ) ticks slower. At Earth's surface relative to a clock far away, Φ/c² = −GM/(Rc²) = −3.99 × 10¹⁴/(6.37 × 10⁶ × 9.0 × 10¹⁶) = −7.0 × 10⁻¹⁰. Surface clocks lose about 7 parts in 10¹⁰ against distant ones — over a day, 7.0 × 10⁻¹⁰ × 86400 s ≈ 60 μs. Between two heights on Earth the difference is gh/c² ≈ 1.1 × 10⁻¹⁶ per metre: a clock 1 m higher gains about 9.4 × 10⁻¹² s per day, roughly 3.4 ns per year. Small — but atomic clocks now resolve far smaller.

Crucially, the effect is universal: it applies to atomic clocks, pendulum clocks (with extra care), biological ageing, and radioactive decay alike, because it is about time, not about clock mechanisms. Two twins who live at different altitudes age at different rates, by nanoseconds over a lifetime. The equivalence principle demands this universality — if different clock types disagreed, the cabin observer could use the disagreement to detect gravity versus acceleration. Topic 7 names this requirement local position invariance.

## GPS: relativity as infrastructure

GPS satellites orbit at 20,200 km altitude, radius r = 26,600 km, moving at v = √(GM/r) = √(3.99 × 10¹⁴/2.66 × 10⁷) ≈ 3.87 km/s. Two relativistic effects shift their clocks relative to ground clocks:

- **Gravitational (general relativity):** higher potential, faster ticking. ΔΦ/c² = 5.3 × 10⁻¹⁰ (Topic 5, Example 2), gaining 5.3 × 10⁻¹⁰ × 86400 ≈ 45.7 μs per day.
- **Kinematic (special relativity):** motion slows clocks by v²/2c² = (3870)²/(2 × 9.0 × 10¹⁶) = 8.3 × 10⁻¹¹, losing 8.3 × 10⁻¹¹ × 86400 ≈ 7.2 μs per day.

Net: satellite clocks gain about 38.5 μs per day on ground clocks. Left uncorrected, the ranging error grows at c × 38.5 μs ≈ 11.5 km per day — the system would be useless within hours. In practice the satellite clocks are built to tick slightly slow before launch, offset by the predicted amount, and ground stations monitor and correct residuals. Every phone position fix is a running confirmation of the equivalence principle.

## Experimental confirmations

**Gravity Probe A (1976)** flew a hydrogen-maser clock to 10,000 km altitude on a rocket and compared it with a ground twin via radio signals, confirming the redshift/clock formula to about 7 × 10⁻⁵ of itself — at the time the most precise test.

**Hafele–Keating (1971)** flew caesium clocks around the world eastward and westward, combining kinematic and gravitational effects with Earth's rotation. Eastward clocks lost 59 ± 10 ns relative to ground clocks (predicted −40 ns); westward clocks gained 273 ± 7 ns (predicted +275 ns). Crude by modern standards, but a direct demonstration that transported clocks accumulate different elapsed times.

**Optical clocks** now reach fractional precision near 10⁻¹⁸. In 2010, aluminium-ion clocks at NIST detected the rate difference from a height change of 33 cm: expected Δτ/τ = 9.8 × 0.33/9.0 × 10¹⁶ = 3.6 × 10⁻¹⁷, and it was measured. At 10⁻¹⁸ precision, a height difference of 1 cm (1.1 × 10⁻¹⁸) is resolvable. Clocks have become height sensors — relativistic geodesy, measuring potential differences directly, with applications to mapping Earth's gravity field and monitoring sea level and ice mass. The geoid, the surface of constant potential that sea level follows, is literally a surface where clocks tick at the same rate.

## Extremes: horizons and frozen time

Extrapolate the clock formula with the exact general-relativistic factor: a clock held stationary at radius r from a spherical mass ticks at rate √(1 − 2GM/rc²) relative to a distant clock. At a neutron star surface (GM/rc² ≈ 0.17) the factor is √(1 − 0.34) = 0.81: time there runs about 19 percent slow. At r = 2GM/c², the Schwarzschild radius — about 3 km for a solar mass, 9 mm for Earth — the factor is zero. A clock at the horizon of a black hole, as seen from far away, is frozen; signals from it are infinitely redshifted. Nothing dramatic happens locally to a falling clock crossing the horizon (its own proper time flows normally); the freezing is in the comparison between distant and near clocks. The elevator's small Doppler shift, followed honestly, ends with time itself having a geography.

There is a quiet conceptual shift here worth naming. In Newtonian physics, time is a universal backdrop and clocks merely measure it well or badly. In the equivalence-principle picture, each clock measures the proper time along its own path through spacetime, and different paths between the same two events genuinely accumulate different durations. Asking which clock is "really" right is like asking which odometer reading between two cities is really right when the cars took different roads: the readings differ because the paths differ, and both are correct.

> **Misconception:** GPS proves general relativity in full. GPS uses the equivalence principle (clock rates depend on potential) plus special relativity; it does not test the Einstein field equations that determine how mass generates the potential, nor effects like frame-dragging. It is nonetheless a daily, quantitative confirmation that clocks in different potentials tick at different rates — the part of the theory this sprint is about. A second misconception: that the satellite clocks "really" tick normally and only appear shifted. The offset is built into the hardware before launch; the clocks genuinely accumulate different elapsed times, as Hafele–Keating showed with transported clocks reunited side by side.

## Worked examples

**Example 1 — Two floors of a building.** Clocks separated vertically by 100 m differ in rate by gh/c² = 9.8 × 100/9.0 × 10¹⁶ = 1.09 × 10⁻¹⁴. Over one year (3.16 × 10⁷ s) the upper clock gains 1.09 × 10⁻¹⁴ × 3.16 × 10⁷ = 3.4 × 10⁻⁷ s, about a third of a microsecond. Optical clocks detect this in under a day of averaging.

**Example 2 — GPS budget.** Gravitational gain 45.7 μs/day, kinematic loss 7.2 μs/day, net +38.5 μs/day (derived above). As a fractional frequency offset: 38.5 × 10⁻⁶/86400 = 4.5 × 10⁻¹⁰. Satellite oscillators are preset low by this fraction: a nominal 10.23 MHz clock is set to 10.23 MHz × (1 − 4.5 × 10⁻¹⁰), i.e. lower by about 0.0046 Hz, so that in orbit it ticks at the correct rate as seen from the ground.

**Example 3 — Mountain versus valley.** A clock at 3000 m altitude versus one at sea level (same latitude): rate difference 9.8 × 3000/9.0 × 10¹⁶ = 3.3 × 10⁻¹³, gaining 3.3 × 10⁻¹³ × 86400 = 2.8 × 10⁻⁸ s per day, 28 ns/day, about 10 μs per year. Muon lifetimes, atomic clocks, and in principle ageing all share the shift.

## Exercises

1. A clock is raised 1.0 km. By what fraction does its rate increase, and how much time does it gain in one day?
2. Verify the kinematic GPS term: satellite speed 3.87 km/s. Compute v²/2c² and the daily loss. Why is the gravitational term larger despite the satellite being "in space"?
3. An optical clock has fractional uncertainty 10⁻¹⁸. What height difference can it resolve (in principle, ignoring systematics)? What potential difference ΔΦ does that correspond to?
4. Two twins: one lives at sea level, one at 2000 m, for 50 years. Estimate the age difference from gravity alone. (Ignore rotation and motion effects.)
5. A clock is held stationary at r = 3GM/c² from a black hole (outside the horizon at 2GM/c²). By what factor does it tick slow relative to a distant clock? What redshift z do its signals show?
6. Explain why a pendulum clock cannot be used naively to test the clock-rate formula when moved to a different height, and what extra effect must be modelled. Which clock types avoid the problem?

### Solutions

1. Δτ/τ = 9.8 × 1000/9.0 × 10¹⁶ = 1.09 × 10⁻¹³. Daily gain = 1.09 × 10⁻¹³ × 86400 = 9.4 × 10⁻⁹ s, about 9.4 ns per day.
2. v²/2c² = (3.87 × 10³)²/(1.8 × 10¹⁷) = 1.50 × 10⁷/1.8 × 10¹⁷ = 8.3 × 10⁻¹¹; daily loss 8.3 × 10⁻¹¹ × 86400 = 7.2 μs. The gravitational term ΔΦ/c² = 5.3 × 10⁻¹⁰ is larger because climbing from Earth's surface to GPS altitude escapes most of Earth's potential well (Φ changes by 4.76 × 10⁷ m²/s²), while the orbital speed, though fast by human standards, is only 1.3 × 10⁻⁵ of c.
3. h = c² × 10⁻¹⁸/g = 9.0 × 10¹⁶ × 10⁻¹⁸/9.8 = 9.2 × 10⁻³ m, about 1 cm. ΔΦ = g h = 0.090 m²/s². Clocks at this precision are centimetre-level altimeters in potential terms.
4. Rate difference 9.8 × 2000/9.0 × 10¹⁶ = 2.18 × 10⁻¹³. Over 50 years = 1.58 × 10⁹ s, age difference = 2.18 × 10⁻¹³ × 1.58 × 10⁹ = 3.4 × 10⁻⁴ s. The mountain twin is older by about a third of a millisecond.
5. Rate factor √(1 − 2GM/rc²) with r = 3GM/c²: √(1 − 2/3) = √(1/3) = 0.577. Signals redshift by z = 1/0.577 − 1 = 0.73.
6. A pendulum's period depends on local g, which decreases with height: T = 2π√(L/g). Moving up 1 km changes g fractionally by −2 × 1000/6.37 × 10⁶ = −3.1 × 10⁻⁴, changing the period by +1.6 × 10⁻⁴ — a billion times larger than the relativistic 1.09 × 10⁻¹³, and of opposite sign in rate. Atomic and optical clocks, whose rates depend on internal transitions rather than on g, avoid this; that independence is itself part of what equivalence tests check.

## Essay prompts

1. "Time has a geography." Explain, using the clock-rate formula and at least two experiments, in what sense elapsed time depends on where a clock sits, and why this is a statement about time rather than about clock mechanisms.
2. GPS engineers preset satellite clocks to run slow before launch. Reconstruct the full budget (gravitational and kinematic terms, signs, magnitudes, consequence of ignoring them) and discuss what GPS does and does not prove about general relativity.
