# Topic 6 — Metals, Insulators, and Semiconductors

Why is copper a conductor, diamond an insulator, and silicon in between, tunable over ten orders of magnitude? Band theory answers with one idea: **filling**. Each band holds two electrons per unit cell. If the electron count per cell leaves a band partially filled, the solid is a metal. If bands are exactly filled and separated from empty bands by a large gap, it is an insulator. If the gap is small enough that temperature, light, or doping can promote carriers across it, it is a semiconductor. This classification, trivial to state, organises most of materials science.

## The filling rule

Count valence electrons per primitive cell. Each band accommodates exactly two electrons per cell (N k points, two spins). Therefore:

- An **odd** number of electrons per primitive cell guarantees a partially filled band, hence a metal, within band theory. Sodium (one valence electron per atom, one atom per primitive cell of its body-centred cubic lattice) is the textbook case.
- An **even** number permits filled bands. If the filled bands are separated from empty bands by a gap everywhere, the solid is an insulator or semiconductor. If bands overlap in energy, electrons spill across and the solid is a metal despite the even count. Magnesium and calcium, with two valence electrons per atom, are metals because of band overlap.

The physics behind the rule is the Pauli principle plus the Fermi surface restriction. In a partially filled band, empty states lie infinitesimally above occupied ones; an electric field shifts the distribution in k-space and produces a current. In a filled band, every state is occupied: for every electron with velocity **v**(**k**) there is one with −**v**(−**k**), the total current is zero, and a field cannot change the occupation pattern because there is nowhere for electrons to go. A filled band is electrically inert, however many electrons it contains. This is why the enormous number of core electrons in any solid contributes nothing to conduction.

Two exceptions bound the picture. **Mott insulators** have odd counts per cell but are insulating because electron repulsion localises electrons; many transition-metal oxides behave this way. **Anderson localisation** makes disordered systems insulating even with states at E_F, because wavefunctions localise. The filling rule remains the correct first classification for most materials.

## Insulators and the size of the gap

In an insulator the valence band is full, the conduction band empty, and the **band gap** E_g between them is large compared with k_BT. Diamond has E_g ≈ 5.47 eV, corresponding to an absorption edge at wavelength 1240/5.47 ≈ 227 nm, in the ultraviolet, which is why pure diamond is transparent. Common ionic crystals have gaps of 5–10 eV. Thermal promotion across such gaps is suppressed by exp(−E_g/2k_BT): for E_g = 5.47 eV at 300 K the factor is about 10⁻⁴⁶. For practical purposes there are no free carriers, and the material conducts only by breakdown at enormous fields or by ionic motion at high temperature.

The gap sets optical behaviour: photons below E_g cannot promote electrons across it, so the material is transparent apart from infrared vibrational absorption; photons above E_g are absorbed strongly. The absorption edge measures E_g optically, and a material absorbing blue and green but transmitting red has a gap near 2 eV.

## Semiconductors: small gaps, controllable carriers

Semiconductors have gaps of order 0.1–3 eV: germanium 0.66 eV, silicon 1.12 eV, gallium arsenide 1.42 eV, gallium nitride about 3.4 eV. At T = 0 a pure semiconductor is an insulator. At finite temperature, thermal excitation promotes some electrons to the conduction band, leaving holes in the valence band. The **intrinsic carrier density** is

$$ n_i = √(N_c N_v) exp(−E_g/2k_B T) $$

where N_c and N_v are effective densities of states of the conduction and valence bands, of order 10¹⁹ cm⁻³ at 300 K. For silicon, N_c ≈ 2.8 × 10¹⁹ cm⁻³ and N_v ≈ 1.0 × 10¹⁹ cm⁻³ give n_i of order 10¹⁰ cm⁻³ at 300 K — ten orders of magnitude below a metal's carrier density, and extremely temperature-sensitive: n_i roughly doubles every 8–10 K near room temperature in silicon. The intrinsic conductivity, with electron and hole mobilities around 0.135 and 0.048 m²/V·s, is only about 3 × 10⁻⁴ S/m. Pure silicon is a poor conductor; its usefulness comes from doping.

