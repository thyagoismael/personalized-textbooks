# Topic 1 — Intrinsic Semiconductors and Charge Carriers

A metal conducts because its conduction band is partly filled: of order 10^{22} electrons per cubic centimetre are already free to move. An insulator does not conduct because its valence band is full, its conduction band empty, and the gap between them too large for thermal energy to bridge. A semiconductor sits between: its gap is small enough that temperature, light, or impurities create a controllable carrier population, yet large enough that the material is not permanently flooded. Almost every electronic device creates, moves, blocks, or counts those carriers.

## Bands, gaps, and the two kinds of carrier

In a crystal, atomic energy levels broaden into bands. The highest band that is filled at zero temperature is the **valence band**; the next band up is the **conduction band**; the forbidden interval between them is the **band gap**, of width E_g. Silicon, the dominant semiconductor, has E_g = 1.12 eV at room temperature. Germanium has 0.66 eV, gallium arsenide (GaAs) 1.42 eV, silicon carbide (SiC, 4H polytype) about 3.26 eV, and gallium nitride (GaN) about 3.4 eV. Gaps above roughly 2 eV define wide-bandgap semiconductors, whose doped devices withstand high voltages and temperatures.

At zero temperature a pure semiconductor is an insulator: the valence band is full, and a full band carries no current, since no empty states exist to accelerate into. As temperature rises, thermal fluctuations promote electrons across the gap. Each promoted electron is mobile, and so is the vacancy it leaves: neighbouring valence electrons hop into it, moving the vacancy the other way. That vacancy, treated as a particle of charge +e with its own effective mass, is a **hole**. Conduction is thus a two-carrier affair: electrons of density n and holes of density p, in carriers per cubic centimetre (cm^{-3}).

Pairs also recombine, releasing the gap energy as heat (silicon) or light (direct-gap materials). In equilibrium generation and recombination balance.

## Intrinsic density and the mass-action law

A semiconductor with no deliberate impurities is **intrinsic**. Every promoted electron creates exactly one hole, so n = p. Their common value is the **intrinsic carrier density** n_i, which for silicon at 300 K is about 1.0 × 10^{10} cm^{-3}. Silicon atoms number about 5.0 × 10^{22} cm^{-3}, so only one atom in 5 × 10^{12} has contributed a carrier. That is why pure silicon conducts poorly, and why impurities at one part per million transform it.

The temperature dependence of n_i is dominated by a Boltzmann factor for crossing half the gap:

$$ n_i = √(N_c N_v) exp(−E_g/(2kT)) $$

Here N_c and N_v are the effective densities of states of the conduction and valence bands (for silicon at 300 K, N_c ≈ 2.8 × 10^{19} cm^{-3} and N_v ≈ 1.0 × 10^{19} cm^{-3}), k is Boltzmann's constant, and T is absolute temperature. At 300 K, kT = 25.85 meV, so E_g/(2kT) ≈ 21.7 for silicon and the exponential is about 4 × 10^{-10}. n_i roughly doubles every 8–10 K near room temperature, explaining much of devices' temperature sensitivity, including leakage growth in hot chips.

More generally, in thermal equilibrium and for non-degenerate material (carrier densities well below N_c and N_v), the product np is fixed at a given temperature, whatever the doping:

$$ n p = n_i^2 $$

This **mass-action law** means raising n by doping lowers p in inverse proportion; given either density, the other follows. The individual densities are set by the position of the Fermi level E_F relative to the band edges:

$$ n = N_c exp(−(E_c − E_F)/kT),   p = N_v exp(−(E_F − E_v)/kT) $$

where E_c and E_v are the conduction- and valence-band edge energies. Moving E_F toward E_c increases n exponentially and decreases p exponentially, keeping the product constant. In intrinsic material E_F lies near mid-gap, slightly displaced by the difference between N_c and N_v.

## Conductivity and mobility

Carriers move under an electric field E with an average drift velocity proportional to the field. The proportionality constant is the **mobility** μ, so v_d = μE for holes and v_d = −μE for electrons (the minus sign because electrons drift against the field direction). Mobility is limited by scattering from phonons, impurities, and defects. In lightly doped silicon at 300 K, μ_n ≈ 1350 and μ_p ≈ 480 cm²/(V·s); electrons are about three times as mobile, one reason n-channel devices dominate high-speed design. Doping lowers mobility through ionized-impurity scattering: μ_n falls to roughly 700 cm²/(V·s) at 10^{17} cm^{-3} and 100 at 10^{19} cm^{-3}.

