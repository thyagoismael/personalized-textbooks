# Topic 7 — Antennas: Dipole Radiation

A phone with no visible antenna talks to a tower kilometres away on a fraction of a watt. A broadcast tower radiates kilowatts from a structure tens of metres tall. Both are antennas: devices that convert guided field energy on wires, Topic 3, into free-space waves, and back. The simplest useful model is the oscillating electric dipole. Understand its pattern, its power, and why size compared with wavelength decides almost everything, and antenna specifications stop being magic numbers.

## The oscillating dipole

An **electric dipole** is two opposite charges separated by a small distance. If charges oscillate, dipole moment p(t) = p₀ cos(ωt) along, say, the z axis, with p₀ = q₀d for charge amplitude q₀ and separation d. Accelerating charges radiate. In the far field, distance r much larger than wavelength λ and much larger than antenna size, radiated fields form a spherical wave travelling outward. Electric field is transverse, along the θ direction in spherical coordinates, magnetic field along φ, circling the axis. E and B are in phase, E = cB, and S points radially outward. Locally it looks like a plane wave. Globally amplitude falls as 1/r and depends on angle.

Far-field intensity pattern for a short dipole is:

$$ I(r,θ) proportional to sin²θ / r² $$

θ is angle from the dipole axis. Maximum broadside, θ = 90 degrees, in the plane perpendicular to the antenna. Zero along the axis, θ = 0 and 180 degrees. A vertical broadcast antenna radiates horizontally toward listeners and not straight up. A dipole lying horizontal has nulls off its ends. Orientation is not a detail; it can be the difference between signal and silence.

Total radiated power for an ideal oscillating dipole, time averaged, is:

$$ P_rad = μ₀ p₀² ω⁴/(12π c) $$

ω = 2πf is angular frequency. The ω⁴ dependence is brutal: at fixed dipole moment amplitude, doubling frequency multiplies radiated power by sixteen. That is why small antennas work at high frequency and why power lines at 50 Hz radiate negligibly despite large currents: wavelength is 6000 km, structures are tiny fractions of λ, radiation is inefficient, energy stays guided or stored. It is also Rayleigh scattering of sunlight by air molecules, blue scattered more than red because ω⁴ favours short wavelengths. Same formula family, different system.

## Radiation resistance and efficiency

An antenna fed with rms current I_rms at its terminals radiating power P_rad is modelled as a resistor:

$$ R_rad = P_rad/I_rms² $$

**Radiation resistance** R_rad is not a physical resistor heating up. It is the resistance that would absorb the same power the antenna radiates. Real antennas also have loss resistance R_loss from conductor and ground losses, heating. Efficiency is R_rad/(R_rad + R_loss). A half-wave dipole, length near λ/2, has R_rad ≈ 73 Ω in free space, a convenient match to 50 or 75 Ω cable. Feeding 100 W to a lossless 73 Ω dipole needs I_rms = √(100/73) = 1.17 A at the feed point.

Short antennas have tiny R_rad. For an idealised uniform-current short dipole of length L much less than λ, R_rad ≈ 80π²(L/λ)² Ω. A real centre-fed short dipole has roughly triangular current distribution and about one quarter of that, near 20π²(L/λ)². Either way, scaling is (L/λ)². At L = 0.10λ, uniform model gives 80π² × 0.010 = 7.9 Ω. At L = 0.010λ, 0.079 Ω. A few ohms of ground loss then eat most of the power. This is why AM broadcast antennas are tall towers, why a phone antenna at 900 MHz, λ = 0.33 m, can be centimetres long with tricks and matching, and why a 100 MHz FM dipole, λ = 3.0 m, is about 1.5 m tip to tip.

Near field versus far field matters. Within roughly λ/(2π) of a small antenna, stored reactive fields dominate, E and B are largely out of phase, and S sloshes rather than escaping. That region couples to nearby objects, detunes antennas, and is where wireless power transfer operates by design. Far beyond λ/(2π) and beyond antenna size, radiation fields dominate and 1/r amplitude, 1/r² intensity hold. For 100 MHz, λ/(2π) = 0.48 m. For 2.4 GHz Wi-Fi, λ = 0.125 m and λ/(2π) = 0.020 m. Your hand near a phone antenna is in its near field and changes its behaviour. That is physics, not a defect unique to one brand.

## Gain, pattern, and link budget

**Gain** G compares intensity in a favoured direction with an isotropic radiator of same total power. Half-wave dipole gain is about 1.64, or 2.15 dBi, where dBi means decibels relative to isotropic. Intensity at distance r in the maximum direction is I = P_t G/(4πr²), with transmitted power P_t. A 100 W dipole at r = 10 km broadside: I = 100 × 1.64/(4π × 10⁸) = 1.3 × 10⁻⁷ W/m², E_rms = √(I Z₀) = 7.0 × 10⁻³ V/m. Receivers work with millivolts per metre and far less.

Receiving is reciprocal: same pattern and gain apply. Effective area A_eff of a receiving antenna is related to gain by A_eff = Gλ²/(4π). Received power P_r = I A_eff. Combining gives the Friis transmission formula for free space, matched polarisation and impedance:

$$ P_r = P_t G_t G_r (λ/(4πr))² $$

Example: P_t = 1.0 W, G_t = G_r = 1.58, about 2 dBi each, λ = 0.125 m, r = 100 m. Then P_r = 1.0 × 2.50 × (0.125/(1257))² = 2.5 × 10⁻⁸ W, about −46 dBm. Free-space loss grows as r² and as frequency squared at fixed gain, because effective area shrinks with λ². Higher frequency links compensate with higher gain antennas of same physical size. Trade-offs, not slogans.

