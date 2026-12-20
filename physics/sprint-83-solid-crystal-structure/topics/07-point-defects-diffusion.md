# Topic 7 — Point Defects and Diffusion

No real crystal is perfect, and its imperfections are not a footnote: they control electrical conductivity in semiconductors, colour in gemstones, creep in turbine blades, and the rate at which atoms move through solids. This topic treats **point defects** — irregularities localised at single lattice sites — their equilibrium concentrations, their charge states in ionic and semiconducting crystals, and the atomic diffusion they enable. The central surprise is thermodynamic: at any temperature above absolute zero, a perfect crystal is not the equilibrium state. Defects form spontaneously, in numbers set by a balance of energy and entropy.

## Vacancies and interstitials

A **vacancy** is an empty lattice site; a **self-interstitial** is an extra atom squeezed into a hole between sites. Foreign atoms enter either substitutionally (replacing a host atom) or interstitially (in the holes of Topic 2 — carbon in iron is the classic case). Creating a vacancy costs a formation energy E_{f}, typically 0.7–1.5 eV in metals (aluminium about 0.67 eV, copper about 1.28 eV), because bonds are broken and neighbours relax. A self-interstitial costs more, 3–5 eV, because the crowded atom strains the lattice severely.

Why do vacancies form at all, if they cost energy? Because they increase entropy: choosing which n of N sites are vacant can be done in N!/(n!(N−n)!) ways. Minimising the free energy F = nE_{f} − TS_{config} with respect to n gives the equilibrium fraction

$$ n/N = exp(−E_{f} / k_{B} T) $$

(up to a prefactor of order unity from vibrational entropy). The exponential is unforgiving. For E_{f} = 1.0 eV at T = 1000 K, k_{B}T = 0.0862 eV and n/N = exp(−11.6) = 9 × 10^{−6}: about one site in a hundred thousand is empty. At 300 K, k_{B}T = 0.0259 eV and n/N = exp(−38.7) = 1.6 × 10^{−17}: essentially none. Near the melting point, typical metals reach vacancy fractions of 10^{−4} to 10^{−3} — one site in a few thousand empty, a substantial population that measurably expands the lattice and accelerates diffusion. Quenching a hot metal traps excess vacancies, which then cluster, collapse into dislocation loops, or migrate to sinks during ageing.

## Defects in ionic crystals

In ionic crystals, defects must respect charge neutrality overall. A **Schottky defect** in NaCl is a pair: one Na^{+} vacancy plus one Cl^{-} vacancy, removing a formula unit to the surface. A **Frenkel defect** is a vacancy–interstitial pair of the same species: an ion leaves its site for an interstitial hole. Which dominates depends on sizes: NaCl, with similar-sized ions and no roomy holes, favours Schottky defects (formation energy about 2.3 eV per pair, so each vacancy effectively costs half that in the exponent); silver bromide, with a small Ag^{+} ion and accessible interstitial sites, favours Frenkel defects. The equilibrium fractions follow the same exponential law with the appropriate energies and square-root factors from the pair statistics.

Point defects also carry colour and charge. An electron trapped at an anion vacancy is an **F-centre** (from the German Farbzentrum): it absorbs visible light, turning NaCl yellow, KCl violet. In semiconductors, substitutional impurities are point defects with electronic levels in the band gap: phosphorus in silicon donates its fifth electron with a binding energy of only about 45 meV, so at room temperature (k_{B}T = 25.9 meV) most donors are ionised and the crystal conducts with electrons whose density is set by the doping — one part per million of phosphorus gives roughly 5 × 10^{16} carriers per cm^{3}, since silicon has 5.0 × 10^{22} atoms/cm^{3}. The entire electronics industry is, in this sense, controlled point-defect engineering.

## Diffusion: defects in motion

Atoms move through crystals by hopping between sites, most commonly by exchanging with a neighbouring vacancy, or, for small interstitials, by jumping between holes. The macroscopic result is Fick's laws: flux J = −D ∂c/∂x, with diffusion coefficient

$$ D = D_{0} exp(−Q / k_{B} T) $$

