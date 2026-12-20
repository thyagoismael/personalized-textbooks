# Topic 4 — Energy, the Poynting Vector, and Intensity

Sunlight warms your skin. A microwave oven heats food. A phone antenna delivers a signal so weak that the received power is measured in picowatts, yet it carries a conversation. All three are the same bookkeeping: electromagnetic fields store energy per volume, and a travelling wave transports that energy per area per time. This topic gives the two formulas that quantify it — energy density u and the Poynting vector S — and the averaged quantity engineers actually specify, intensity I. Get the factors of two right here; they are the difference between a correct link budget and one wrong by 3 decibels.

## Energy density in the fields

From electrostatics, an electric field stores energy per volume u_E = (1/2)ε₀E². From magnetostatics, a magnetic field stores u_B = B²/(2μ₀). In a plane wave in vacuum, E = cB and c² = 1/(μ₀ε₀), so:

$$ u_B = B²/(2μ₀) = E²/(2μ₀c²) = (1/2)ε₀E² = u_E $$

The energy is split exactly half electric, half magnetic, at every point and instant. Total energy density:

$$ u = u_E + u_B = ε₀E² = B²/μ₀ $$

Unit: joule per cubic metre, J/m³. Note u follows E², so for a sinusoidal wave u oscillates between zero and ε₀E₀² at twice the wave frequency, and its time average is:

$$ average u = (1/2)ε₀E₀² $$

because the average of cos² over a cycle is 1/2. Amplitude versus average is the recurring trap. E₀ is a peak. Energy and power formulas with E₀ carry a 1/2 after averaging; formulas with the root-mean-square field E_rms = E₀/√2 do not. State which field you are using, every time.

> **Misconception:** "Most of the wave's energy is in E, because B is numerically small." The energy densities are equal, as shown above. B is small in tesla and the coefficient 1/(2μ₀) is large, about 4 × 10⁵ in SI units. Numerical size across different units tells you nothing; u_E and u_B are the comparison, and they match.

## The Poynting vector: energy flux

The **Poynting vector** S gives the direction and rate of energy flow per area:

$$ S = (1/μ₀) E × B $$

Unit: watt per square metre, W/m². Direction: E × B, which for a plane wave is the travel direction, as it must be: energy moves with the wave. Magnitude for a plane wave: S = EB/μ₀ = E²/(μ₀c) = ε₀cE², using B = E/c and 1/(μ₀c) = ε₀c. Compare with u = ε₀E²: S = cu. That is exactly right physically — energy density u, moving at speed c, gives flux cu, the same structure as mass density times velocity giving mass flux. If a derived S does not equal cu for a vacuum plane wave, an algebra error is present.

S is instantaneous. For a sinusoidal wave, S oscillates as cos², between zero and S_max = ε₀cE₀². Detectors and specifications use the time average, the **intensity**:

$$ I = average S = (1/2)ε₀cE₀² = ε₀cE_rms² = E_rms²/Z₀ = E₀²/(2Z₀) $$

with Z₀ = 377 Ω. All four forms are the same number; choose the one matching your given quantity. Intensity is power per area crossing a surface perpendicular to travel. If the surface is tilted by angle θ from perpendicular, intercepted power is I A cos θ — the same cosine law as sunlight on a tilted solar panel, and the reason panels are aimed.

## Power, area, and distance

Total power crossing area A at normal incidence is P = IA. For a source radiating equally in all directions, an **isotropic radiator**, power P spreads over sphere area 4πr², so:

$$ I(r) = P/(4πr²) $$

Intensity falls as 1/r², field amplitude as 1/r. Real antennas are not isotropic; they concentrate power in preferred directions, described by gain, but the 1/r² spreading in free space remains. Doubling distance quarters intensity and halves E₀. A receiver collecting area A_eff captures P_received = I A_eff, before losses. These two lines, I = P/(4πr²) and P = IA, are the skeleton of every radio link budget, solar-panel estimate, and laser-safety calculation.

Reference intensities anchor intuition. Sunlight at Earth's surface on a clear day: about 1000 W/m². At the top of the atmosphere: about 1360 W/m², the solar constant. A 1 mW laser pointer focused to a 1 mm diameter spot: area about 7.9 × 10⁻⁷ m², intensity about 1300 W/m², comparable to sunlight in W/m² but concentrated on the retina by the eye's lens, which is why it is dangerous. A phone receiving −90 dBm, that is 10⁻¹² W, over an effective area of order 0.01 m², works with intensity near 10⁻¹⁰ W/m² and E_rms near 2 × 10⁻⁴ V/m. The dynamic range of useful intensities spans more than thirteen orders of magnitude; powers of ten must be handled carefully, not feared.

> **Misconception:** "Intensity and amplitude are interchangeable; doubling the field doubles the power." Intensity is proportional to E₀². Double the field, quadruple the intensity and power. Halve the distance to an isotropic source, double E₀, quadruple I. Every decibel calculation in engineering rests on this square: 3 dB is a factor of two in power, about 1.41 in field; 6 dB is a factor of two in field.

## Where S points in circuits, briefly

The Poynting vector is not only for waves in free space. Around a charging capacitor, E between the plates and B circling the axis give S pointing inward, into the volume where field energy is increasing. Around a resistor carrying current, S points inward through the surface, supplying the Joule heat. Energy in circuits flows mainly in the fields outside the wires, guided by them, not inside the metal as a fluid. You do not need this for calculations in this sprint, but it corrects a durable wrong picture: wires guide electromagnetic energy; the fields carry it. That is why cable geometry, spacing, and dielectric matter at high frequency even when resistance is negligible.

