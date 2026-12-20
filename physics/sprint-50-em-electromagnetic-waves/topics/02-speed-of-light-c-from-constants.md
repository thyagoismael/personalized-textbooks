# Topic 2 — The Speed of Light: c from Electrical Constants

Hold a capacitor in one hand and a coil of wire in the other. Neither contains light. Yet measurements on devices like these — how much charge a plate holds per volt, how strongly currents attract each other — determine the speed at which sunlight crosses the Solar System. Topic 1 derived v = 1/√(μ₀ε₀). This topic puts numbers in, defines c precisely, and follows the wave into materials, where it slows down and bends. That slowing, measured by one dimensionless number, controls lenses, fibre optics, and why a straw looks broken in a glass of water.

## c, exactly

The **speed of light in vacuum**, symbol c, is:

$$ c = 1/√(μ₀ε₀) = 299,792,458 m/s $$

In the present SI, that value is exact by definition: the metre is defined so that c has exactly this value. Practical work uses c = 3.00 × 10⁸ m/s, good to about 0.07 percent. Use 2.998 × 10⁸ m/s when three or four figures matter, and say which you used. ε₀ and μ₀ are now measured quantities very close to their older exact values; for this sprint, ε₀ = 8.854 × 10⁻¹² C²/(N·m²) and μ₀ = 4π × 10⁻⁷ T·m/A are more than accurate enough.

Two derived facts are worth memorising. Light travels about 0.30 m in one nanosecond, so one metre corresponds to about 3.3 ns of delay. And c is the speed of every electromagnetic wave in vacuum: radio, microwaves, infrared, visible, ultraviolet, X-rays, gamma rays. Frequency and wavelength vary over more than twenty orders of magnitude; their product does not:

$$ c = fλ,        ω = ck,        k = 2π/λ,        ω = 2πf $$

This single relation, fλ = c, is the most-used equation in the sprint. Given any one of f or λ in vacuum, the other follows. Check units: (1/s)(m) = m/s. Check magnitude: visible light, λ near 500 nm, gives f near 6 × 10¹⁴ Hz, hundreds of trillions of oscillations per second. Radio at 100 MHz gives λ = 3.0 m, the scale of antennas and of the waves that pass around buildings.

> **Misconception:** "Higher-frequency light travels faster, because it has more energy." In vacuum, no. A gamma ray and a radio wave emitted together arrive together, over any distance, to extremely high precision. Energy per photon rises with frequency, Topic 6, but speed in vacuum does not. In a material, speed can depend on frequency — that is dispersion, and it is why a prism spreads colours — but that is a property of the material, not of vacuum.

## Slowing down in matter: refractive index

In a transparent material, the wave drives bound charges, which re-radiate, and the combined wave advances more slowly than c. The **refractive index** n of a material is defined by:

$$ n = c/v,        v = c/n = 1/√(εμ) $$

For most non-magnetic materials κ_m is very close to 1, so n ≈ √κε. Typical values: vacuum 1 exactly, air 1.0003, water 1.33, common glass 1.5, diamond 2.42. Note n has no units; it is a ratio of speeds. Since v cannot exceed c for the wave's energy transport in ordinary materials, n is at least 1 in the cases in this sprint. Special dispersive regimes can give a phase index below 1, for example X-rays in matter, without any signal exceeding c; that refinement is beyond this sprint, but do not turn "n ≥ 1" into a law of nature.

What happens to f and λ on entering a material? The frequency is set by the source and by the requirement that fields match at the boundary at every instant; f does not change. The speed drops to c/n, so the wavelength shortens:

$$ f unchanged,        v = c/n,        λ_material = λ_vacuum/n $$

This is a favourite exam trap and a real engineering fact. A laser specified as 1550 nm in vacuum has wavelength about 1060 nm inside silica fibre with n ≈ 1.46, while its frequency, about 193 THz, is unchanged. Optical components are designed with the in-material wavelength where interference inside the material matters.

> **Misconception:** "Light slows down in glass because photons keep stopping and being re-emitted, so the delay is waiting time." The microscopic picture is more subtle: the incident wave and the waves radiated by driven charges superpose into a single wave with a shifted phase, advancing at c/n. The simple absorption-and-re-emission story predicts scattering in all directions and loss of coherence, which a good lens does not show. Use v = c/n and λ/n; leave the cartoon aside.

## Time of flight: c as a measuring tool

Because c is known exactly and is fast, measuring a time delay measures a distance, and vice versa. Distance = c × time for a one-way trip in vacuum, and half that for a round trip: d = cΔt/2. Radar, lidar, laser rangefinders, GPS, and fibre-optic fault locators are all this equation with different clocks. GPS is the extreme case: signals travel about 20,000 km from satellite to receiver, taking about 67 ms, and position accuracy of one metre demands timing accuracy of about 3 ns. That is why GPS satellites carry atomic clocks and why relativity corrections, which shift those clocks, cannot be ignored.

In a cable or fibre, use v = c/n, not c. A signal in typical coaxial cable with n ≈ 1.5 travels at about 2.0 × 10⁸ m/s, roughly 5 ns per metre. A 100 m network cable adds about 0.5 μs one way. In a workshop, that delay is invisible. In a computer, where a clock cycle is a fraction of a nanosecond, a few centimetres of wire is a significant fraction of a cycle, and signal speed sets layout rules. Same equation, different scale, real consequences.

## Dispersion, briefly

If n depends on frequency, n = n(f), different colours travel at slightly different speeds in the material and bend by different amounts at a surface. That is **dispersion**. In glass, blue light has a slightly larger n than red, bends more in a prism, and the spectrum spreads. In optical fibre, dispersion spreads a short pulse in time, because its frequency components arrive at slightly different times, limiting data rate over long distances. Vacuum has no dispersion: n = 1 at all frequencies. Whenever a problem says "in vacuum" or "in air, approximately", use c = fλ directly. Whenever it names glass or water with one n value, use that n for the stated colour and do not invent variation.