where Q is an activation energy combining defect formation and migration for vacancy diffusion, or migration alone for interstitials. Carbon in fcc iron has D_{0} ≈ 2 × 10^{−5} m^{2}/s and Q ≈ 1.4 eV; at 1000 °C (1273 K, k_{B}T = 0.1097 eV), D = 2 × 10^{−5} × exp(−12.8) = 5.6 × 10^{−11} m^{2}/s. The characteristic diffusion distance in time t is √(Dt): in one hour, √(5.6 × 10^{−11} × 3600) = 4.5 × 10^{−4} m = 0.45 mm. That is the scale of case-hardening, where carbon is diffused into steel surfaces to harden them. At room temperature the same formula gives D ≈ 2 × 10^{−5} × exp(−54) ≈ 10^{−28} m^{2}/s: carbon is effectively frozen, which is why hardened steel stays hard.

Random-walk statistics connect the microscopic hop to D: if an atom makes hops of length a at rate Γ, then in three dimensions D = (1/6)Γa^{2} (for a simple cubic geometry; factors vary). The hop rate itself is an attempt frequency of order 10^{13} s^{−1} — a lattice vibration frequency — times a Boltzmann factor exp(−E_{m}/k_{B}T) for surmounting the migration barrier E_{m}. Diffusion is thus vibration plus thermal activation, and its strong temperature dependence is why processes from sintering to semiconductor doping are specified to the degree.

Defects also bind to each other. A vacancy and a solute atom may attract, forming a complex that diffuses as a unit; two vacancies form a divacancy with its own binding energy; in irradiated materials, cascades of displaced atoms leave vacancy clusters and interstitial loops that harden and embrittle the metal. Charge states matter too: a vacancy in a semiconductor can trap electrons or holes, shifting the Fermi level and compensating intentional doping — the reason some semiconductors resist being doped one way. Point-defect physics is therefore not a list of isolated flaws but a chemistry of quasi-particles, with reactions, binding energies, and equilibrium constants of their own.

> **Misconception:** A perfect crystal is the natural state and defects are damage. At finite temperature the equilibrium crystal contains a definite, nonzero defect population, because configurational entropy always wins at small defect numbers: the first vacancy added to a perfect crystal increases entropy enormously (it can go on any of N sites) at finite energy cost, so free energy decreases. Perfection is the zero-temperature limit only. A second error is treating vacancy concentration as a materials constant — it varies by orders of magnitude with temperature, which is precisely what makes quenching and annealing effective.

## Worked examples

**Example 1 — Vacancies in aluminium.** E_{f} = 0.67 eV. At the melting point, 933 K, k_{B}T = 0.0804 eV, so n/N = exp(−0.67/0.0804) = exp(−8.33) = 2.4 × 10^{−4}, roughly one vacancy per 4000 atoms (vibrational-entropy prefactors raise this somewhat). At 300 K, n/N = exp(−25.9) = 5.6 × 10^{−12}. Quenching from near melting therefore supersaturates the vacancy population by a factor of about 4 × 10^{7}, driving precipitation hardening in aluminium alloys as the excess vacancies enable solute clustering at room temperature.

**Example 2 — Doping silicon.** Silicon atom density: 8 atoms per (5.431 Å)^{3} = 8/160.2 Å^{3} = 0.0499 Å^{−3} = 4.99 × 10^{22} cm^{−3}. Doping with phosphorus at 1 part per 10^{8} gives 5.0 × 10^{14} donors/cm^{3}. If fully ionised, the electron density is 5.0 × 10^{14} cm^{−3}, compared with the intrinsic carrier density of pure silicon at 300 K, about 1.0 × 10^{10} cm^{−3}. A one-part-in-a-hundred-million impurity raises the carrier density by a factor of 50,000 — defect concentrations that chemistry would call negligible dominate electronics.

