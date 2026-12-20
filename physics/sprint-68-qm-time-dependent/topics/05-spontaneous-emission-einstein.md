# Topic 5 — Spontaneous Emission and Einstein's A and B Coefficients

Turn off every lamp in a room containing excited atoms and they still emit. No incoming field stimulates them. This **spontaneous emission** puzzled early quantum theory: if transitions need a perturbation, what perturbs an isolated excited atom in the dark? The answer — the quantized electromagnetic field itself, with its vacuum fluctuations — came with quantum electrodynamics. But Einstein extracted the rate relations in 1917 by thermodynamics alone, before the mechanism was known. His coefficients still organize laser engineering.

## Three processes between two levels

Consider levels 1 (lower) and 2 (upper), separated by hω/(2π), bathed in radiation with spectral energy density u(ω), energy per unit volume per unit angular frequency. Three processes connect the levels. **Absorption**: rate per atom in level 1 is B₁₂ u(ω). **Stimulated emission**: rate per atom in level 2 is B₂₁ u(ω). **Spontaneous emission**: rate per atom in level 2 is A₂₁, independent of the field. The **Einstein A coefficient** A₂₁ is the spontaneous decay rate; its reciprocal is the radiative lifetime. The **Einstein B coefficients** measure coupling to the radiation field.

In thermal equilibrium at temperature T, populations follow Boltzmann statistics, N₂/N₁ = (g₂/g₁) exp(−hω/(2πkT)) with g the level degeneracies, and upward and downward total rates balance:

$$ N₁ B₁₂ u = N₂ (A₂₁ + B₂₁ u) $$

Solving for u and demanding it match Planck's blackbody spectrum at all temperatures forces two relations: g₁B₁₂ = g₂B₂₁, and A₂₁/B₂₁ = (hω³/(2π))/(π²c³) in angular-frequency units. The first says absorption and stimulated emission are mirror processes, as Topic 3 derived. The second ties spontaneous emission to stimulated emission through the density of photon modes: A is B times the vacuum's effective spectral density. Spontaneous emission is, in this precise sense, stimulated emission driven by the vacuum field.

## The ω³ law and why visible lifetimes are nanoseconds

Combining the relations with the dipole matrix element gives the spontaneous rate scaling:

$$ A₂₁ ∝ ω³ |d₂₁|² $$

The ω³ comes from the photon density of states (ω²) times photon energy (ω). Consequences are dramatic. An allowed visible transition, ω near 3×10¹⁵ rad/s with atomic-size dipole, has A near 10⁸ /s: lifetime near 10 ns. The same dipole at microwave frequency, ω near 10¹⁰ rad/s, gives A smaller by (10⁵)³ = 10¹⁵, a lifetime of years. That is why masers needed population inversion to emit at all — spontaneous emission is negligible there — and why microwave clocks use long-lived states. It is also why X-ray transitions decay in femtoseconds.

Forbidden transitions have small d₂₁, sometimes zero in dipole approximation, and decay through weaker magnetic-dipole or quadrupole channels. Their lifetimes stretch to milliseconds, seconds, or longer. The green auroral line of oxygen at 558 nm comes from a metastable state with lifetime near 0.7 s; it glows because the upper atmosphere is too thin for collisions to quench it first. Metastable states are storage: laser media and atomic clocks deliberately park population in them.

## Branching ratios and total lifetime

An upper level usually decays to several lower levels. The total rate is the sum of partial A coefficients, A_total = Σ A₂ⱼ, and the lifetime is 1/A_total. The **branching ratio** for one channel is A₂ⱼ/A_total, the fraction of decays taking that path. Spectroscopy tables list A values line by line precisely so engineers can compute lifetimes and intensities. Non-radiative decay — collisions, phonon emission in solids — adds parallel rates; the observed lifetime reflects the sum, and the **quantum yield**, radiative rate divided by total rate, measures what fraction of excitations produce light. LED efficiency, phosphor brightness, and fluorescence sensing all reduce to managing this ratio.

## Detailed balance as a general tool

Einstein's argument is an instance of **detailed balance**: in equilibrium every process is balanced by its reverse. The same logic relates absorption and emission cross-sections in semiconductors, capture and emission rates at defects in solar cells, and forward and reverse reaction rates in chemistry. Whenever you know one direction's rate and the equilibrium distribution, thermodynamics hands you the reverse. It is one of the highest-leverage reasoning tools in physics, and it costs no microscopic calculation.

> **Misconception:** Spontaneous emission needs no cause and violates energy conservation briefly. No. The atom plus quantized field conserves energy throughout; the vacuum field's fluctuations provide the coupling, and the photon carries away exactly the level spacing (within the linewidth of Topic 7).

## Stimulated versus spontaneous: who wins where

Compare the two downward rates, A₂₁ and B₂₁u(ω). Their ratio is set by the mean photon occupation number of the field modes: stimulated emission dominates when modes hold many photons, spontaneous when they hold far less than one. Sunlight at visible frequencies corresponds to occupation well below one per mode, so spontaneous emission dominates ordinary optics and lamps glow incoherently. Inside a laser cavity, one mode's occupation reaches enormous values, 10¹⁰ photons or more, and stimulated emission into that mode overwhelms spontaneous emission into all modes combined. At microwave frequencies and room temperature, thermal occupation is large (kT far exceeds photon energy), so stimulated processes dominate and spontaneous emission is a negligible correction — one reason radio engineering never needed Einstein's A. The crossover is quantitative, not mysterious: count photons per mode.

