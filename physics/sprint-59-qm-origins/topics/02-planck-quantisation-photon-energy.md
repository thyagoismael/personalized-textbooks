# Topic 2 — Planck's Quantisation and the Energy h f

In December 1900 Max Planck presented a formula that fit the black-body spectrum at every wavelength. To derive it, he assumed that the oscillators in the cavity walls exchange energy with radiation only in discrete packets. He considered it, at first, a mathematical device. The packet size turned out to be a law of nature. This topic makes that step quantitative.

## The Planck hypothesis

Planck modelled the cavity walls as oscillators vibrating at frequency f. Classically, an oscillator could have any energy. Planck assumed its energy takes only values

$$ E_n = n h f,   n = 0, 1, 2, 3, ... $$

where h = 6.626 × 10^-34 J s is **Planck's constant**. The smallest nonzero exchange, one **quantum** of energy for frequency f, is

$$ E = h f $$

Unit check: h in joule-seconds times f in cycles per second, 1/s, gives joules. The constant is tiny because everyday energies contain enormous numbers of quanta. A 1 J flash of green light contains about 10^18 quanta. Discreteness is invisible until you work at atomic energies or count individual events.

Frequency and wavelength are linked by c = λ f, with c = 3.00 × 10^8 m/s. So E = h c / λ. The combination h c is worth memorising in convenient units:

$$ h c = 1240 eV nm $$

That is, a photon, Topic 3, of wavelength λ in nanometres has energy 1240/λ electron-volts. Green light, 550 nm: 2.25 eV. Red, 700 nm: 1.77 eV. Violet, 400 nm: 3.10 eV. Ultraviolet, 250 nm: 4.96 eV, enough to damage skin chemistry. X-rays, 0.10 nm: 12,400 eV. One formula spans lamps to radiography. The **electron-volt**, 1 eV = 1.602 × 10^-19 J, is the energy an electron gains crossing 1 volt. Atomic energies are naturally a few eV, which is why the unit dominates this sprint.

## Average energy of a quantised oscillator

Why does quantisation suppress high frequencies? In thermal equilibrium at temperature T, the probability of a state with energy E is proportional to the **Boltzmann factor** exp(−E/(k_B T)), from the statistics sprint. For levels n h f, the probabilities form a geometric series. Summing it gives the average oscillator energy:

$$ <E> = h f / (exp(h f/(k_B T)) − 1) $$

Read the limits, because the limits are the physics. If h f is much smaller than k_B T, expand the exponential: exp(x) ≈ 1 + x for small x. The denominator becomes h f/(k_B T), and <E> ≈ k_B T. Classical equipartition returns. If h f is much larger than k_B T, the exponential is huge and <E> ≈ h f exp(−h f/(k_B T)), far below k_B T. The mode is frozen out. It rarely gathers even one quantum.

Put numbers in. At T = 300 K, k_B T = 0.0259 eV. A mode at f = 1.0 × 10^13 Hz, infrared, has h f = 6.626 × 10^-34 × 1.0 × 10^13 = 6.63 × 10^-21 J = 0.0414 eV. The ratio h f/(k_B T) = 1.60. Then <E> = 0.0414/(exp(1.60) − 1) = 0.0414/3.95 = 0.0105 eV, well under k_B T = 0.0259 eV. A visible mode at 5.5 × 10^14 Hz has h f = 2.27 eV, ratio 88, average energy essentially zero. Room-temperature objects do not glow visibly. Now you can compute why, not just say it.

## Planck's radiation law

Combining the mode count, proportional to f^2, with the average energy above gives **Planck's law** for the spectral energy density in a cavity:

$$ u(f) = (8π h f^3 / c^3) × 1/(exp(h f/(k_B T)) − 1) $$

