# Topic 6 — Gravitational Time Dilation

The equivalence principle already suggested that clocks deeper in a gravitational field tick slower; the Schwarzschild metric turns that suggestion into an exact formula. Gravitational time dilation is now the most routinely engineered consequence of general relativity: satellite navigation systems correct for it continuously, and without the correction their positions would drift by kilometres per day. It is also, conceptually, the cleanest window into what curved spacetime means — not a metaphor about rubber sheets, but a measurable difference in the rate at which time itself passes at different places. This topic derives the effect from the metric, computes it for Earth, the Sun, white dwarfs, and neutron stars, and separates it carefully from the special-relativistic slowing of moving clocks.

## The exact formula

A clock held stationary at radius r in Schwarzschild geometry — hovering, supported against falling — records proper time dτ related to distant coordinate time dt by

$$ dτ = √(1 − r_s/r) dt $$

This follows immediately from the metric with dr = dθ = dφ = 0. The factor √(1 − r_s/r) is less than one, so the hovering clock accumulates less time than a clock far away: it ticks slower. Two hovering clocks at radii r_1 and r_2 compare as

$$ Δτ_1/Δτ_2 = √(1 − r_s/r_1)/√(1 − r_s/r_2) $$

so the deeper clock (smaller r) always runs slower. In the weak-field limit, r much larger than r_s, expanding the square root gives dτ ≈ (1 − GM/(rc^{2}))dt = (1 + Φ/c^{2})dt, where Φ = −GM/r is the Newtonian potential. This is the formula the equivalence principle anticipated: fractional clock-rate differences equal potential differences divided by c^{2}. Near Earth's surface, raising a clock by height h changes its rate by the fraction gh/c^{2} ≈ 1.09×10^{−16} per metre — about 0.0094 nanoseconds per day per metre of height. Modern optical clocks, stable to parts in 10^{18}, resolve height differences of centimetres this way, turning time dilation into a surveying tool.

## Light climbing out: gravitational redshift

Time dilation and gravitational redshift are the same phenomenon seen from two ends. Atoms at radius r_1 emit light with a frequency set by their local clocks; a distant observer, whose clocks run faster, measures that light at a lower frequency. The redshift z, defined by λ_observed = (1 + z)λ_emitted, is

$$ 1 + z = 1/√(1 − r_s/r) $$

for light emitted at r and received far away. At the Sun's surface, r_s/R ≈ 4.2×10^{−6}, so z ≈ 2.1×10^{−6}, equivalent to a Doppler recession speed of cz ≈ 0.64 km/s — small, but measured in solar spectral lines once convective motions in the Sun's atmosphere are modelled. For the white dwarf Sirius B, with about one solar mass in a radius of roughly 5800 km, z ≈ 2.6×10^{−4}, equivalent to about 77 km/s, a large and cleanly measured shift that confirmed the theory in a field a hundred times stronger than the Sun's. For a neutron star of 1.4 solar masses and 12 km radius, r_s/r ≈ 0.34 and z ≈ 0.24: light leaving its surface is stretched by 24 percent, and a clock there ticks at √(1 − 0.34) ≈ 0.81 of the distant rate. As r approaches r_s, z grows without bound: light from a clock hovering ever closer to a horizon is redshifted into invisibility, and the hovering clock appears, to the distant observer, to freeze. The falling clock itself experiences nothing of the sort — a distinction the next sprint develops.

## Satellite clocks: two effects, opposite signs

Navigation satellites combine gravitational and motional time dilation, and the two compete. A satellite clock at altitude 20,200 km (orbital radius about 26,600 km) sits higher in Earth's potential than a ground clock, so gravity makes it tick faster by a fraction (GM/c^{2})(1/R_Earth − 1/r_sat) ≈ 5.3×10^{−10}, about +46 microseconds per day. But the satellite moves at about 3.87 km/s, and special-relativistic time dilation makes its clock tick slower by v^{2}/(2c^{2}) ≈ 8.3×10^{−11}, about −7 microseconds per day. The net is about +38 microseconds per day: satellite clocks run fast, and engineers offset their frequencies before launch and correct them continuously in operation. Uncorrected, 38 microseconds of timing error, multiplied by the speed of light, is about 11 km of ranging error per day — the system would be useless within hours. General relativity is not an ornament on this technology; it is part of the specification.

Note the discipline required: the gravitational term uses the potential difference, the motional term uses the speed, and neither alone gives the answer. A clock in low orbit, such as on a space station at 400 km altitude moving at 7.66 km/s, has the motional effect winning: it ticks slower than a ground clock overall, by roughly 25 microseconds per day. There is an altitude, around 3200 km, where the two cancel for a circular orbit. These are everyday, checkable consequences of the metric, verified whenever the navigation system works.

## What time dilation is not

Time dilation is not a mechanical effect on clockworks, as if gravity squeezed gears or slowed atoms by some force. All clocks — atomic, mechanical, biological — at the same place and state of motion agree, because what differs is the rate of proper time along different worldlines through spacetime. Nor is there a single universal "now" being distorted: the comparison is between two clocks that exchange signals or reunite, and the accumulated difference is an objective, path-dependent fact, like the difference in odometer readings for two routes between the same cities. Proper time is the length of a worldline in spacetime, and different routes between the same events generally have different lengths. In the weak-field, slow-motion regime this is summarised by dτ ≈ dt(1 + Φ/c^{2} − v^{2}/2c^{2}), the formula behind the satellite corrections.

## Clocks as instruments for measuring potential

