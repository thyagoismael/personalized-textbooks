# Topic 2 — Doping: n-Type and p-Type Material

Pure silicon contains about 5 × 10^{22} atoms per cubic centimetre and, at room temperature, only about 10^{10} free carriers per cubic centimetre. Replace one silicon atom in a million with a suitable impurity atom and the impurity, not temperature, decides how many carriers there are. That controlled contamination is **doping**, the foundational manufacturing act of electronics: every diode and transistor is a pattern of differently doped regions in one crystal. Carrier densities can be set from about 10^{13} to above 10^{20} cm^{-3}, seven orders of magnitude, with impurities always a small fraction of host atoms.

## Donors and acceptors

Silicon has four valence electrons and bonds tetrahedrally to four neighbours. Substitute a phosphorus atom, with five valence electrons. Four electrons join the bonds; the fifth is bound only weakly to the phosphorus ion, in a large, hydrogen-like orbit, with a binding energy of about 45 meV. Room-temperature thermal energy, kT ≈ 26 meV, is enough to ionize most of these **donor** atoms: the extra electron escapes into the conduction band, leaving behind a fixed positive ion. The material now has far more electrons than holes and is called **n-type**. Arsenic and antimony act similarly, with donor levels about 54 and 39 meV below the conduction-band edge.

Substitute instead a boron atom, with three valence electrons. One bond is missing an electron; the boron can capture an electron from the valence band, becoming a fixed negative ion and leaving a mobile hole behind. Boron is an **acceptor**, its level about 45 meV above the valence-band edge, and the resulting material, with holes as majority carriers, is **p-type**. Aluminium, gallium, and indium are also acceptors in silicon, with deeper levels.

The small binding energies are the key. A donor level 45 meV below the conduction band is nothing like the 1.12 eV band gap: ionization is easy at room temperature, so each donor contributes roughly one conduction electron. If N_d is the donor density and N_a the acceptor density, charge neutrality in equilibrium requires

$$ n + N_a^{−} = p + N_d^{+} $$

where N_d^{+} and N_a^{−} are the ionized fractions. When donors dominate and are fully ionized, n ≈ N_d − N_a, and the mass-action law then fixes p = n_i²/n. The net doping, not the total impurity content, sets the carrier density — a sample containing both donors and acceptors is **compensated**, and heavy compensation degrades mobility (both species of ion scatter carriers) while delivering few net carriers.

## The Fermi level under doping

Doping moves the Fermi level. In n-type material E_F rises toward the conduction band; in p-type it falls toward the valence band. Quantitatively, for non-degenerate material,

$$ E_F − E_i = kT ln(n/n_i) = −kT ln(p/n_i) $$

where E_i is the intrinsic Fermi level near mid-gap. Each factor of ten in carrier density moves E_F by kT ln 10 ≈ 59.5 meV at 300 K. Doping to n = 10^{16} cm^{-3}, a factor of 10^{6} above n_i, puts E_F about 0.36 eV above E_i, hence about 0.20 eV below the conduction-band edge. Doping to 10^{19} cm^{-3} pushes E_F essentially to the band edge; beyond that the material is **degenerate**, the Boltzmann formulas fail, and it behaves increasingly like a metal, with carrier density nearly independent of temperature. Degenerate doping is used deliberately for ohmic contacts and transistor emitters, where low resistance matters more than semiconducting sensitivity.

When differently doped regions are joined, Fermi levels must align and band edges bend to allow it. That bending is the p–n junction's built-in voltage (Topic 4).

## Temperature regimes: freeze-out, saturation, intrinsic

Carrier density in doped material passes through three regimes as temperature rises. At very low temperature, kT is far below the donor binding energy and donors are neutral: carriers **freeze out**, and n falls exponentially as temperature drops. For phosphorus in silicon, freeze-out matters below roughly 100 K. In the intermediate **saturation** (or exhaustion) regime, essentially all donors are ionized but n_i is still negligible beside N_d, so n ≈ N_d, nearly independent of temperature. This is the normal operating regime of devices. At high temperature, thermally generated pairs overwhelm the doping: once n_i approaches N_d, the material turns intrinsic and device structures wash out. For N_d = 10^{15} cm^{-3}, n_i reaches that value near 570 K in silicon; for N_d = 10^{17} cm^{-3}, not until roughly 750 K. Wide-bandgap materials such as SiC and GaN, with far smaller n_i at any given temperature, keep working where silicon devices have long since gone intrinsic — a central reason for their use in high-temperature and high-power electronics.

