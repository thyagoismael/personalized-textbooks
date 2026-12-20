# Topic 6 — Photons and Black-Body Radiation

A piece of iron heated in a forge glows dull red, then orange, then near-white. The colour depends on temperature, not on whether the iron is pure, rusty, or shaped like a horseshoe — to a good approximation, and exactly in the ideal limit. That universality made black-body radiation a perfect test of theory, and classical theory failed it catastrophically, predicting infinite energy at short wavelengths: the ultraviolet catastrophe. Planck's fix in 1900, quantised energy exchange, is where quantum physics starts. This topic derives the spectrum from Bose-Einstein statistics with μ = 0, so you see the 1900 result as a corollary of Topic 5 rather than a historical accident.

Definitions first. A **black body** is an ideal object that absorbs all radiation falling on it at every wavelength and, in thermal equilibrium at temperature T, emits a spectrum depending only on T. A small hole in a heated cavity is the practical realisation: radiation escaping the hole has bounced inside many times and equilibrated with the walls. **Spectral radiance** B_λ(T) is power emitted per unit area, per unit solid angle, per unit wavelength interval. **Spectral energy density** u(ε) is electromagnetic energy per unit volume per unit photon-energy interval inside the cavity. The two are proportional; we derive u and quote B where engineering needs it.

Photons are bosons with ε = pc = hc/λ, two polarisations, and μ = 0 because photon number is not conserved: walls emit and absorb photons freely, so equilibrium adjusts the number. The density of photon states per unit volume, counting both polarisations, is g(ε) = ε²/(π² ħ³ c³). Note the ε² growth, versus √ε for massive particles, because ε = pc is linear in momentum while the number of momentum states grows as p². Mean occupation is Bose-Einstein with μ = 0: ⟨n⟩ = 1/(exp(ε/k_B T)−1). Multiply states × occupation × energy per photon:

$$ u(ε) = (ε³/(π² ħ³ c³)) × 1/(exp(ε/k_B T) − 1) $$

That is Planck's law in energy form. Every black-body fact below is this formula integrated or maximised. Established fact: measured cavity spectra follow it across the spectrum, from radio to X-ray, to high precision. It is one of the most thoroughly verified formulas in physics.

## Limits, peak, and total power

At low photon energy, ε much smaller than k_B T, exp(ε/k_B T)−1 ≈ ε/k_B T, so u(ε) ≈ ε² k_B T/(π² ħ³ c³): the Rayleigh-Jeans law, classical equipartition per mode, correct at long wavelengths. At high energy, ε much larger than k_B T, the −1 is negligible and u(ε) ≈ (ε³/(π² ħ³ c³)) exp(−ε/k_B T): the Wien tail, exponentially suppressed. Classical theory kept the Rayleigh-Jeans form at all energies, so u grew as ε² forever and total energy diverged — the ultraviolet catastrophe. The Bose-Einstein denominator is precisely the cutoff that saves it: modes with ε well above k_B T are barely occupied, ⟨n⟩ ≈ exp(−ε/k_B T), however many such modes exist. Quantum statistics is not a small correction here; it is the difference between finite and infinite.

Integrating u(ε) over all ε gives total energy density U/V = a T⁴, with a = 7.566 × 10⁻¹⁶ J/(m³·K⁴). Power radiated per unit area from a black surface is σT⁴, the **Stefan-Boltzmann law**, σ = 5.670 × 10⁻⁸ W/(m²·K⁴). At T = 300 K: σT⁴ = 5.670 × 10⁻⁸ × 8.1 × 10⁹ = 459 W/m². Your body surface, near 310 K with emissivity close to 1 in the infrared, radiates roughly 520 W/m² gross, while absorbing about 460 W/m² from room-temperature surroundings; the net, tens of watts, is part of your heat balance. At T = 5800 K, the Sun's surface: σT⁴ = 6.4 × 10⁷ W/m², 64 megawatts per square metre. The T⁴ law is unforgiving in both directions: double T, sixteen times the power.

The spectrum peaks where u(ε) is maximal, at ε_peak ≈ 2.82 k_B T in energy form; in wavelength form, **Wien's displacement law** λ_max T = 2.898 × 10⁻³ m·K. (The two peaks differ because per-unit-energy and per-unit-wavelength spectra weight intervals differently; both are correct, for different questions. State which spectrum you mean.) At 300 K, λ_max = 9.7 μm, mid-infrared: thermal cameras work near 8–14 μm for exactly this reason. At 5800 K, λ_max = 500 nm, green, near the middle of the visible band — and human vision peaks near 555 nm, no coincidence worth over-interpreting but a real match between sensor and source. Mean photon energy is 2.701 k_B T: at 300 K, 0.070 eV; at 5800 K, 1.35 eV. Photon number density is proportional to T³; the cosmic microwave background at T = 2.725 K contains about 4.1 × 10⁸ photons per cubic metre, roughly 410 per cubic centimetre, a measured relic of the early universe whose Planck spectrum is established observational fact.