**Example 3 — Diffusion length for doping.** Boron is diffused into silicon at 1100 °C with D ≈ 1.5 × 10^{−17} m^{2}/s (order of magnitude). In 1 hour, √(Dt) = √(1.5 × 10^{−17} × 3600) = √(5.4 × 10^{−14}) = 2.3 × 10^{−7} m = 0.23 μm. Junction depths in devices are set by such calculations: time and temperature are traded against each other through the exponential, with temperature the far stronger lever.

## Exercises

1. A metal has vacancy formation energy 1.28 eV (copper). Compute the equilibrium vacancy fraction at 300 K, 800 K, and 1358 K (melting point). Use k_{B} = 8.617 × 10^{−5} eV/K.
2. How many vacancies per cubic metre are there in copper at 1000 K? Copper atom density is 8.47 × 10^{28} m^{−3} and E_{f} = 1.28 eV.
3. A Schottky pair in an ionic crystal costs 2.3 eV. Estimate the fraction of vacant cation sites at 800 K, treating the effective exponent as exp(−E_{pair}/(2k_{B}T)).
4. Carbon diffuses in fcc iron with D_{0} = 2 × 10^{−5} m^{2}/s, Q = 1.4 eV. Compute D at 900 °C and the diffusion distance in 10 hours.
5. An atom hops with attempt frequency 10^{13} s^{−1} and migration barrier 0.9 eV. Compute the hop rate at 600 K and at 300 K.
6. Phosphorus donors in silicon have binding energy 45 meV. Estimate the ionised fraction at 300 K using a Boltzmann factor exp(−E/k_{B}T) as a rough guide, and comment on the approximation.

### Solutions

1. k_{B}T at 300 K = 0.02585 eV: exp(−49.5) = 3.2 × 10^{−22}. At 800 K, k_{B}T = 0.0689 eV: exp(−18.6) = 8.5 × 10^{−9}. At 1358 K, k_{B}T = 0.1170 eV: exp(−10.94) = 1.8 × 10^{−5}. (Prefactors of order a few raise these; the trend over 17 orders of magnitude is the point.)
2. At 1000 K, k_{B}T = 0.08617 eV, fraction = exp(−14.86) = 3.5 × 10^{−7}. Vacancy density = 8.47 × 10^{28} × 3.5 × 10^{−7} = 3.0 × 10^{22} m^{−3} — thirty thousand billion billion vacancies per cubic metre, yet only one site in three million.
3. Exponent: −2.3/(2 × 8.617 × 10^{−5} × 800) = −2.3/0.1379 = −16.68; fraction = 5.7 × 10^{−8}. Even in a strongly bound ionic crystal, tens of millions of Schottky pairs per mole of sites exist at 800 K, carrying ionic conductivity.
4. T = 1173 K, k_{B}T = 0.1011 eV. D = 2 × 10^{−5} exp(−13.85) = 2 × 10^{−5} × 9.6 × 10^{−7} = 1.9 × 10^{−11} m^{2}/s. Distance in 36,000 s: √(1.9 × 10^{−11} × 3.6 × 10^{4}) = √(6.9 × 10^{−7}) = 8.3 × 10^{−4} m = 0.83 mm.
5. At 600 K, k_{B}T = 0.0517 eV: rate = 10^{13} exp(−17.4) = 10^{13} × 2.8 × 10^{−8} = 2.8 × 10^{5} hops/s. At 300 K: 10^{13} exp(−34.8) = 10^{13} × 7.6 × 10^{−16} = 7.6 × 10^{−3} hops/s, about one hop per two minutes. A factor of two in temperature changes the rate by nearly eight orders of magnitude.
6. exp(−45/25.85) = exp(−1.74) = 0.175. The rough estimate suggests substantial ionisation; the full Fermi–Dirac treatment, accounting for the conduction band's large density of states, gives near-complete ionisation at room temperature for typical doping. The Boltzmann factor alone underestimates ionisation because it ignores the entropy of the freed electron in the band.

## Essay prompts

1. Derive the equilibrium vacancy concentration from free-energy minimisation, and explain physically why the first few vacancies always lower the free energy at finite temperature.
2. "The electronics industry is controlled point-defect engineering." Discuss, with quantitative reference to doping levels, donor binding energies, and diffusion-controlled junction formation.
