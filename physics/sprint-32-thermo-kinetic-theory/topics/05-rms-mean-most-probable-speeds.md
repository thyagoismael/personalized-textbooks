# 5. RMS, Mean, and Most Probable Speeds

A rifle bullet leaves the muzzle near 800 m/s. The nitrogen molecules in the air it passes through move, on average, near 476 m/s, in random directions, changing direction billions of times per second. Sound travels through that air at only 343 m/s, slower than the molecules carrying it. These comparisons fix the scale of molecular motion: fast, but not absurd; comparable to machines we build. This topic computes the three characteristic speeds precisely, tabulates them for common gases, and shows which speed answers which question. Using the wrong average is a standard way to get a wrong answer with correct arithmetic.

## Three speeds, three questions

From the Maxwell–Boltzmann distribution of Topic 4, three summaries are standard.

The **most probable speed** v_p is where f(v) peaks: the speed a molecule is most likely to be near.

$$v_p = \sqrt{2 k_B T/m} = \sqrt{2 R T/M}$$

The **mean speed** ⟨v⟩ is the arithmetic average of speed, the first moment of f(v):

$$\langle v \rangle = \sqrt{8 k_B T/(\pi m)} = \sqrt{8 R T/(\pi M)}$$

The **root-mean-square speed** v_rms is √⟨v²⟩, tied to mean kinetic energy (1/2) m v_rms² = (3/2) k_B T:

$$v_{rms} = \sqrt{3 k_B T/m} = \sqrt{3 R T/M}$$

Here m is molecular mass, M molar mass in kg/mol. Ratios: v_p : ⟨v⟩ : v_rms = √2 : √(8/π) : √3 ≈ 1.414 : 1.596 : 1.732, or normalised to v_p, 1 : 1.128 : 1.225. All scale as √(T/M). Double T, speeds multiply by 1.414. Quadruple M at fixed T, speeds halve.

Which one when? Pressure and kinetic energy: v_rms, because both involve v². Collision rates, flux to walls, effusion, mean free path timing: ⟨v⟩, because they count how fast molecules arrive, linear in v. Peak of a measured distribution, for example in a molecular beam experiment: v_p. Sound speed is none of them exactly: c = √(γ R T/M) with γ = C_p/C_V, about 1.4 for air, giving c = √(1.4 × 8.314 × 300/0.029) ≈ 347 m/s at 300 K, below ⟨v⟩ ≈ 468 m/s. Sound is a coordinated drift superimposed on random motion; it cannot outrun the carriers by much, and the factor √(γ/3) relative to v_rms makes that precise.

## Table at 300 K

Constants stated: R = 8.314 J/(mol·K), T = 300 K, so R T = 2494 J/mol and 3 R T = 7483 J/mol.

| Gas | M (g/mol) | v_p (m/s) | ⟨v⟩ (m/s) | v_rms (m/s) |
|---|---|---|---|---|
| H₂ | 2 | 1579 | 1782 | 1934 |
| He | 4 | 1117 | 1260 | 1368 |
| N₂ | 28 | 422 | 476 | 517 |
| O₂ | 32 | 395 | 446 | 484 |
| Air (mean) | 29 | 415 | 468 | 508 |
| CO₂ | 44 | 337 | 380 | 412 |

Check one entry by hand: oxygen, v_rms = √(7483/0.032) = √233,800 ≈ 484 m/s. Hydrogen is four times faster than oxygen, √(32/2) = 4, exactly the mass-ratio rule. Carbon dioxide, the heavy molecule in fizzy drinks and exhaust, is slowest in the table, yet still above the speed of sound in air. There are no slow molecules at room temperature; there are only less fast ones.

Temperature scaling, nitrogen: v_rms at 273 K ≈ 493 m/s, at 300 K 517 m/s, at 600 K 731 m/s, at 1000 K 944 m/s. To double molecular speeds you must quadruple absolute temperature, from 300 K to 1200 K. Intuition trained on Celsius misleads here, as everywhere in gas physics.

## Effusion and Graham's law