Real surfaces emit ε_rad σT⁴, where **emissivity** ε_rad (not to confuse with photon energy ε; context decides) ranges from near 1 for soot and skin in the infrared to about 0.03 for polished aluminium. Kirchhoff's law: emissivity equals absorptivity at each wavelength in equilibrium, so shiny surfaces are poor emitters and poor absorbers — the physics of emergency blankets and of why a polished kettle cools slowly by radiation. Engineering thermal design is Planck's law plus emissivity tables plus geometry. Get the spectrum right first; then argue about surfaces.

> **Misconception:** "A black body is black, so it does not emit visible light." "Black" means it absorbs all incident radiation, not that it emits none. At 5800 K a black body is blindingly bright; the Sun is a good black body. A black body at room temperature looks black in visible light because its emission peaks at 9.7 μm and its visible emission is negligible, while it absorbs visible light falling on it.

> **Misconception:** "Planck's law is about hot objects only; cold things do not radiate." Everything above 0 K radiates σT⁴ per unit area times emissivity. Ice at 273 K radiates 315 W/m². Net heat flow depends on the difference of T⁴ between object and surroundings, which is why a clear night sky, radiatively cold, frosts car roofs while cloudy nights do not.

## Worked checks

**Check 1 — filament.** A lamp filament at 2800 K: λ_max = 2.898 × 10⁻³/2800 = 1.04 μm, infrared. Most of its radiation is heat, not visible light; visible efficiency of incandescent lamps is a few percent, a direct consequence of Planck's law, not bad engineering. Raising T to 3200 K shifts λ_max to 0.91 μm and improves visible fraction, but tungsten melts at 3695 K and evaporates faster when hot. The spectrum sets the trade-off.

**Check 2 — occupation of a visible mode in sunlight.** λ = 500 nm, ε = hc/λ = 2.48 eV, T = 5800 K, k_B T = 0.500 eV, x = 4.96, ⟨n⟩ = 0.0071. Per mode, occupation is far below 1: sunlight is not a highly occupied field mode by mode, unlike a laser. Its brightness comes from the enormous number of modes. Contrast a radio mode at 100 MHz, ε = 4.14 × 10⁻⁷ eV, at 300 K: x = 1.6 × 10⁻⁵, ⟨n⟩ ≈ 62,000. Radio modes are classically occupied; visible modes at ordinary temperatures are quantum-sparse. Same formula, opposite regimes.

**Check 3 — Stefan-Boltzmann scaling.** A surface at 600 K radiates σ(600)⁴ = 5.670 × 10⁻⁸ × 1.296 × 10¹¹ = 7350 W/m², exactly 16 times the 300 K value 459 W/m². Net exchange with 300 K surroundings: 7350 − 459 = 6890 W/m². Always compute net as difference of fourth powers, never σ(T₁−T₂)⁴, a common algebra error that underestimates badly.

**Check 4 — Wien tail estimate.** At T = 300 K, fraction of emission in the visible is essentially zero: a 500 nm photon has x = 2.48/0.0259 = 96, occupation exp(−96) ≈ 10⁻⁴². No measurable visible glow from room-temperature objects, ever. At 1000 K, x for 500 nm is 28.8, still tiny; dull red glow at 1000 K comes from the red end, 700 nm, ε = 1.77 eV, x = 20.5. The exponential tail explains why glow colour is such a sensitive thermometer.

Interpretation discipline: Planck's law describes equilibrium radiation. A laser, an LED, and a fluorescent tube are not black bodies and do not follow it; their spectra reflect non-equilibrium occupation, μ effectively nonzero for the emitting transition. Calling any bright source "black-body-like" without checking equilibrium is a category error. The Sun's spectrum is close to Planckian because its emitting layer is dense and near local equilibrium; the cosmic microwave background is Planckian to parts in 10⁵ because it was in equilibrium early and expansion preserved the shape. Same formula, different justifications.

## Calculation exercises

