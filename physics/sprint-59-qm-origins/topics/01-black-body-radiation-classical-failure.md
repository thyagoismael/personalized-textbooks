# Topic 1 — Black-Body Radiation and the Classical Failure

A blacksmith in equatorial heats steel in a forge. At first the metal only feels hot. Then it glows dull red, then orange, then near white. The colour depends mainly on temperature, not on whether the piece is steel, ceramic, or charcoal. That simple fact broke classical physics. Explaining the spectrum of hot objects required a new constant of nature and, eventually, quantum mechanics.

## What a black body is

A **black body** is an ideal object that absorbs all radiation falling on it at every wavelength and, when hot, emits radiation with a spectrum that depends only on its temperature. No real material is perfect. A small hole in a hollow cavity is an excellent approximation: radiation entering the hole bounces many times inside and almost never escapes, so the hole absorbs almost everything. Radiation leaving the hole samples the equilibrium radiation inside the cavity. That is why laboratory black bodies are often heated cavities with a small aperture, not black paint.

**Thermal radiation** is electromagnetic radiation emitted because matter has a temperature above absolute zero. Its **spectrum** is the distribution of emitted power over wavelength or frequency. The **spectral radiance** or spectral exitance tells how much power is emitted per unit area in a small wavelength interval. You do not need the full radiometry vocabulary here. You need three questions: how much total power, where the peak lies, and what shape the curve has.

At room temperature, about 300 K, the peak is in the infrared near 10 micrometres. Your body emits infrared, which thermal cameras detect. It does not glow visibly because almost none of the spectrum reaches visible wavelengths. At 1000 K the peak is still infrared, near 2.9 micrometres, but the short-wavelength tail enters the red, so the object glows dull red. At 5800 K, roughly the Sun's surface temperature, the peak is near 500 nm, in visible light.

## Two empirical laws that work

The **Stefan–Boltzmann law** gives total emitted power per unit area from an ideal black body:

$$ P/A = σ T^4 $$

Here σ = 5.67 × 10^-8 W m^-2 K^-4 is the **Stefan–Boltzmann constant**, T is absolute temperature in kelvin, and P/A has units of watts per square metre. Unit check: σ carries W m^-2 K^-4, multiplied by K^4, leaving W/m^2. The fourth power is brutal. Doubling temperature multiplies emitted power by 16. A surface at 600 K emits 16 times as much per area as one at 300 K, other things equal.

Real surfaces emit less. Their **emissivity** ε is the ratio of their emission to that of a black body at the same temperature, between 0 and 1. Then P/A = ε σ T^4. Polished metal may have ε near 0.05 in the infrared. Skin, wood, and most painted surfaces have ε near 0.9 or higher in thermal infrared, even if they look white in visible light. Visible colour is a poor guide to infrared emissivity. That distinction matters for roof coatings, radiators, and thermal cameras.

**Wien's displacement law** gives the wavelength of maximum emission:

$$ λ_max T = 2.898 × 10^-3 m K $$

For T = 5800 K, λ_max = 2.898 × 10^-3 / 5800 = 5.00 × 10^-7 m = 500 nm. For your skin at 310 K, λ_max = 9.35 × 10^-6 m = 9.35 micrometres. Unit check: m K divided by K gives m. Limiting check: hotter means shorter peak wavelength, matching forge colours from red to white. Note that the peak depends on whether the spectrum is plotted per unit wavelength or per unit frequency; the two peaks are not exact reciprocals. That is a property of distributions, not an error. In this sprint, λ_max always means the per-unit-wavelength peak.

These two laws were empirical summaries. They described measurements. They did not explain why the spectrum has its shape. Classical theory tried to explain it and failed in a specific, informative way.

## The classical prediction

Classical physics treated cavity radiation as standing electromagnetic waves. Counting the modes, the possible standing-wave patterns, in a cavity gives more modes at higher frequency: the number per frequency interval grows as f^2. Classical statistical mechanics then assigned each mode an average energy k_B T, where k_B = 1.381 × 10^-23 J/K is the **Boltzmann constant**. This is the **equipartition** idea: in thermal equilibrium, each quadratic energy term gets about (1/2) k_B T, and a wave mode has two such terms.