You are not required to derive the prefactor in this sprint. You are required to read it. At low f it reduces to Rayleigh–Jeans. At high f the exponential kills it. The peak sits where h f is a few times k_B T. Integrating over all f gives σ T^4, and σ itself can be expressed through h, k_B, and c. Wien's constant likewise follows. Two empirical constants became consequences of one new constant. That is what a successful theory looks like: fewer free numbers, more predictions.

Historical honesty matters. Planck quantised the wall oscillators, not necessarily the radiation in flight. He spent years trying to reconcile the idea with classical physics. Einstein, 1905, took the stronger step: light itself consists of quanta. The black-body data alone did not force Einstein's step. The photoelectric effect, Topic 3, pushed much harder. Separating what each experiment proves is a skill this sprint trains deliberately.

## The scale of h

Why is the quantum world not obvious in a workshop? Compare actions, energy times time, with h. A pendulum bob of 1 kg swinging with energy 1 J and period 1 s has action of order 1 J s, about 10^34 times h. Quantisation steps are utterly negligible. An electron in an atom has energy near 10 eV = 1.6 × 10^-18 J and orbital period near 10^-16 s, action near 10^-34 J s, comparable to h. Quantum behaviour appears where actions approach h: atoms, electrons, photons counted one by one. This is a magnitude argument, not mysticism. Marketing that attaches "quantum" to macroscopic consumer products, bracelets, water, healing patches, almost never specifies an action, an energy level, or a measurable prediction. No numbers, no claim.

Thermal energy sets another scale. At 300 K, k_B T = 0.026 eV. Chemical bonds are a few eV. Visible photons are 1.8 to 3.1 eV. So sunlight can drive chemistry, photosynthesis and solar cells included, while room-temperature thermal agitation mostly cannot break bonds directly. At 5800 K, k_B T = 0.50 eV, and the Planck tail supplies many visible photons. Temperature, photon energy, and chemistry fit on one scale. Learn to place any energy on it.

> **Misconception:** "Planck proved light is made of particles in 1900." He did not. He quantised energy exchange by material oscillators and got the spectrum right. Light quanta as particles in flight were Einstein's 1905 hypothesis, initially resisted, confirmed over the following two decades. Crediting each step correctly is not pedantry. It shows how evidence accumulates: spectrum first, then photoelectric thresholds, then Compton scattering, Topic 4.

## Worked examples

**Example 1 — photon energies.** Compute E for λ = 450 nm, 650 nm, and 10 micrometres. Using 1240/λ(nm): 450 nm gives 2.76 eV; 650 nm gives 1.91 eV; 10 micrometres = 10,000 nm gives 0.124 eV. In joules, multiply by 1.602 × 10^-19: 4.42 × 10^-19 J, 3.06 × 10^-19 J, 1.99 × 10^-20 J. Check: shorter wavelength, larger energy, always.

**Example 2 — counting photons.** A 5.0 mW green laser pointer at 532 nm: photon energy 1240/532 = 2.33 eV = 3.73 × 10^-19 J. Photons per second: 0.0050 / 3.73 × 10^-19 = 1.34 × 10^16 per second. Even a weak laser is a flood of quanta. Single-photon experiments need extreme attenuation, which is why quantum optics uses detectors that click, not eyes that see dimness.

**Example 3 — frozen mode.** At what temperature does k_B T equal the energy of a 600 nm photon? E = 1240/600 = 2.07 eV. T = E/k_B. Using k_B = 8.617 × 10^-5 eV/K, T = 2.07 / 8.617 × 10^-5 ≈ 24,000 K. The Sun at 5800 K still emits 600 nm light because the Planck distribution has a tail; equality is not required. The check is the ratio: h f/(k_B T) at 5800 K is 2.07/0.50 = 4.1, suppressed but far from zero, and the mode count is large.

## Calculation exercises