The electrical conductivity σ combines both carrier types:

$$ σ = e(n μ_n + p μ_p) $$

with e = 1.602 × 10^{-19} C. Resistivity ρ = 1/σ. For intrinsic silicon, σ = (1.602 × 10^{-19})(1.0 × 10^{10})(1350 + 480) ≈ 2.9 × 10^{-6} S/cm, so ρ ≈ 3.4 × 10^{5} Ω·cm. Copper, by contrast, has ρ ≈ 1.7 × 10^{-6} Ω·cm — about eleven orders of magnitude more conductive. Doping silicon to n = 10^{16} cm^{-3} gives σ ≈ e n μ_n ≈ 2 S/cm (using μ_n ≈ 1200 cm²/(V·s) at that doping), a resistivity near 0.5 Ω·cm: still far from a metal, but a million times more conductive than the intrinsic material. Conductivity is thus a design variable spanning many orders of magnitude.

Contrast metals: carrier density fixed, mobility falling with temperature, resistance rising. In an intrinsic semiconductor, density grows exponentially and overwhelms the mobility fall, so resistance drops steeply with temperature — the basis of thermistors, and a thermal-runaway hazard in power devices.

> **Misconception:** Holes are not real, so only electrons matter. A hole is a bookkeeping device, but it is exact bookkeeping: the current carried by a nearly full valence band equals the current of a fictitious positive particle occupying the empty states, with a well-defined effective mass, mobility, and charge +e. Devices such as p-channel transistors and the p-side of every diode work because holes move, diffuse, and recombine as real carriers. A related error is picturing the gap as a region electrons travel through. The gap is a range of forbidden energies, not a place; an electron promoted across it goes from a valence state to a conduction state without occupying any state in between.

## Worked examples

**Example 1 — Intrinsic resistivity and its temperature sensitivity.** Using the numbers above, intrinsic silicon at 300 K has ρ ≈ 3.4 × 10^{5} Ω·cm. A bar of intrinsic silicon 1 cm long with cross-section 0.01 cm² has resistance R = ρL/A = (3.4 × 10^{5})(1)/(0.01) = 3.4 × 10^{7} Ω, or 34 MΩ. If the temperature rises by 30 K, n_i grows by roughly a factor of 2^{3} = 8 (doubling every 10 K), so the resistance falls to roughly 4 MΩ, ignoring the smaller mobility change. A copper bar of the same dimensions would measure about 1.7 × 10^{-4} Ω and its resistance would rise, not fall, with temperature.

**Example 2 — Using mass action.** A silicon sample at 300 K is doped so that n = 10^{16} cm^{-3}. Then p = n_i²/n = (10^{10})²/10^{16} = 10^{4} cm^{-3}. Holes are outnumbered a trillion to one; they are the **minority carriers**, electrons the **majority carriers**. Yet minority carriers often control device behaviour — diode leakage and transistor action both depend on them — precisely because their density is so sensitive to injection and temperature. If the same sample is heated until n_i = 10^{14} cm^{-3}, then p = 10^{28}/10^{16} = 10^{12} cm^{-3}, and the material is on its way to behaving intrinsically despite the doping.

**Example 3 — Drift velocity and transit time.** An electron in lightly doped silicon experiences a field of 100 V/cm. Its drift velocity is v_d = μ_n E = 1350 × 100 = 1.35 × 10^{5} cm/s, about 1.35 km/s — fast on a human scale, slow compared with the thermal velocity of order 10^{7} cm/s, which is random and carries no net current. Crossing a 10 μm device region (10^{-3} cm) takes 10^{-3}/1.35 × 10^{5} ≈ 7.4 ns. At fields above roughly 10^{4} V/cm the drift velocity stops growing linearly and saturates near 10^{7} cm/s, because carriers lose energy to the lattice as fast as the field supplies it. This saturation velocity sets a floor on how fast carriers can cross a device, whatever voltage is applied.