Mobility varies too: phonon scattering strengthens with temperature (mobility roughly ∝ T^{-3/2} when lightly doped), ionized-impurity scattering weakens, so resistivity is never perfectly flat.

## How doping is done

Two industrial methods dominate. In **ion implantation**, dopant ions are accelerated to energies from a few keV to MeV and fired into the wafer; dose (ions per unit area) and energy (depth) are controlled electronically, and a subsequent anneal repairs crystal damage and activates the dopants. Implantation is the workhorse of integrated-circuit fabrication because it is precise and can be masked with photoresist. In **diffusion**, the wafer is exposed to a dopant source at high temperature (roughly 900–1200 °C) and dopant atoms diffuse inward, with a profile set by time and temperature through the diffusion coefficient. Every high-temperature step also moves previously placed dopants, so fabrication runs hottest-first where possible. Epitaxy — growing a crystalline layer with doping set during growth — is the third route, important for power and compound-semiconductor devices.

> **Misconception:** n-type material is negatively charged and p-type positively charged. Both are electrically neutral overall. In n-type material the extra mobile electrons are balanced by fixed positive donor ions; in p-type material the mobile holes are balanced by fixed negative acceptor ions. Charge neutrality is exactly what the equation n + N_a^{−} = p + N_d^{+} expresses. Net charge appears only in special regions, such as the depletion zone of a junction, where mobile carriers have left and the fixed ions stand uncompensated. A second error is assuming more doping is always better: it raises conductivity but lowers mobility, shortens minority-carrier lifetime, narrows depletion widths, and eventually makes the material degenerate and metal-like, destroying the very junction behaviour devices rely on.

## Worked examples

**Example 1 — Net doping with compensation.** A silicon sample contains N_d = 2.0 × 10^{16} cm^{-3} donors and N_a = 5.0 × 10^{15} cm^{-3} acceptors, all ionized at 300 K. Net doping is N_d − N_a = 1.5 × 10^{16} cm^{-3}, so n ≈ 1.5 × 10^{16} cm^{-3} and p = n_i²/n = 10^{20}/(1.5 × 10^{16}) ≈ 6.7 × 10^{3} cm^{-3}. The Fermi level sits kT ln(n/n_i) = 25.85 meV × ln(1.5 × 10^{6}) ≈ 25.85 × 14.2 ≈ 367 meV above E_i. Note that 2.5 × 10^{16} cm^{-3} ionized impurities scatter carriers even though only 1.5 × 10^{16} cm^{-3} net carriers result.

**Example 2 — Resistivity of p-type silicon.** Boron-doped silicon with N_a = 10^{16} cm^{-3} has p ≈ 10^{16} cm^{-3} and hole mobility about 400 cm²/(V·s) at that doping. Conductivity σ = e p μ_p = (1.602 × 10^{-19})(10^{16})(400) = 0.64 S/cm, so ρ ≈ 1.6 Ω·cm. The same density of donors would give, with μ_n ≈ 1200 cm²/(V·s), ρ ≈ 0.52 Ω·cm — about three times lower, reflecting the mobility ratio. Wafer vendors specify resistivity rather than doping, so converting between the two, with mobility's doping dependence included, is a routine design step.

**Example 3 — When does doped silicon go intrinsic?** Take N_d = 10^{15} cm^{-3}. Intrinsic behaviour begins when n_i(T) ≈ N_d, a factor of 10^{5} above its 300 K value. Using n_i ∝ exp(−E_g/(2kT)) with E_g/(2k) ≈ 6500 K: ln(10^{5}) = 11.5 = 6500 × (1/300 − 1/T), so 1/300 − 1/T = 1.77 × 10^{-3}, giving 1/T = 1.56 × 10^{-3} and T ≈ 640 K. Including the T^{3/2} prefactor of N_c and N_v lowers this somewhat, to roughly 570–600 K. Either way, a lightly doped silicon device is in serious trouble well below 350 °C, which is why silicon junction temperatures are normally kept under about 150–175 °C, long before the intrinsic limit, to control leakage.

