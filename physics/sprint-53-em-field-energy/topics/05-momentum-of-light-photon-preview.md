# Topic 5 — Momentum of Light and a Photon Preview

A solar sail does not care whether light is a wave or a stream of particles. Momentum arrives either way. But a photoelectric cell, a solar panel, and a radiation-damage calculation do care. Energy arrives in packets, photons, each with energy set by frequency. This topic connects the classical momentum p = U/c from Topic 4 to the photon formulas E = hf and p = h/λ. It is a preview, not full quantum mechanics. The goal is correct bookkeeping: how many photons, how much momentum each, and why total force still equals power over c.

## Photon energy and momentum

A **photon** is a quantum of electromagnetic radiation: the smallest packet in which light of a given frequency is emitted or absorbed. Its energy is:

$$ E_photon = h f = h c/λ $$

Here h = 6.626 × 10⁻³⁴ J·s is Planck's constant, f is frequency in hertz, λ is wavelength in metres, and c = fλ. Its momentum magnitude is:

$$ p_photon = h/λ = h f/c = E_photon/c $$

Direction is along travel. These two lines are consistent with Topic 4: each photon obeys E = pc, so any number of them gives total U = pc_total for a directed beam. Classical wave momentum and photon momentum are the same total, counted two ways.

A convenient unit is the electronvolt, eV: the energy an electron gains crossing 1.0 V, equal to 1.602 × 10⁻¹⁹ J. For photons, E in eV is about 1240/λ with λ in nanometres. Visible light, λ = 500 nm, gives E ≈ 2.48 eV. In joules, E = hc/λ = 6.626 × 10⁻³⁴ × 3.00 × 10⁸/(5.00 × 10⁻⁷) = 3.98 × 10⁻¹⁹ J. Momentum p = h/λ = 1.33 × 10⁻²⁷ kg·m/s. Compare an electron moving at 1.0 × 10⁶ m/s: p = 9.11 × 10⁻³¹ × 10⁶ = 9.1 × 10⁻²⁵ kg·m/s, about 690 times one green photon. Photons push gently one by one. Numbers make up for it.

Ultraviolet at λ = 254 nm, a germicidal lamp line, has E ≈ 1240/254 = 4.88 eV per photon, enough to damage DNA bonds. Radio at f = 100 MHz has E = hf = 6.626 × 10⁻³⁴ × 10⁸ = 6.6 × 10⁻²⁶ J = 4.1 × 10⁻⁷ eV. No single radio photon breaks a chemical bond. Radio heating and radio communication are collective effects of enormous photon numbers, or equivalently classical fields. Frequency decides per-photon chemistry. Intensity decides total power. Confusing those two is a durable error with safety consequences: a dim ultraviolet source can damage eyes, while a bright red source mainly heats.

## Photon flux: counting the stream

If a beam of power P consists of photons of energy E_photon, photon rate, photons per second, is N_dot = P/E_photon. A 1.0 W green beam at 500 nm: N_dot = 1.0/(3.98 × 10⁻¹⁹) = 2.5 × 10¹⁸ photons per second. Momentum delivered per second on absorption is N_dot × p_photon = 2.5 × 10¹⁸ × 1.33 × 10⁻²⁷ = 3.3 × 10⁻⁹ kg·m/s per second, which is force 3.3 × 10⁻⁹ N = P/c. Audit passes. Reflection doubles it.

Sunlight at 1360 W/m², taking a rough average photon energy of 2.0 eV = 3.2 × 10⁻¹⁹ J, gives photon flux about 1360/3.2 × 10⁻¹⁹ = 4.2 × 10²¹ photons per square metre per second. A solar cell is a photon counter with losses: each absorbed photon above the bandgap can free at most one electron-hole pair in a simple cell, excess energy becoming heat. That is why cell voltage is set by bandgap and photon energy, while current scales with photon flux. A panel in brighter light gives more current at similar voltage. Field intensity alone does not explain that. Photon counting does.

## Compton scattering: momentum you can measure

If photons carry momentum h/λ, scattering off an electron should recoil like a collision. Compton scattering confirms it. An X-ray photon hits a loosely bound electron, emerges with longer wavelength, and the electron recoils. Wavelength shift is Δλ = (h/(m_e c))(1 − cos θ), where θ is photon scattering angle and m_e is electron mass. The quantity h/(m_e c) = 2.43 × 10⁻¹² m = 2.43 pm is the Compton wavelength of the electron. Maximum shift, backscatter θ = 180 degrees, is 4.86 pm. Small against visible wavelengths, measurable against X-ray wavelengths near 0.1 nm = 100 pm. This experiment mattered because wave theory alone did not predict a wavelength shift depending on angle in that way. Momentum bookkeeping did.

You do not need to derive Compton's formula here. You need the habit: in any light-matter interaction, balance energy and momentum, per photon when counts are low or energies per photon matter, by total power when counts are huge. Lasers for propulsion, Topic 4, use total power. Photochemistry, photoelectric effect, and radiation damage use per-photon energy first.

Angular momentum also exists. Circularly polarised light carries angular momentum per photon of magnitude ħ = h/(2π), with sign set by handedness. A wave plate can flip handedness and feel torque. This preview names it so later optics does not surprise you. Calculation here stays with linear momentum.

> **Misconception:** "Photons have momentum, so they must have mass, and p = mv with v = c." Photon rest mass is zero. Momentum is p = h/λ = E/c, from relativity E² = (pc)² + (mc²)² with m = 0. Using p = mv for light is wrong even when it accidentally gives a number. Massless does not mean momentumless. It means energy and momentum are locked by E = pc.