Drill a tiny hole in a container, smaller than the mean free path (Topic 6), and molecules escape one by one without colliding in the hole. This is **effusion**. The escape rate is proportional to molecular flux, (1/4)(N/V)⟨v⟩, hence to ⟨v⟩ and so to 1/√M at fixed T. **Graham's law**: effusion rates of two gases at same T and p are in ratio √(M₂/M₁). Hydrogen effuses 4 times faster than oxygen. A helium balloon deflates through rubber pores faster than an air balloon inflates inward, net loss, because helium's ⟨v⟩ is about 2.7 times air's. Uranium enrichment by gaseous diffusion exploits a tiny version: UF₆ with U-235 against U-238 gives mass ratio √(352/349) ≈ 1.0043, a 0.43% rate difference per stage, hence thousands of stages in cascade. Small physics, industrial scale, enormous plants: a lesson in what exponentials and repetition do to small ratios.

Worked check: a container of hydrogen at 300 K leaks through a pinhole; an identical container of oxygen at same p and T leaks through an identical hole. Ratio of molecules lost per second: ⟨v⟩_H2/⟨v⟩_O2 = 1782/446 ≈ 4.0. Mass lost per second ratio: each H₂ molecule carries 1/16 the mass, so mass ratio is 4/16 = 0.25. Number and mass tell opposite stories; state which you mean.

Worked check, molecular beam: an oven at 1000 K emits silver atoms, M = 108 g/mol. v_p = √(2 × 8.314 × 1000/0.108) ≈ 392 m/s. Stern's 1920 rotating-drum experiment measured such speeds directly and confirmed Maxwell's distribution, turning kinetic theory from inference into observation. Modern time-of-flight mass spectrometry is the same idea with electronics.

> **Misconception:** "Mean speed and rms speed are basically the same; use whichever." They differ by about 8.5%, v_rms/⟨v⟩ = √(3π/8) ≈ 1.085, and they answer different questions. Worse is using ⟨v⟩² in place of ⟨v²⟩ for energy: that underestimates mean kinetic energy by factor ⟨v⟩²/⟨v²⟩ = 8/(3π) ≈ 0.849, a 15% error. Averages do not commute with squaring. ⟨v²⟩ is not ⟨v⟩², here or anywhere.

## Speeds in other regimes

Cold: at 3 K, near the cosmic microwave background temperature, nitrogen v_rms would be 517 × √(3/300) ≈ 52 m/s, but nitrogen is solid long before; hydrogen at 20 K, liquid-hydrogen temperature, has v_rms ≈ 1934 × √(20/300) ≈ 500 m/s even as it condenses. Hot: in the Sun's core, T ≈ 1.5×10⁷ K, protons have v_rms = √(3 R T/M) with M = 1 g/mol: √(3 × 8.314 × 1.5×10⁷/0.001) ≈ 6.1×10⁵ m/s, about 0.2% of light speed, still non-relativistic, which is why classical kinetic theory works inside stars until degeneracy or relativity takes over in white dwarfs and neutron stars.

Units check: R T/M is (J/mol)/(kg/mol) = J/kg = m²/s². Square root: m/s. Correct. The recurring error is M in g/mol without converting to kg/mol, inflating speeds by √1000 ≈ 31.6. If your nitrogen speed comes out near 16,000 m/s, you have made exactly that error. Sanity range for room-temperature gases: hundreds to a couple of thousand metres per second.

## Exercises

Constants: R = 8.314 J/(mol·K). Use kg/mol for M.

1. Compute v_p, ⟨v⟩, v_rms for argon (M = 40 g/mol) at 300 K.
2. At what temperature does nitrogen's v_rms reach 1000 m/s? (v_rms = 517 m/s at 300 K.)
3. Compare effusion rates, molecules per second, for helium and nitrogen at same p and T. Then compare mass loss rates.
4. Sound speed in helium at 300 K: c = √(γ R T/M), γ = 1.67 for monatomic gas, M = 4 g/mol. Compute c and compare with helium ⟨v⟩ = 1260 m/s. Why do voices sound high-pitched in helium?
5. A student computes v_rms for O₂ at 300 K as √(3 × 8.314 × 300/32) ≈ 15 m/s. Diagnose the error and give the correct value.
6. Show ⟨v⟩²/⟨v²⟩ = 8/(3π) from the formulas, and state the percentage error in kinetic energy if ⟨v⟩ is squared instead of using ⟨v²⟩.
7. Xenon (M = 131 g/mol) is used as ion-thruster propellant partly because it is heavy and easy to ionise. Find its v_rms at 300 K and compare with argon. Why might heavy, slow atoms be desirable in a thruster tank but the exhaust still needs to be fast?
8. Estimate v_rms of water vapour molecules (M = 18 g/mol) at 373 K, and of the same molecules in ice at 273 K if they were free gas. What actually differs in ice?