## Exercises

1. A sample has N_a = 10^{17} cm^{-3}, no donors, at 300 K. Find p, n, and the position of E_F relative to E_i.
2. How many donor atoms per cubic centimetre are needed for n = 10^{18} cm^{-3}, and what fraction of silicon atoms (5 × 10^{22} cm^{-3}) does that represent? Express also in parts per million.
3. A compensated sample has N_d = 10^{16} cm^{-3} and N_a = 9 × 10^{15} cm^{-3}. Find n and p at 300 K, and explain why its mobility is worse than an uncompensated sample with the same n.
4. Estimate E_c − E_F for n = 10^{17} cm^{-3} at 300 K using N_c = 2.8 × 10^{19} cm^{-3}. Then estimate it for n = 10^{19} cm^{-3} and state why the formula is unreliable there.
5. A phosphorus donor level lies 45 meV below E_c. Compare this with kT at 300 K, 77 K (liquid nitrogen), and 20 K, and use the comparison to explain freeze-out qualitatively.
6. Resistivity of an n-type wafer is specified as 10 Ω·cm. Taking μ_n ≈ 1350 cm²/(V·s) (light doping), estimate N_d. Check self-consistency of the mobility assumption.

### Solutions

1. p ≈ N_a = 10^{17} cm^{-3}; n = 10^{20}/10^{17} = 10^{3} cm^{-3}. E_F − E_i = −kT ln(p/n_i) = −25.85 meV × ln(10^{7}) ≈ −25.85 × 16.1 ≈ −417 meV: the Fermi level is about 0.42 eV below mid-gap, roughly 0.14 eV above the valence-band edge.
2. N_d ≈ 10^{18} cm^{-3}. Fraction = 10^{18}/(5 × 10^{22}) = 2 × 10^{-5}, i.e. 20 parts per million — one atom in fifty thousand. Even "heavy" doping is chemically dilute.
3. Net doping 10^{15} cm^{-3}, so n ≈ 10^{15} cm^{-3} and p = 10^{20}/10^{15} = 10^{5} cm^{-3}. But total ionized impurities are 1.9 × 10^{16} cm^{-3}, nineteen times the net carrier density; all of them scatter carriers, so mobility resembles that of material doped near 2 × 10^{16} cm^{-3}, not 10^{15} cm^{-3}.
4. E_c − E_F = kT ln(N_c/n) = 25.85 × ln(280) ≈ 25.85 × 5.63 ≈ 146 meV. For n = 10^{19}: 25.85 × ln(2.8) ≈ 25.85 × 1.03 ≈ 27 meV, about one kT. The Boltzmann tail approximation requires E_c − E_F much greater than kT; here states near the band edge are substantially filled and Fermi–Dirac statistics are needed. The material is at the edge of degeneracy.
5. kT is 25.9 meV at 300 K, 6.6 meV at 77 K, and 1.7 meV at 20 K. At 300 K, kT is comparable to the 45 meV binding energy and, with the large density of conduction-band states available, most donors ionize. At 77 K, kT is about one seventh of the binding energy, ionization is partial; at 20 K it is negligible and carriers freeze onto donors. (The precise ionized fraction also depends on doping through the Fermi level, which is why freeze-out curves shift with N_d.)
6. σ = 0.1 S/cm = e N_d μ_n, so N_d = 0.1/[(1.602 × 10^{-19})(1350)] ≈ 4.6 × 10^{14} cm^{-3}. At that doping mobility is indeed close to its low-doping value, so the estimate is self-consistent.

## Essay prompts

1. Doping is controlled contamination at the parts-per-million level, yet it determines device behaviour over many orders of magnitude. Explain, with numbers, how such dilute impurities dominate carrier densities, and why compensation and degeneracy limit the useful range.
2. Trace carrier density in doped silicon from 20 K to 700 K, explaining freeze-out, saturation, and intrinsic regimes, and connect each regime to a practical device constraint or application.