## Worked checks

**Check 1 — red versus blue.** λ = 700 nm: E = 1240/700 = 1.77 eV, p = h/λ = 9.5 × 10⁻²⁸ kg·m/s. λ = 400 nm: E = 3.10 eV, p = 1.66 × 10⁻²⁷ kg·m/s. Shorter wavelength, more energy and momentum per photon, ratio 700/400 = 1.75 in both. At equal power, red beam has more photons per second, same total momentum flux P/c. Per-photon and total bookkeeping differ. Keep them separate.

**Check 2 — X-ray.** λ = 0.10 nm = 1.0 × 10⁻¹⁰ m. E = 1240/0.10 = 12,400 eV = 12.4 keV. p = h/λ = 6.6 × 10⁻²⁴ kg·m/s. One photon can ionise many atoms through secondary electrons. Shielding calculations start from per-photon energy and flux, not from intensity alone.

**Check 3 — limiting case.** As f → 0, photon energy and momentum go to zero, but at fixed power photon rate grows without bound and classical field description takes over. Radio engineering never counts photons. Gamma-ray engineering must. The crossover is practical, not a change in nature.

## Calculation exercises

1. Find E in eV and joules, and p, for λ = 650 nm red light.
2. Find E in eV and p for λ = 1000 nm infrared. Compare with 500 nm from the text.
3. A 6.0 W optical beam at 550 nm: find photon rate and absorption force.
4. A radio transmitter radiates 100 W at 100 MHz. Find photon energy in eV and photon rate. Comment on counting versus field description.
5. An X-ray photon λ = 0.050 nm: find E in keV and p. How many such photons per second in a 1.0 mW beam?
6. Compton backscatter: find Δλ and final λ for incident λ = 0.100 nm. Find fractional change.
7. Two beams each 1.0 W, one 400 nm, one 800 nm, reflect perfectly. Compare forces and photon rates.
8. A solar cell absorbs photons of average 2.0 eV. Incident optical power on it is 200 W. Estimate photon rate. If each photon freed one electron, what current would that be, using charge e per electron? State why real current is lower.

## Essay prompts

1. Frequency decides per-photon chemistry, intensity decides total power. Explain with ultraviolet versus bright red light, and one safety rule that follows.
2. Classical wave momentum and photon momentum give the same force P/c. Explain why both descriptions are needed, with one phenomenon each handles naturally.
3. "If photons have no mass, a mirror cannot recoil from light." Attack this using E = pc, reflection momentum change, and Compton scattering as evidence.

## Solutions

1. E = 1240/650 = 1.91 eV = 3.06 × 10⁻¹⁹ J. p = h/λ = 6.626 × 10⁻³⁴/6.50 × 10⁻⁷ = 1.02 × 10⁻²⁷ kg·m/s.
2. E = 1240/1000 = 1.24 eV, half the 500 nm value. p = 6.6 × 10⁻²⁸ kg·m/s, also half. Longer wavelength, weaker packet.
3. E_photon = hc/λ = 3.61 × 10⁻¹⁹ J. Rate = 6.0/3.61 × 10⁻¹⁹ = 1.7 × 10¹⁹ per second. Absorption force = P/c = 6.0/3.00 × 10⁸ = 2.0 × 10⁻⁸ N.
4. E = hf = 6.6 × 10⁻²⁶ J = 4.1 × 10⁻⁷ eV. Rate = 100/6.6 × 10⁻²⁶ = 1.5 × 10²⁷ per second. Counting is pointless; fields and power are the right language.
5. E = 1240/0.050 = 24,800 eV = 24.8 keV. p = h/λ = 6.626 × 10⁻³⁴/5.0 × 10⁻¹¹ = 1.33 × 10⁻²³ kg·m/s. E in joules = 24,800 × 1.602 × 10⁻¹⁹ = 3.97 × 10⁻¹⁵ J. Rate at 1.0 mW: 10⁻³/3.97 × 10⁻¹⁵ = 2.5 × 10¹¹ per second.
6. Δλ_max = 2h/(m_e c) = 4.86 pm = 0.00486 nm. Final λ = 0.10486 nm, about 0.105 nm. Fractional change about 4.9 percent. Measurable, and angle-dependent.
7. Forces equal: F = 2P/c = 6.7 × 10⁻⁹ N each. Photon energy at 800 nm is half that at 400 nm, so 800 nm beam has twice the photon rate, each photon half the momentum. Totals match.
8. E_photon = 2.0 eV = 3.20 × 10⁻¹⁹ J. Rate = 200/3.20 × 10⁻¹⁹ = 6.2 × 10²⁰ per second. Current if one electron each: I = rate × e = 6.2 × 10²⁰ × 1.602 × 10⁻¹⁹ = 100 A. Real cells: many photons below bandgap, reflection, recombination, excess energy lost as heat, so current is far lower. Estimate is an upper bound audit.

## Summary

Photons carry E = hf = hc/λ and p = h/λ = E/c, with zero rest mass. Total beam force is still P/c on absorption, 2P/c on reflection, because photon rate times photon momentum equals power over c. Per-photon energy governs chemistry and ionisation; total intensity governs heating and thrust. **What you can now do:** compute photon energy, momentum, and rate, and choose photon versus field bookkeeping correctly. Forward: Topic 6 — momentum flux in static fields too. The Maxwell stress tensor.