1. Compute E in eV and joules for λ = 380 nm, 550 nm, 850 nm, and 1550 nm, the telecom wavelength.
2. A radio transmitter at 100 MHz emits 10 kW. Find the energy per quantum and quanta per second.
3. At T = 1000 K, compute k_B T in eV and the ratio h f/(k_B T) for λ = 2.9 micrometres.
4. Find the wavelength of a photon with E = 3.40 eV, the band gap energy scale of gallium nitride LEDs. What colour region is it?
5. A 60 W lamp converts 10 percent of input to visible light near 550 nm. Estimate photons emitted per second.
6. Using <E> formula, compute average oscillator energy in eV at T = 300 K for f such that h f = 0.010 eV, and compare with k_B T.
7. Repeat exercise 6 for h f = 0.26 eV, ten times k_B T at 300 K. By what factor is <E> below k_B T?
8. A microwave oven works at 2.45 GHz. Compute h f in eV and compare with k_B T at 300 K. Explain why microwaves heat by classical wave absorption, not single-photon chemistry.

## Essay prompts

1. Planck quantised oscillators; Einstein quantised light itself. State what evidence each step explained and what it left unexplained.
2. "Quantum" appears on consumer products with no numbers attached. Design three quantitative questions, using h, energies, and actions, that any genuine quantum claim should answer.
3. Explain to a farmer why sunlight drives photosynthesis but the warm air at 35 °C does not, using photon energy against k_B T.

## Solutions

1. 380 nm: 3.26 eV, 5.23 × 10^-19 J. 550 nm: 2.25 eV, 3.61 × 10^-19 J. 850 nm: 1.46 eV, 2.34 × 10^-19 J. 1550 nm: 0.80 eV, 1.28 × 10^-19 J.
2. E = h f = 6.626 × 10^-34 × 1.0 × 10^8 = 6.63 × 10^-26 J, about 4.1 × 10^-7 eV. Rate: 10,000 / 6.63 × 10^-26 = 1.5 × 10^29 per second. Radio is classical for all practical purposes.
3. k_B T = 8.617 × 10^-5 × 1000 = 0.0862 eV. Photon at 2.9 micrometres: 1240/2900 = 0.428 eV. Ratio: 0.428/0.0862 ≈ 5.0. This is near the Wien peak, as expected.
4. λ = 1240/3.40 = 365 nm, near ultraviolet. GaN-based devices reach blue and ultraviolet by alloying; the number is the right scale.
5. Visible power 6.0 W. Photon energy at 550 nm: 3.61 × 10^-19 J. Rate: 6.0 / 3.61 × 10^-19 ≈ 1.7 × 10^19 per second.
6. x = 0.010/0.0259 = 0.386. <E> = 0.010/(exp(0.386) − 1) = 0.010/0.471 = 0.0212 eV, close to k_B T = 0.0259 eV. Near-classical regime.
7. x = 10. <E> = 0.26/(exp(10) − 1) ≈ 0.26/22,025 ≈ 1.18 × 10^-5 eV. Factor below k_B T: 0.0259 / 1.18 × 10^-5 ≈ 2200. Frozen out.
8. E = 6.626 × 10^-34 × 2.45 × 10^9 = 1.62 × 10^-24 J = 1.0 × 10^-5 eV, about 2600 times smaller than k_B T. Individual quanta cannot break bonds; the field drives molecular rotation collectively, a classical absorption process.

## Summary

Planck assumed oscillator energies are multiples of h f. The average energy h f/(exp(h f/(k_B T)) − 1) returns k_B T when h f is small and freezes out when h f is large. Planck's law then fits the whole spectrum, and σ and Wien's constant follow from h, k_B, c. Photon energy E = h f = 1240/λ(nm) eV is the working formula. Quantum effects matter when actions approach h or energies approach single quanta.

**What you can now do:** convert wavelength, frequency, and energy fluently; judge classical against quantum regimes by h f/(k_B T); and state exactly what Planck did and did not claim.

Forward link: Topic 3 tests Einstein's stronger claim, that light itself arrives in quanta, against the photoelectric effect.