## Worked checks

**Check 1 — c from constants, with units.** ε₀μ₀ = (8.854 × 10⁻¹² C²/(N·m²))(1.2566 × 10⁻⁶ T·m/A). Using 1 T = 1 N/(A·m) and 1 C = 1 A·s, the units reduce to s²/m². Numerically ε₀μ₀ = 1.113 × 10⁻¹⁷ s²/m², square root 3.336 × 10⁻⁹ s/m, reciprocal 2.998 × 10⁸ m/s. The unit check is not decoration: if your ε₀ is off by 10³, the speed is off by about 32, and the unit trail shows where.

**Check 2 — wavelength in water.** Green light, λ_vacuum = 532 nm, enters water, n = 1.33. Frequency f = c/λ = 2.998 × 10⁸/(5.32 × 10⁻⁷) = 5.64 × 10¹⁴ Hz, unchanged in water. Speed v = c/1.33 = 2.25 × 10⁸ m/s. Wavelength in water λ = v/f = 4.00 × 10⁻⁷ m = 400 nm, also λ_vacuum/n = 532/1.33 = 400 nm. Two routes, same answer.

**Check 3 — radar range.** A radar pulse returns after 40 μs. Round-trip distance cΔt = 3.00 × 10⁸ × 4.0 × 10⁻⁵ = 12,000 m, so the target is 6.0 km away. Forgetting the factor of two is the classic error; state "round trip" in your working so the factor is visible.

## Calculation exercises

1. Compute c from ε₀ = 8.854 × 10⁻¹² and μ₀ = 4π × 10⁻⁷, showing the product, its square root, and the reciprocal.
2. An FM station broadcasts at 98.1 MHz. Find λ in vacuum and the length of a quarter-wave antenna.
3. Red light has λ = 650 nm in vacuum. Find f. It enters glass, n = 1.50; find v and λ in the glass.
4. A laser rangefinder measures a round-trip time of 2.0 μs to a wall. How far is the wall? What timing resolution is needed for 1.0 cm distance resolution?
5. Light takes 8 minutes 20 seconds from Sun to Earth. Compute the distance in metres and in kilometres.
6. A fibre has n = 1.46 and length 10 km. Find the one-way signal delay. Compare with vacuum over the same length.
7. Diamond has n = 2.42. Find v in diamond and λ in diamond for light of λ_vacuum = 589 nm. Why does a high n make diamond sparkle, qualitatively? (Topic 8 returns to this.)
8. A material has κε = 2.25, κ_m = 1.00. Find n and v. A wave of f = 5.0 × 10¹⁴ Hz travels in it; find λ in the material and in vacuum.

## Essay prompts

1. Explain why measuring ε₀ and μ₀ on a bench determines the speed of light, and what Maxwell could legitimately conclude when the number matched the optical measurements. What would a mismatch have meant?
2. "When light enters glass it slows down, so its frequency must drop, since v = fλ." Find the flaw. Which quantity is fixed by the source and boundary, and what adjusts instead?
3. GPS, radar, and a laser rangefinder all use d = cΔt or d = cΔt/2. Explain the factor of two, and why a one-metre GPS error corresponds to only about 3 ns of clock error. What does that imply about the clocks?

## Solutions

1. μ₀ = 1.2566 × 10⁻⁶. Product = 1.113 × 10⁻¹⁷ s²/m². Root = 3.336 × 10⁻⁹ s/m. Reciprocal = 2.998 × 10⁸ m/s.
2. λ = c/f = 2.998 × 10⁸/(9.81 × 10⁷) = 3.06 m. Quarter-wave: 0.76 m. That is why car antennas and rooftop elements are of order a metre.
3. f = 2.998 × 10⁸/(6.50 × 10⁻⁷) = 4.61 × 10¹⁴ Hz. v = c/1.50 = 2.00 × 10⁸ m/s. λ_glass = 650/1.50 = 433 nm.
4. d = cΔt/2 = 3.00 × 10⁸ × 2.0 × 10⁻⁶/2 = 300 m. For Δd = 0.010 m, Δt = 2Δd/c = 6.7 × 10⁻¹¹ s, about 67 ps.
5. t = 500 s. d = 2.998 × 10⁸ × 500 = 1.50 × 10¹¹ m = 1.50 × 10⁸ km. This is one astronomical unit, approximately.
6. v = c/1.46 = 2.05 × 10⁸ m/s. Delay = 10,000/(2.05 × 10⁸) = 4.87 × 10⁻⁵ s, about 49 μs. Vacuum: 33 μs. The fibre adds about 16 μs over 10 km.
7. v = c/2.42 = 1.24 × 10⁸ m/s. λ = 589/2.42 = 243 nm. High n bends light strongly and, Topic 8, gives a small critical angle, so light reflects internally many times before escaping: sparkle.
8. n = √2.25 = 1.50. v = 2.00 × 10⁸ m/s. λ_material = v/f = 4.0 × 10⁻⁷ m = 400 nm. λ_vacuum = c/f = 600 nm. Ratio 600/400 = 1.50 = n, as required.

## Summary

c = 1/√(μ₀ε₀) = 2.998 × 10⁸ m/s, exact in SI by definition, and c = fλ for every electromagnetic wave in vacuum. In matter, v = c/n, frequency is unchanged, and wavelength shortens to λ/n. Time-of-flight, d = cΔt or cΔt/2, turns c into a ruler from radar to GPS. You can now convert between f and λ, apply n correctly without changing f, and estimate delays at any scale. Forward: Topic 3 describes the wave itself — plane waves, and the fixed relation between E and B.