## Solutions

1. v_rms = √(3 × 8.314 × 300/0.040) = √187,100 ≈ 433 m/s. v_p = 433/1.225 ≈ 353 m/s. ⟨v⟩ = 1.128 × 353 ≈ 398 m/s.
2. T scales as v²: T = 300 × (1000/517)² ≈ 300 × 3.74 ≈ 1120 K.
3. Rate ratio = √(M_N2/M_He) = √(28/4) = √7 ≈ 2.65. Helium loses molecules 2.65 times faster. Mass per molecule ratio 4/28, so mass loss ratio = 2.65 × 4/28 ≈ 0.38: nitrogen loses mass faster despite losing fewer molecules.
4. c = √(1.67 × 8.314 × 300/0.004) = √(1.041×10⁶) ≈ 1020 m/s, about 3 times sound in air, below ⟨v⟩ = 1260 m/s as expected. Vocal tract resonances scale with c, shifting formants up; fundamental frequency from vocal cords changes little, hence the cartoon voice.
5. M was left in g/mol. Correct M = 0.032 kg/mol: v_rms = √(7483/0.032) ≈ 484 m/s. The student's value is low by √1000 ≈ 31.6, and 15 m/s should have failed the sanity range on sight.
6. ⟨v⟩² = 8 R T/(π M); ⟨v²⟩ = 3 R T/M; ratio = 8/(3π) ≈ 0.849. Squaring mean speed underestimates mean KE by about 15%.
7. v_rms = √(7483/0.131) ≈ 239 m/s, against argon 433 m/s. Heavy atoms store more momentum per ion and are easier to keep dense in the tank; thrust needs exhaust velocity, supplied by electrostatic acceleration to tens of km/s, not by thermal speed. Thermal motion in the tank is almost irrelevant to final exhaust speed.
8. At 373 K: v_rms = √(3 × 8.314 × 373/0.018) ≈ 719 m/s. At 273 K as free gas: ≈ 615 m/s. In ice molecules are locked in a lattice, vibrating about fixed sites, not translating freely; temperature still measures mean kinetic energy, now vibrational, and the gas formulas for pressure and effusion do not apply.

## Essay prompts

1. Explain to a shopkeeper why a helium balloon shrinks overnight while an air balloon does not, and why hydrogen leaks are hard to contain. Use molecular speeds, not just "small atoms".
2. Which characteristic speed would you use for: pressure on a wall, leak rate through a pinhole, peak in a beam experiment, energy stored in the gas? Justify each choice from the underlying average.
3. Sound speed is less than mean molecular speed. Explain why, physically, and what would happen to sound propagation if molecules moved much slower at the same density.

## Summary

v_p = √(2 R T/M), ⟨v⟩ = √(8 R T/(π M)), v_rms = √(3 R T/M), ratios 1 : 1.128 : 1.225, all scaling as √(T/M). At 300 K: H₂ v_rms ≈ 1934 m/s, N₂ 517, O₂ 484, CO₂ 412 m/s. Use v_rms for energy and pressure, ⟨v⟩ for flux and effusion (Graham's law, rate ∝ 1/√M), v_p for distribution peaks. Watch units: M in kg/mol.

What you can now do: compute all three speeds for any gas and temperature, choose the right average for a given process, and apply Graham's law to effusion and leaks.

Forward link: Topic 6 asks how far these fast molecules actually get between collisions: the mean free path (thermo-kinetic-theory).