## Exercises

1. Germanium has n_i ≈ 2.4 × 10^{13} cm^{-3} at 300 K, with μ_n ≈ 3900 and μ_p ≈ 1900 cm²/(V·s). Compute its intrinsic conductivity and resistivity, and compare with silicon.
2. A silicon sample has p = 10^{17} cm^{-3} at 300 K. Find n. Which carrier is the minority carrier, and by what ratio?
3. Estimate the factor by which n_i in silicon increases between 300 K and 350 K, using the exponential factor exp(−E_g/(2kT)) with E_g = 1.12 eV and ignoring the weaker temperature dependence of N_c and N_v.
4. A silicon resistor is doped to n = 10^{15} cm^{-3} (μ_n ≈ 1300 cm²/(V·s)). Find its resistivity. What length of material with cross-section 10^{-4} cm² gives 1 kΩ?
5. Holes drift in a field of 500 V/cm in lightly doped silicon. Find their drift velocity and the time to cross 1 mm. Repeat for electrons.
6. Using n = N_c exp(−(E_c − E_F)/kT) with N_c = 2.8 × 10^{19} cm^{-3}, find E_c − E_F at 300 K for n = 10^{16} cm^{-3} and for n = 10^{18} cm^{-3}. Comment on the non-degenerate assumption in the second case.

### Solutions

1. σ = e n_i (μ_n + μ_p) = (1.602 × 10^{-19})(2.4 × 10^{13})(5800) ≈ 2.23 × 10^{-2} S/cm, so ρ ≈ 45 Ω·cm. Germanium is roughly 10^{4} times more conductive than intrinsic silicon, because its smaller gap gives it about 2400 times the carrier density and its mobilities are higher. This is also why germanium devices leak far more and fail at lower temperatures.
2. n = n_i²/p = 10^{20}/10^{17} = 10^{3} cm^{-3}. Electrons are the minority carriers, outnumbered by 10^{14} to one.
3. The ratio is exp[−E_g/(2k) × (1/350 − 1/300)]. E_g/(2k) = 1.12/(2 × 8.617 × 10^{-5}) ≈ 6500 K. The bracket is (1/350 − 1/300) = −4.76 × 10^{-4} K^{-1}, so the exponent is +3.10 and the factor is e^{3.10} ≈ 22. Intrinsic density rises about twentyfold for a 50 K rise, consistent with doubling roughly every 11 K over this range.
4. σ = e n μ_n = (1.602 × 10^{-19})(10^{15})(1300) ≈ 0.208 S/cm, so ρ ≈ 4.8 Ω·cm. For R = ρL/A = 1000 Ω with A = 10^{-4} cm², L = RA/ρ = (1000)(10^{-4})/4.8 ≈ 0.021 cm, about 0.21 mm.
5. Holes: v = μ_p E = 480 × 500 = 2.4 × 10^{5} cm/s; crossing 0.1 cm takes 0.1/2.4 × 10^{5} ≈ 4.2 × 10^{-7} s. Electrons: v = 1350 × 500 = 6.75 × 10^{5} cm/s; time ≈ 1.5 × 10^{-7} s. Both are far below the saturation velocity of 10^{7} cm/s, so the linear mobility model is self-consistent.
6. E_c − E_F = kT ln(N_c/n). For n = 10^{16}: ln(2800) = 7.94, so E_c − E_F = 25.85 meV × 7.94 ≈ 205 meV. For n = 10^{18}: ln(28) = 3.33, so E_c − E_F ≈ 86 meV. The Fermi level is still below the band edge, but only by about 3.3 kT; the Boltzmann approximation behind the formula is becoming marginal, and by n ≈ 10^{19} cm^{-3} Fermi–Dirac statistics must be used (degenerate doping).

## Essay prompts

1. A semiconductor is useful because its carrier density is small, controllable, and exponentially sensitive to temperature, doping, and Fermi-level position. Develop this claim quantitatively, contrasting metals and insulators, and give two device consequences of the exponential sensitivities.
2. Explain why a full band carries no current, how the hole concept follows, and why treating holes as positive particles with their own mobility is not an approximation that loses physics. Where does the hole picture reach its limits?