Because clock rate measures gravitational potential directly, pairs of precise clocks become instruments for geodesy and geophysics. A clock moved one metre upward gains about 1.09×10^{−16} in fractional rate; optical lattice clocks now compare frequencies at the 10^{−18} level, corresponding to height differences of about one centimetre. Transportable clocks have measured potential differences across continents and could, in principle, track changes in underground water, ice mass, or magma by the tiny rate shifts those mass movements produce — a relativistic gravimeter with no moving parts. The same sensitivity makes clocks probes of fundamental physics: comparing different atomic transitions at different potentials tests whether all clocks really do share the same rate, as the equivalence principle demands. So far they do, to extraordinary precision. Time dilation has thus travelled the full arc from paradox to prediction to precision tool: the effect Einstein derived from an elevator thought experiment now surveys the Earth.

> **Misconception:** Gravitational time dilation means gravity slows down clocks by acting on their mechanisms, so a sufficiently robust clock would be immune. No: every process at a given location — atomic transitions, radioactive decay, ageing — shares the same rate, because proper time itself runs at that rate there. A second error is applying only the gravitational term to satellite clocks and concluding they run slow, or only the motional term and missing the larger gravitational gain. Both terms are required, with opposite signs.

## Worked examples

**Example 1 — One metre of height.** The fractional rate gain per metre near Earth's surface is g/c^{2} = 9.8/9×10^{16} ≈ 1.09×10^{−16}. Over one day (86,400 s) a clock one metre higher gains 1.09×10^{−16} × 86,400 ≈ 9.4×10^{−12} s, about 0.0094 nanoseconds. Over a 80-year lifetime spent 10 m higher than a twin, the gain is about 80 × 365 × 0.094 ns ≈ 2.7 microseconds — real, but not a fountain of youth.

**Example 2 — Pound–Rebka experiment.** In 1960, gamma rays were sent up and down a 22.5 m tower and the frequency shift measured by the Mössbauer effect. The predicted fractional shift is gh/c^{2} = 9.8 × 22.5/9×10^{16} ≈ 2.45×10^{−15}. The experiment confirmed the prediction, first to about 10 percent and later to 1 percent — a laboratory measurement of curved spacetime across a building.

**Example 3 — Clock near a black hole.** A clock hovering at r = 3r_s ticks at √(1 − 1/3) = √0.667 ≈ 0.816 of the distant rate; light from it is redshifted by z = 1/0.816 − 1 ≈ 0.225. At r = 1.5r_s the factor is √(1 − 2/3) ≈ 0.577 and z ≈ 0.73. To tick at 99 percent of the distant rate requires √(1 − r_s/r) = 0.99, giving r ≈ 50r_s: even fifty Schwarzschild radii out, time still runs one percent slow.

## Exercises

1. Compute the fractional rate difference between a clock at Earth's surface and one far from Earth, and the accumulated difference per day.
2. A clock hovers at r = 2r_s from a black hole. What fraction of the distant rate does it tick at, and what is the redshift of its light received far away?
3. Sirius B has M ≈ 1.02 solar masses and R ≈ 5.8×10^{6} m. Compute r_s, z at its surface, and the equivalent Doppler speed cz.
4. A satellite in circular orbit at radius 2.66×10^{7} m moves at 3.87 km/s. Compute the motional fractional slowing v^{2}/2c^{2} and the corresponding microseconds per day. Combine with the gravitational +46 microseconds per day for the net.
5. At what height above Earth's surface does a stationary clock gain 1 nanosecond per day relative to a surface clock? (Use gh/c^{2} per day.)
6. A neutron star (1.4 solar masses, R = 12 km) emits a spectral line at 500 nm at its surface. At what wavelength is it received far away?

### Solutions

1. GM/(Rc^{2}) ≈ 6.96×10^{−10}. Per day: 6.96×10^{−10} × 86,400 ≈ 6.0×10^{−5} s, about 60 microseconds per day slower than a distant clock.
2. √(1 − 1/2) ≈ 0.707. z = 1/0.707 − 1 ≈ 0.414.
3. r_s = 1.02 × 2.95 km ≈ 3.01 km. r_s/R = 3010/5.8×10^{6} ≈ 5.2×10^{−4}. z ≈ r_s/(2R) ≈ 2.6×10^{−4} (weak-field approximation adequate). cz ≈ 2.6×10^{−4} × 3.0×10^{5} km/s ≈ 78 km/s.
4. v^{2}/2c^{2} = (3870)^{2}/(2 × 9×10^{16}) ≈ 8.3×10^{−11}. Per day: 8.3×10^{−11} × 86,400 ≈ 7.2 microseconds slower. Net: +46 − 7 ≈ +39 microseconds per day (about +38 with precise constants): the satellite clock runs fast.
5. Gain per metre per day is 0.0094 ns. For 1 ns per day, h ≈ 1/0.0094 ≈ 106 m.
6. r_s ≈ 4.13 km, r_s/R ≈ 0.344, 1 + z = 1/√(1 − 0.344) = 1/0.810 ≈ 1.235. Observed wavelength ≈ 500 × 1.235 ≈ 617 nm: green light arrives orange-red.

## Essay prompts

1. Explain why gravitational redshift and gravitational time dilation are the same effect, deriving both from the Schwarzschild metric, and give one measurement of each.
2. Satellite navigation requires both special- and general-relativistic clock corrections with opposite signs. Work through the numbers, explain the physical origin of each term, and discuss what this implies about the status of general relativity as engineering rather than speculation.