**Doping** adds impurity atoms that donate electrons (donors, such as phosphorus in silicon) or accept them (acceptors, such as boron). A donor introduces a level just below the conduction band edge, bound by only about 45 meV in silicon — comparable to k_BT at room temperature — so donors are essentially fully ionised and each contributes one conduction electron. Doping at 10¹⁶ cm⁻³ (one impurity per roughly five million silicon atoms) raises the electron density a millionfold over intrinsic and gives conductivity of order 200 S/m. The chemical potential moves toward the conduction band for n-type material, toward the valence band for p-type. Because carrier density can be set over many orders of magnitude by parts-per-million impurity control, semiconductors are the materials of electronics: the filling is engineered, not given.

Donor binding is hydrogenic: with dielectric constant ε_r ≈ 11.7 and m* ≈ 0.26m in silicon, E_bind ≈ 13.6 eV × (m*/m)/ε_r² ≈ 26 meV, the right order versus the measured 45 meV, and the orbit radius a* ≈ 0.053 nm × ε_r/(m*/m) ≈ 2.4 nm spans many lattice spacings, which is why the continuum estimate works.

## Direct and indirect gaps

The valence band maximum and conduction band minimum may sit at the same k point (**direct gap**, as in GaAs) or at different k points (**indirect gap**, as in silicon and germanium). Optical transitions conserve crystal momentum almost exactly, because a photon carries negligible momentum on the scale of the Brillouin zone. Direct-gap materials therefore absorb and emit light strongly at the gap energy: GaAs is used for lasers and light-emitting diodes. Indirect-gap materials absorb weakly near the edge, needing a phonon to supply the momentum change, and emit very poorly: silicon is a dreadful light emitter but, by the same token, absorbs over a thick layer and makes an excellent solar cell material. The distinction is a pure band-structure fact with enormous technological consequences.

## Temperature dependence as a diagnostic

Resistivity versus temperature distinguishes the classes. In a metal, density is fixed and ρ rises with T from phonon scattering. In an intrinsic semiconductor ρ falls steeply as carriers are thermally generated. In a doped semiconductor ρ falls during donor ionisation, flattens in exhaustion, then falls again when intrinsic carriers dominate. A plot of ln ρ against 1/T gives activation energies: slope E_g/2k_B in the intrinsic range.

> **Misconception:** Semiconductors conduct because electrons are loosely bound. The distinction is filling and gap size relative to k_BT and doping scales: silicon (1.12 eV) versus diamond (5.47 eV), with similar covalent bonding. Even electron count also does not guarantee an insulator; band overlap makes magnesium and calcium metals.

## Worked examples

**Example 1 — Intrinsic density of germanium.** Germanium has E_g = 0.66 eV. Taking √(N_cN_v) ≈ 10¹⁹ cm⁻³ as an order of magnitude, n_i ≈ 10¹⁹ × exp(−0.66/(2 × 0.0259)) = 10¹⁹ × exp(−12.7) ≈ 10¹⁹ × 3.0 × 10⁻⁶ ≈ 3 × 10¹³ cm⁻³. The measured value is about 2.4 × 10¹³ cm⁻³. Germanium's smaller gap gives it roughly a thousand times silicon's intrinsic density, which is why early germanium devices leaked badly when warm.

**Example 2 — Doped silicon conductivity.** Silicon doped n-type to n = 10¹⁶ cm⁻³ = 10²² m⁻³ with electron mobility μ = 0.12 m²/V·s has σ = neμ = 10²² × 1.602 × 10⁻¹⁹ × 0.12 ≈ 192 S/m, a resistivity of about 5.2 × 10⁻³ Ω·m, or 0.52 Ω·cm. This is roughly a million times the intrinsic conductivity, achieved with an impurity fraction of about 2 × 10⁻⁷.

**Example 3 — Absorption edge wavelengths.** Using λ(nm) ≈ 1240/E_g(eV): silicon 1.12 eV → 1,107 nm (near infrared, hence silicon is opaque to visible light but transparent beyond about 1.1 μm); GaAs 1.42 eV → 873 nm; GaN 3.4 eV → 365 nm (near ultraviolet, used for blue and ultraviolet emitters with alloying); diamond 5.47 eV → 227 nm. A photodetector's long-wavelength cutoff is set directly by its gap.