Multiplying modes by energy per mode gives the **Rayleigh–Jeans law**: spectral energy density proportional to f^2 k_B T. At low frequencies it matches experiment well. At high frequencies it predicts ever-increasing emission without limit. Integrated over all frequencies, total power becomes infinite. This absurd result was later called the **ultraviolet catastrophe**. Real hot objects do not emit infinite ultraviolet power. Their spectra rise, peak, and fall.

Do not picture physicists in 1900 panicking daily over infinity. The name came later, and the problem was one of several tensions. But the mathematics was clear: equipartition plus classical waves cannot describe the measured spectrum at short wavelengths. Something in the assumptions is wrong. Either high-frequency modes are not excited as classical theory says, or energy exchange is not continuous, or both.

A magnitude check shows why the failure hides at everyday scales. At T = 300 K, k_B T = 4.14 × 10^-21 J. Visible light at 550 nm will turn out to carry quanta of about 3.6 × 10^-19 J, roughly 87 times k_B T. Thermal energy at room temperature rarely supplies that much to one mode. Classical theory ignored that cost. It assumed energy could be divided arbitrarily finely, so high-frequency modes always received their k_B T share.

## Why the spectrum falls at short wavelength

The measured fall at short wavelength means high-frequency modes carry much less than k_B T on average. The suppression becomes severe when some characteristic energy exceeds k_B T. Planck's proposal, Topic 2, identifies that energy as h f, where h is a new constant. When h f is much larger than k_B T, the mode is rarely excited. When h f is much smaller than k_B T, classical behaviour returns. This single comparison, h f against k_B T, organises the whole sprint: black bodies, photoelectric thresholds, atomic lines, and why quantum effects are invisible in a thrown stone.

Keep demonstrated results separate from stories. Demonstrated: spectra peak and fall; total power follows T^4 closely for good black bodies; peak wavelength follows Wien's law; Rayleigh–Jeans works at long wavelength and fails at short. Hypothesis in 1900: energy exchange occurs in discrete amounts. That hypothesis had to earn its keep by predicting the full curve with one constant. It did.

> **Misconception:** "A black body is black, so it cannot glow." Wrong. Black means it absorbs all incident radiation. A hot black body emits strongly. The Sun's surface is close to a black body at 5800 K and is the brightest object in your sky. Absorption and emission are linked: a good absorber at a wavelength is a good emitter at that wavelength at the same temperature. That is why a cavity hole, perfectly absorbing, is also the standard emitter.

## Engineering consequences already visible

A roof near the equator at 330 K under sun emits ε σ T^4. With ε = 0.90, that is 0.90 × 5.67 × 10^-8 × 330^4. Now 330^4 = 1.186 × 10^10, so emission is about 605 W/m^2 in infrared. It also absorbs solar radiation, roughly 1000 W/m^2 at midday on a horizontal surface in clear conditions, times its solar absorptivity. Equilibrium temperature is set by balancing absorbed sunlight, emitted infrared, convection, and conduction. A white roof reflects much sunlight while still emitting infrared well, because solar and thermal spectra peak at very different wavelengths. Spectral selectivity is real engineering, not marketing, provided the claimed absorptivity and emissivity are measured in the right bands.

Thermal cameras do not measure temperature directly. They measure infrared radiance and infer temperature assuming an emissivity. Point one at polished aluminium and it may report the reflected room, not the metal. The physics of this topic is the difference between a useful measurement and a confident wrong number.

## Worked examples

**Example 1 — forge power.** A cavity aperture of area 2.0 cm^2 = 2.0 × 10^-4 m^2 is at 1500 K. Power emitted: P = σ T^4 A = 5.67 × 10^-8 × (1500)^4 × 2.0 × 10^-4. Now 1500^4 = 5.06 × 10^12, so σ T^4 = 2.87 × 10^5 W/m^2. Multiply by area: P ≈ 57 W. Check: a small hole radiating like a bright lamp is plausible at forge temperature. Peak wavelength: 2.898 × 10^-3 / 1500 = 1.93 micrometres, infrared, with a visible orange tail.

**Example 2 — human emission.** Skin area about 1.8 m^2, ε = 0.98, T = 310 K. P = 0.98 × 5.67 × 10^-8 × 310^4 × 1.8. Since 310^4 = 9.24 × 10^9, σ T^4 = 524 W/m^2. So P ≈ 925 W emitted. That sounds huge because the room radiates back. Net loss to walls at 300 K uses the difference: σ(310^4 − 300^4) = 5.67 × 10^-8 × (9.24 − 8.10) × 10^9 ≈ 65 W/m^2, times area and ε gives about 114 W. That matches resting metabolic heat near 100 W. Gross emission misleads; net exchange matters.