1. Compute λ_max and σT⁴ for T = 310 K (skin), 1000 K, and 5800 K.
2. A black surface of area 0.50 m² at 400 K faces surroundings at 300 K. Compute gross emitted power and net radiative power loss.
3. Compute mean photon energy 2.701 k_B T in eV at 300 K and at 2.725 K. For the cosmic background, also compute λ_max.
4. A tungsten filament has emissivity 0.35 and temperature 2800 K. Compute radiated power per unit area. Compare with a black body at the same T.
5. For λ = 10 μm radiation at T = 300 K, compute photon energy in eV, x = ε/k_B T, and ⟨n⟩. Is this mode classically or quantum occupied?
6. Two black plates at 500 K and 300 K exchange radiation. Compute net flux. Then compute the wrong answer σ(500−300)⁴ and the ratio.
7. Estimate the temperature of a star whose spectrum peaks at λ_max = 290 nm. Compute its σT⁴. (This is roughly a hot B-type star.)
8. A thermal camera detects 8–14 μm. Using Wien's law, for what temperature range does λ_max fall inside this band? Comment on why the band suits room-temperature scenes.

## Essay prompts

1. Explain the ultraviolet catastrophe to a shopkeeper: what classical theory predicted, why it was absurd, and what single change in counting removed the infinity.
2. "The Sun is yellow because it is a 5800 K black body peaking at 500 nm, which is green." Untangle this: peak of which spectrum, what the eye integrates, and why colour names mislead here.
3. A polished aluminium sheet and a soot-blackened sheet sit in the same hot oven until both reach oven temperature, then are removed. Which cools faster by radiation, which absorbs more sunlight afterwards, and what law ties the two answers together?

## Solutions

1. 310 K: λ_max = 9.35 μm; σT⁴ = 524 W/m². 1000 K: 2.90 μm; 56,700 W/m². 5800 K: 0.500 μm; 6.42 × 10⁷ W/m². Each doubling of T multiplies power by 16.
2. Gross: 0.50 × σ(400)⁴ = 0.50 × 1452 = 726 W. Net: 0.50 × σ(400⁴−300⁴) = 0.50 × (1452−459) = 497 W. Absorption from surroundings is not negligible; net is the design number.
3. At 300 K: 2.701 × 0.0259 = 0.070 eV. At 2.725 K: k_B T = 2.35 × 10⁻⁴ eV, mean = 6.3 × 10⁻⁴ eV. λ_max = 2.898 × 10⁻³/2.725 = 1.06 mm, microwave, as the name says.
4. Black: σ(2800)⁴ = 3.49 × 10⁶ W/m². With emissivity 0.35: 1.22 × 10⁶ W/m². Real filaments radiate about a third of black-body power at the same temperature; the rest of the electrical input leaves by conduction and convection or not at all in vacuum.
5. ε = hc/λ: using hc = 1240 eV·nm, λ = 10,000 nm, ε = 0.124 eV. x = 0.124/0.0259 = 4.79. ⟨n⟩ = 1/(e^4.79−1) = 0.0084. Quantum-sparse per mode, despite being infrared. Classical occupation needs ε well below k_B T, i.e. wavelengths well above about 48 μm at 300 K.
6. Net = σ(500⁴−300⁴) = 5.670 × 10⁻⁸ × (6.25 × 10¹⁰ − 8.1 × 10⁹) = 3085 W/m². Wrong formula: σ(200)⁴ = 90.7 W/m². Ratio 34. The error is not a rounding issue; it destroys a thermal design.
7. T = 2.898 × 10⁻³/(290 × 10⁻⁹) = 9990 K, about 10,000 K. σT⁴ = 5.670 × 10⁻⁸ × 10¹⁶ = 5.67 × 10⁸ W/m², about nine times the Sun's surface flux.
8. λ_max = 8 μm gives T = 362 K; 14 μm gives T = 207 K. Room-temperature objects (290–310 K) peak at 9.3–10.0 μm, inside the band, and the atmosphere is relatively transparent there. Band choice is Wien's law plus atmospheric physics.

## Summary

Photons are μ = 0 bosons with density of states proportional to ε²; Bose-Einstein occupation then gives Planck's law, whose low-energy limit is Rayleigh-Jeans, whose high-energy Wien tail removes the ultraviolet catastrophe, and whose integrals give σT⁴ and Wien's λ_max T = 2.898 × 10⁻³ m·K. Real surfaces multiply by emissivity, and net exchange is a difference of fourth powers. You can now compute peak wavelengths, radiated and net powers, photon occupations, and mean photon energies. Forward: Topic 7 keeps the bosons but conserves their number, and cooling then forces a macroscopic fraction into one state: Bose-Einstein condensation.