## Exercises

1. Classify, using filling and overlap arguments: sodium (1 valence electron/atom), magnesium (2, bands overlap), silicon (4, gap 1.12 eV), diamond (4, gap 5.47 eV). State what extra information beyond electron count you used.
2. Estimate n_i for a semiconductor with E_g = 1.42 eV at 300 K, taking √(N_cN_v) = 10¹⁹ cm⁻³. Compare with silicon and comment on leakage currents in devices.
3. By what factor does silicon's intrinsic carrier density increase from 300 K to 350 K? Ignore the temperature dependence of N_c and N_v, then state whether including it increases or decreases your factor.
4. A donor level lies 45 meV below the conduction band. At 300 K, estimate the fraction of donors ionised in a crude Boltzmann picture, and explain why the true fraction is even higher when the chemical potential lies below the donor level.
5. A crystal absorbs strongly for wavelengths shorter than 620 nm and is transparent at longer wavelengths. Estimate E_g and predict its colour in transmission.
6. Resistivity data for an intrinsic semiconductor give ln ρ proportional to 1/T with slope 6,500 K. Estimate E_g. What slope would you expect in a freeze-out range dominated by donor ionisation with binding energy 45 meV?

### Solutions

1. Sodium: odd count, half-filled band, metal. Magnesium: even count but band overlap gives partial filling of two bands, metal. Silicon: even count, filled valence band, small gap, semiconductor. Diamond: same filling, large gap, insulator. Beyond counting, the classification needed band overlap and gap size relative to k_BT.
2. n_i ≈ 10¹⁹ × exp(−1.42/0.0517) = 10¹⁹ × exp(−27.5) ≈ 10¹⁹ × 1.2 × 10⁻¹² ≈ 1.2 × 10⁷ cm⁻³, about a thousand times below silicon's 10¹⁰ cm⁻³. Larger-gap devices have far smaller thermal leakage, one reason GaAs and wider-gap materials are favoured for high-temperature and low-leakage electronics.
3. n_i ∝ exp(−E_g/2k_BT). The ratio is exp[−(1.12/(2 × 8.617 × 10⁻⁵))(1/350 − 1/300)] = exp[−6,500 × (−4.76 × 10⁻⁴)] = exp(3.10) ≈ 22. Including N_c, N_v ∝ T^(3/2) each multiplies by (350/300)^(3/2) ≈ 1.26, increasing the factor to about 28.
4. A Boltzmann estimate gives ionisation controlled by exp(−45/25.9) ≈ 0.18 as the neutral fraction scale, suggesting most donors ionised. In reality, when μ lies below the donor level, the Fermi–Dirac occupation of the donor level is small, so nearly all donors are empty of their electron, that is, ionised. Freeze-out occurs only at low temperature, when μ rises toward the donor level.
5. E_g ≈ 1240/620 ≈ 2.0 eV. The crystal absorbs blue, green, and yellow-green light and transmits red, so in transmission it appears red-orange. Many coloured semiconductors and pigments owe their colour to exactly such an edge.
6. In the intrinsic range ρ ∝ exp(E_g/2k_BT), so slope = E_g/2k_B = 6,500 K gives E_g = 2 × 8.617 × 10⁻⁵ × 6,500 ≈ 1.12 eV: silicon. In donor freeze-out the activation is roughly half the donor binding energy in the simplest model, slope ≈ 0.045/(2 × 8.617 × 10⁻⁵) ≈ 260 K, far shallower.

## Essay prompts

1. "The difference between a metal and an insulator is not how many electrons there are, but whether the band is full." Explain this statement, including why a filled band carries no current and how band overlap and Mott physics qualify the rule.
2. Silicon is indirect-gap and gallium arsenide is direct-gap. Trace the consequences for light emission, light absorption, solar cells, and lasers, and explain the momentum-conservation argument behind them.