**Example 3 — temperature from peak.** A star's spectrum peaks at 400 nm. T = 2.898 × 10^-3 / 4.00 × 10^-7 = 7245 K. Check direction: peak shorter than the Sun's 500 nm, so hotter than 5800 K. Correct. Surface power per area relative to the Sun: (7245/5800)^4 ≈ 2.44 times.

## Calculation exercises

1. Find λ_max for T = 300 K, 1000 K, and 3000 K. State the spectral region of each.
2. A black surface at 400 K: compute P/A. Repeat at 800 K and give the ratio.
3. A painted plate, ε = 0.85, area 0.50 m^2, T = 350 K. Find emitted power.
4. The cosmic microwave background peaks near 1.06 mm. Estimate its temperature from Wien's law.
5. A furnace wall at 1200 K has ε = 0.80. Compare its emitted power per area with a black body at 600 K.
6. Skin at 305 K faces walls at 295 K, ε = 0.98, area 1.7 m^2. Find net radiative loss.
7. A star peaks at 290 nm. Find its temperature and P/A relative to a 5800 K star.
8. At T = 300 K compute k_B T in joules and in electron-volts, using 1 eV = 1.602 × 10^-19 J.

## Essay prompts

1. Explain why a cavity hole is a better black body than black paint, and why the same hole is a standard light source when heated.
2. The Rayleigh–Jeans law works at long wavelengths and fails at short. What does that pattern tell you about which classical assumption breaks, and where?
3. A vendor claims a roof coating "reflects heat" without specifying wavelength bands. Use solar and thermal peak wavelengths to write the questions that expose whether the claim means anything.

## Solutions

1. 300 K: 9.66 micrometres, thermal infrared. 1000 K: 2.90 micrometres, infrared. 3000 K: 966 nm, near infrared, with strong visible tail.
2. At 400 K: 5.67 × 10^-8 × 2.56 × 10^10 = 1450 W/m^2. At 800 K, 16 times more: 23,200 W/m^2. Ratio 16, as T^4 requires.
3. P = 0.85 × 5.67 × 10^-8 × 350^4 × 0.50. 350^4 = 1.50 × 10^10, σ T^4 = 851 W/m^2, so P ≈ 362 W.
4. T = 2.898 × 10^-3 / 1.06 × 10^-3 ≈ 2.73 K. This is the measured background temperature, a demonstrated result, not a fit trick.
5. Furnace: 0.80 × 5.67 × 10^-8 × 1200^4 = 0.80 × 1.18 × 10^5 ≈ 9.4 × 10^4 W/m^2. Black body at 600 K: 5.67 × 10^-8 × 1.296 × 10^11 = 7350 W/m^2. Ratio about 12.8.
6. Net per area: 0.98 × 5.67 × 10^-8 × (305^4 − 295^4). 305^4 = 8.65 × 10^9, 295^4 = 7.57 × 10^9, difference 1.08 × 10^9. Product: about 60 W/m^2. Times 1.7 m^2: about 102 W.
7. T = 2.898 × 10^-3 / 2.90 × 10^-7 ≈ 9990 K, about 10,000 K. Ratio (10000/5800)^4 ≈ 8.8.
8. k_B T = 1.381 × 10^-23 × 300 = 4.14 × 10^-21 J. In eV: 4.14 × 10^-21 / 1.602 × 10^-19 = 0.0259 eV. Remember 0.026 eV at room temperature; it returns constantly.

## Summary

A black body absorbs all incident radiation and emits a temperature-only spectrum. Total power follows σ T^4, peak wavelength follows Wien's law, and real surfaces scale by emissivity. Classical equipartition predicts the Rayleigh–Jeans spectrum, correct at long wavelength, catastrophically wrong at short. The measured fall at high frequency means those modes are not receiving k_B T. The comparison that fixes it is h f against k_B T.

**What you can now do:** compute black-body power, peak wavelength, net radiative exchange, and explain precisely where and why the classical spectrum fails.

Forward link: Topic 2 introduces Planck's quantised energy exchange, derives the suppression factor, and puts numbers on h and photon energy.