This also explains laser noise. Spontaneous emission into the lasing mode is the seed that starts oscillation and the jitter that limits linewidth; the Schawlow–Townes limit ties ultimate laser linewidth to A, cavity loss, and output power. Quiet lasers are high-power, high-Q devices precisely because they dilute the spontaneous contribution.

## Check yourself

Write the three rates and the equilibrium balance. State the two Einstein relations and what each means. Explain the ω³ scaling and one consequence at microwave and one at visible frequencies.

## Worked examples

**Example 1 — Lifetime from A.** A sodium-like transition has A = 6.2×10⁷ /s. Radiative lifetime τ = 1/A ≈ 16 ns. That is the measured excited-state lifetime of sodium's yellow line, matching this estimate.

**Example 2 — Scaling to infrared.** Same dipole, wavelength 10 μm instead of 0.50 μm: ω falls by factor 20, A falls by 20³ = 8000. A lifetime of 10 ns becomes 80 μs. Infrared emitters are intrinsically slower per atom, one reason thermal sources dominate there.

**Example 3 — Branching and yield.** A level decays radiatively at 4.0×10⁷ /s to level a and 1.0×10⁷ /s to level b, plus non-radiative 5.0×10⁷ /s. Total rate 1.0×10⁸ /s, lifetime 10 ns. Branching to a is 0.40 of all decays; quantum yield is 0.50. Half the excitations become heat.

## Calculation exercises

1. A = 2.5×10⁸ /s. Find lifetime and half-life of the excited population.
2. Two transitions share the same dipole; wavelengths 400 nm and 800 nm. Ratio of A coefficients?
3. At T = 300 K, for λ = 589 nm, estimate exp(−hω/(2πkT)) and comment on thermal excitation. (kT ≈ 0.0259 eV; photon 2.11 eV.)
4. g₁ = 1, g₂ = 3. Relate B₁₂ and B₂₁. Which is larger?
5. A level has partial rates 3.0×10⁷, 1.0×10⁷, and non-radiative 1.0×10⁷ /s. Lifetime, branching ratios, quantum yield?
6. A microwave transition at 10 GHz has the same dipole as a visible one at 5.0×10¹⁴ Hz with A = 1.0×10⁸ /s. Estimate its A and lifetime.
7. A phosphor has radiative rate 1.0×10⁶ /s and quantum yield 0.90. Find the non-radiative rate and observed lifetime.
8. Using A/B ∝ ω³, explain why a thermal source at 300 K emits essentially no visible spontaneous light from atoms, yet a flame does.

## Essay prompts

1. Reconstruct Einstein's equilibrium argument in words: what was assumed, what Planck's law forced, and why the result was revolutionary in 1917.
2. The ω³ law across the spectrum: discuss masers, visible lamps, and X-ray sources as three regimes of one formula.
3. Quantum yield as an engineering target: how would you raise it in an LED or phosphor, in rate language?

## Solutions

1. τ = 4.0 ns; half-life 2.8 ns.
2. A ∝ ω³ ∝ 1/λ³, ratio (800/400)³ = 8. The 400 nm line decays 8 times faster.
3. exp(−2.11/0.0259) = exp(−81) ≈ 10⁻³⁵. Thermal excitation at room temperature is nil; lamps need electrical pumping.
4. g₁B₁₂ = g₂B₂₁, so B₁₂ = 3B₂₁. Absorption coefficient per atom is larger because the upper level has more sublevels to land in.
5. Total 5.0×10⁷ /s, τ = 20 ns. Branching 0.60 and 0.20 radiative; yield 0.80.
6. Ratio (10¹⁰/5.0×10¹⁴)³ = 8×10⁻¹⁵. A ≈ 8×10⁻⁷ /s, lifetime near 14 days. Spontaneous microwave emission is negligible.
7. Yield = A/(A + W_nr) = 0.90 gives W_nr ≈ 1.1×10⁵ /s. Observed τ = 1/(1.11×10⁶) ≈ 0.90 μs.
8. At 300 K, kT far below visible photon energy, so upper levels are empty; a flame's higher temperature and chemical excitation populate them, and large A makes emission prompt.

Essay guidance: (1) Balance of three rates plus Boltzmann plus Planck forces B equality and A/B ratio. (2) ω³ makes spontaneous emission negligible at microwaves, dominant in visible, overwhelming in X-rays. (3) Raise radiative rate (cavity, better overlap) or cut non-radiative paths (purity, rigidity, fewer defects).

## Numbers to remember

Sodium yellow line: A near 6×10⁷ /s, lifetime 16 ns. Hydrogen 2p: 1.6 ns. Hydrogen 2s two-photon: about 0.12 s. Auroral oxygen green line: about 0.7 s. Caesium clock transition spontaneous rate: utterly negligible, which is why coherence survives a second of interrogation. The ω³ law connects these: drop frequency by ten, drop A by a thousand at fixed dipole. Keep one anchor per spectral region and scale from it, rather than memorizing tables.

## Summary

Absorption, stimulated emission, and spontaneous emission are linked by Einstein's relations: g₁B₁₂ = g₂B₂₁ and A₂₁ fixed by B₂₁ and the photon mode density. A ∝ ω³|d|² sets lifetimes from years at microwaves to nanoseconds in the visible. Branching ratios and quantum yield follow from competing rates.

**What you can now do:** compute lifetimes, branching, and yields, and scale emission rates across the spectrum. Next, Topic 6 asks which transitions have any dipole strength at all: selection rules.