## Worked checks

**Check 1 — sunlight fields from intensity.** I = 1000 W/m². E_rms = √(I Z₀) = √(1000 × 377) = √377,000 ≈ 614 V/m. E₀ = √2 E_rms ≈ 868 V/m. B₀ = E₀/c ≈ 2.9 × 10⁻⁶ T. Average energy density: u_avg = I/c = 1000/(3.00 × 10⁸) = 3.3 × 10⁻⁶ J/m³. Tiny energy per volume, delivered at c, gives a kilowatt per square metre. Speed compensates for sparseness.

**Check 2 — isotropic source.** A 100 W isotropic radiator at r = 10 m: I = 100/(4π × 100) = 0.0796 W/m². E_rms = √(0.0796 × 377) = 5.48 V/m. At r = 20 m, I quarters to 0.0199 W/m² and E_rms halves to 2.74 V/m. Check the scaling, not only the numbers.

**Check 3 — solar panel.** A panel of area 1.6 m², efficiency 20 percent, in 1000 W/m² sunlight, facing the Sun: electrical power = 0.20 × 1000 × 1.6 = 320 W. Tilted 60 degrees from facing, intercepted power falls by cos 60° = 0.50, giving about 160 W before other losses. Angle is not a detail; it is a factor of two.

## Calculation exercises

1. A plane wave has E₀ = 100 V/m in vacuum. Find B₀, I, and average energy density.
2. Intensity is 5.0 W/m². Find E_rms, E₀, and B₀.
3. A 60 W isotropic source: find I and E_rms at r = 1.0 m and r = 3.0 m.
4. A laser delivers 5.0 mW into a circular spot of diameter 2.0 mm. Find I in the spot and E₀.
5. Sunlight I = 1360 W/m² at top of atmosphere. Find E₀, B₀, and the power intercepted by a satellite panel of area 10 m² facing the Sun.
6. A receiver needs I = 1.0 × 10⁻¹⁰ W/m² minimum. A transmitter radiates 10 W isotropically. Find the maximum range, ignoring losses. Comment on why real systems do better or worse.
7. E_rms doubles while frequency stays fixed. By what factor do I, average u, and B₀ change?
8. A wave has I = 2.0 × 10³ W/m² on a surface tilted 30 degrees from normal incidence, area 0.50 m². Find intercepted power. Repeat at 60 degrees.

## Essay prompts

1. Explain, with the u and S formulas, why S = cu for a vacuum plane wave must hold physically, and how you would use it to catch an algebra error.
2. "Doubling transmitter power doubles the range." Attack this using I = P/(4πr²). What power increase actually doubles range, and what does that imply for battery-powered devices?
3. Energy in a circuit flows in the fields outside the wires. Explain the charging-capacitor or resistor example in words, and one practical consequence for high-frequency cable design.

## Solutions

1. B₀ = 100/(3.00 × 10⁸) = 3.33 × 10⁻⁷ T. I = E₀²/(2Z₀) = 10,000/754 = 13.3 W/m². u_avg = I/c = 4.4 × 10⁻⁸ J/m³. Also (1/2)ε₀E₀² = 0.5 × 8.854 × 10⁻¹² × 10⁴ = 4.4 × 10⁻⁸ J/m³. Agrees.
2. E_rms = √(I Z₀) = √(5.0 × 377) = 43 V/m. E₀ = 61 V/m. B₀ = E₀/c = 2.0 × 10⁻⁷ T.
3. At 1.0 m: I = 60/(4π) = 4.77 W/m², E_rms = √(4.77 × 377) = 42 V/m. At 3.0 m: I = 4.77/9 = 0.530 W/m², E_rms = 42/3 = 14 V/m.
4. Area = π(1.0 × 10⁻³)² = 3.14 × 10⁻⁶ m². I = 5.0 × 10⁻³/3.14 × 10⁻⁶ = 1.6 × 10³ W/m². E₀ = √(2 I Z₀) = √(2 × 1600 × 377) ≈ 1.1 × 10³ V/m.
5. E₀ = √(2 × 1360 × 377) = 1013 V/m. B₀ = 3.4 × 10⁻⁶ T. Power = IA = 1360 × 10 = 13.6 kW intercepted, before efficiency.
6. r = √(P/(4πI)) = √(10/(4π × 10⁻¹⁰)) = √(7.96 × 10⁹) = 8.9 × 10⁴ m, about 89 km. Real systems do better with antenna gain and sensitive receivers, worse with absorption, obstruction, and interference.
7. I and average u increase by factor 4. B₀ doubles, since B₀ = E₀/c and E₀ doubles with E_rms.
8. P = IA cos θ. At 30 degrees: 2000 × 0.50 × 0.866 = 866 W. At 60 degrees: 2000 × 0.50 × 0.50 = 500 W.

## Summary

Energy density in a vacuum plane wave is u = ε₀E², half electric and half magnetic. The Poynting vector S = (1/μ₀)E × B gives energy flux, with S = cu, and intensity I = (1/2)ε₀cE₀² = E_rms²/Z₀ is its time average. Power is IA with a cosine for tilt, and isotropic spreading gives I = P/(4πr²). You can now move between I, E₀, E_rms, B₀, and u without losing factors of two, and estimate received power versus distance. Forward: Topic 5 — the wave also carries momentum, and pushes on what it hits.