Polarisation must match. A vertical dipole receiving a horizontally polarised wave ideally gets nothing. Real environments scatter and rotate polarisation, so nulls fill in partially. Still, rotating a receiving antenna 90 degrees can cost tens of decibels in clean conditions. Topic 4 cosine law for panels has its antenna analogue: projected effective area and field alignment.

> **Misconception:** "A bigger antenna always receives more power, and a small antenna cannot radiate efficiently at any frequency." Size relative to wavelength is the variable. A centimetre antenna is hopeless at 1 MHz, λ = 300 m, and reasonable at 2.4 GHz, λ = 12.5 cm, with matching. Gain, efficiency, pattern, polarisation, and matching decide received power, not physical size alone.

## Worked checks

**Check 1 — pattern.** Dipole intensity at θ = 30 degrees from axis, relative to broadside maximum: sin²30° = 0.25. Field amplitude relative: sin 30° = 0.50. Power quarter, field half. Same square law as Topic 2.

**Check 2 — frequency scaling.** Same dipole moment amplitude, f doubles. P_rad scales ω⁴, factor 16. If instead antenna length is fixed and current fixed, R_rad scaling with (L/λ)² gives factor 4 when f doubles, because λ halves. Different quantities held fixed, different scaling. State what is fixed before quoting a power law.

**Check 3 — units.** Friis factor (λ/(4πr))² is dimensionless. P_r in watts. If r = λ/(4π), factor is 1, but that distance is inside near field for typical antennas, so formula is being used outside its domain. Limiting cases must respect assumptions: far field, free space, matched.

## Calculation exercises

1. Find λ and quarter-wave length at 900 MHz. Why can a phone antenna be small?
2. Short uniform-current dipole L = 0.050λ: find R_rad from 80π²(L/λ)². If R_loss = 2.0 Ω, estimate efficiency using that R_rad.
3. A half-wave dipole R_rad = 73 Ω radiates 50 W. Find feed I_rms. If R_loss = 5.0 Ω, find efficiency and total input power for 50 W radiated.
4. Dipole transmitter P_t = 50 W, gain 1.64, receiver broadside at r = 100 m. Find I and E_rms there.
5. Friis: P_t = 0.10 W, G_t = G_r = 1.0, λ = 0.33 m, r = 1.0 km. Find P_r in watts and dBm. dBm is 10 log₁₀(P/1 mW).
6. Dipole pattern: relative intensity at θ = 60 degrees and θ = 10 degrees from axis.
7. Near-field scale λ/(2π) at 1.0 MHz and at 2.4 GHz. Comment on hand effects and AM towers.
8. A receiving dipole gain 1.64 at λ = 3.0 m: find effective area A_eff = Gλ²/(4π). Compare with physical wire area qualitatively.

## Essay prompts

1. Why do power lines not radiate away their energy, while a phone antenna does, though both carry alternating current? Use λ, L/λ, R_rad, and ω⁴ carefully.
2. Explain gain without violating energy conservation. Where does extra intensity in one direction come from? What does a high-gain antenna sacrifice?
3. A link fails when the receiver is rotated 90 degrees, then works again indoors with reflections. Explain using polarisation, pattern nulls, and multipath. What would you test first?

## Solutions

1. λ = c/f = 3.00 × 10⁸/9.00 × 10⁸ = 0.333 m. Quarter wave = 0.083 m = 8.3 cm. Phone structures are a reasonable fraction of λ, and matching networks help. Small in metres, not small in wavelengths.
2. R_rad = 80π² × 0.0025 = 1.97 Ω, about 2.0 Ω. Efficiency = 1.97/(1.97 + 2.0) = 0.50, about 50 percent. Real triangular-current short dipole R_rad would be lower and efficiency worse.
3. I_rms = √(50/73) = 0.83 A. Efficiency = 73/(73 + 5) = 0.936, about 94 percent. Input power = 50/0.936 = 53 W, about 3 W heating losses.
4. I = P_t G/(4πr²) = 50 × 1.64/(4π × 10⁴) = 6.5 × 10⁻⁴ W/m². E_rms = √(6.5 × 10⁻⁴ × 377) = 0.50 V/m.
5. P_r = 0.10 × (0.33/(4π × 1000))² = 0.10 × 6.9 × 10⁻¹⁰ = 6.9 × 10⁻¹¹ W. In dBm: 10 log₁₀(6.9 × 10⁻¹¹/10⁻³) = 10 log₁₀(6.9 × 10⁻⁸) ≈ −72 dBm. Weak but receivable by a good receiver.
6. sin²60° = 0.75. sin²10° = 0.030. Near the axis, intensity collapses. Nulls are real design constraints.
7. At 1.0 MHz, λ = 300 m, λ/(2π) = 48 m. At 2.4 GHz, λ = 0.125 m, scale = 0.020 m = 2.0 cm. Hand within centimetres perturbs phone antenna near field. AM antenna near field extends tens of metres, and efficient radiator needs height comparable to λ/4 = 75 m.
8. A_eff = 1.64 × 9.0/(4π) = 1.17 m². Far larger than wire cross-section area. Effective area is an electromagnetic capture area set by λ and gain, not metal area. Long wavelengths capture from large effective area, which helps reception and hurts compactness.

## Summary

An oscillating dipole radiates far-field intensity proportional to sin²θ/r², total power proportional to ω⁴ at fixed dipole moment, with nulls along its axis. Radiation resistance and efficiency decide how much input power escapes versus heats losses; size in wavelengths, gain, pattern, polarisation, and matching decide link budgets through Friis's formula. **What you can now do:** estimate dipole pattern, R_rad scaling, intensity versus distance, and received power. Forward: Topic 8 — put energy, momentum, and stress into conservation laws and audit whole systems.
