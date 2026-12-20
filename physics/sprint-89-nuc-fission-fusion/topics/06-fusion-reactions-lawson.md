# Topic 6 — Fusion Reactions and the Lawson Criterion

Terrestrial fusion cannot copy the Sun. We have no gravitational confinement, no billion-year patience, and no use for a power density of hundreds of watts per cubic metre. Instead, fusion energy research chooses the easiest reaction nature offers — deuterium plus tritium — heats fuel to around 150 million kelvin, ten times the solar core, and fights to confine the resulting plasma long enough and densely enough that fusion power exceeds the power needed to sustain it. The quantitative statement of that fight is the Lawson criterion, and its modern form, the triple product, is the scoreboard by which every fusion device is judged.

## Choosing the reaction

Candidate reactions, with energy releases, are:

$$ D + T → ^{4}He (3.5 MeV) + n (14.1 MeV), ; total 17.6 MeV $$

$$ D + D → ^{3}He (0.82 MeV) + n (2.45 MeV), ; total 3.27 MeV $$

$$ D + D → T (1.01 MeV) + p (3.02 MeV), ; total 4.03 MeV $$

$$ D + ^{3}He → ^{4}He (3.6 MeV) + p (14.7 MeV), ; total 18.3 MeV $$

The deuterium–tritium (D–T) reaction has by far the largest cross section at accessible temperatures, peaking around 5 barns near 100 keV centre-of-mass energy, thanks to a resonance in the compound nucleus ^{5}He. At 10–20 keV, the D–T reactivity — the thermally averaged product of cross section and relative speed, written ⟨σv⟩ — exceeds D–D reactivity by roughly two orders of magnitude. That advantage outweighs D–T's drawbacks: tritium is radioactive (half-life 12.3 years), essentially absent in nature, and must be bred from lithium; and 80 percent of the energy leaves as a 14.1 MeV neutron that cannot be magnetically confined, damaging and activating the reactor wall. D–D fuel is abundant — deuterium is about 1 in 6400 hydrogen atoms in seawater — but demands far higher temperature and confinement. D–^{3}He produces charged particles only, ideal in principle, but ^{3}He is scarce on Earth and the higher charge raises the barrier. First-generation fusion is therefore D–T, and every serious power-reactor design accepts neutron bombardment as the price of the easiest reaction.

Energy per unit mass favours fusion over fission. One D–T reaction releases 17.6 MeV from 5 atomic mass units of fuel; one fission releases about 200 MeV from 235 units. Per kilogram, D–T fuel yields about 3.4 × 10^{14} J, roughly four times fission's 8.2 × 10^{13} J per kilogram of ^{235}U, and the fuel is derived from seawater and lithium rather than mined fissile ore. A 1 GW electric fusion plant at 40 percent efficiency would burn only a few hundred kilograms of D–T mixture per year — though, as Topic 7 discusses, it must breed its tritium in a lithium blanket and replace neutron-damaged components, so fuel mass is not the whole story.

## Plasma conditions

At fusion temperatures matter is a plasma: electrons stripped from nuclei, both species moving thermally at keV energies. Temperature is quoted in keV, with 1 keV corresponding to 11.6 million kelvin; D–T reactors target 10–20 keV, or 120–230 million kelvin. Density in magnetic confinement is around 10^{20} particles per cubic metre — about a million times thinner than air — because magnetic fields can only hold limited plasma pressure. Inertial confinement takes the opposite route: compress fuel to hundreds of grams per cubic centimetre, denser than lead, for nanoseconds. Both approaches must satisfy the same underlying criterion.

## Deriving the Lawson criterion

Consider a D–T plasma with ion density n (half deuterium, half tritium), temperature T, and energy confinement time τ_{E}, defined as stored thermal energy divided by power loss rate. Fusion power density is

$$ P_{fusion} = n_{D} n_{T} ⟨σv⟩ E_{fusion} = (n^{2}/4) ⟨σv⟩ E_{fusion} $$

Only the alpha-particle share, 3.5 of 17.6 MeV, stays in the plasma to heat it; neutrons escape. Ignition — self-sustaining burn with no external heating — requires alpha heating to balance losses:

$$ (n^{2}/4) ⟨σv⟩ E_{alpha} ≥ 3 n k T / τ_{E} $$

where 3nkT is the thermal energy density of ions plus electrons. Rearranging gives the Lawson criterion in triple-product form:

$$ n T τ_{E} ≥ 12 k T^{2} / (⟨σv⟩ E_{alpha}) $$

The right-hand side depends only on temperature through the reactivity. For D–T it is minimised near T ≈ 15 keV, where the required triple product is about 3 × 10^{21} keV·s/m^{3}. Equivalently, at 15 keV the density–time product nτ_{E} must exceed roughly 2 × 10^{20} s/m^{3}. Breakeven — fusion power equal to external heating power, Q = 1 — requires a triple product a few times smaller than ignition, because external heating helps; a power reactor wants Q of 10 or more, approaching ignition so that recirculating power stays a small fraction of output.

The criterion exposes the two confinement strategies as opposite corners of parameter space. A tokamak aims for n ≈ 10^{20} m^{-3}, T ≈ 15 keV, τ_{E} ≈ 2 s: triple product about 3 × 10^{21}, near ignition. An inertial-confinement capsule reaches n ≈ 10^{31} m^{-3} at similar temperature but confines for only about 10^{-10} s, reaching a comparable product by density instead of time. The Sun, for comparison, has core density near 10^{32} particles per cubic metre and confinement measured in billions of years, which is why it can burn the feeble proton–proton reaction at 1.35 keV.

## Losses: radiation and transport

Real plasmas lose energy by more than the idealised term above. Bremsstrahlung radiation, emitted as electrons deflect off ions, scales as n^{2}√T and sets a floor: for D–T at reactor temperatures alpha heating exceeds bremsstrahlung, but for higher-charge fuels radiation losses grow and can forbid ignition entirely at some temperatures. Impurities — heavy atoms sputtered from walls — radiate far more strongly and dilute the fuel, which is why plasma purity and wall material choice matter so much. Transport losses, heat and particles leaking across magnetic fields through turbulence, usually dominate in tokamaks and set τ_{E} in practice. Empirically, confinement improves with plasma size, magnetic field, and current, following scaling laws fitted across decades of experiments; extrapolation to reactor scale is the central scientific risk that large devices exist to retire.

> **Misconception:** Fusion requires reaching a particular temperature, after which energy flows freely. Temperature is only one factor of three. A plasma at 15 keV but too dilute, or confined too briefly, loses energy faster than fusion replaces it and cools. Records for temperature alone, density alone, or confinement alone are meaningless; only the triple product, at a temperature where reactivity is favourable, measures progress toward ignition.

## Worked examples

**Example 1 — Triple product of a proposed tokamak.** A design has n = 1.0 × 10^{20} m^{-3}, T = 15 keV, τ_{E} = 2.0 s. Triple product = 10^{20} × 15 × 2 = 3.0 × 10^{21} keV·s/m^{3}, at the approximate D–T ignition threshold. Plasma pressure: p = 2nkT = 2 × 10^{20} × 15 × 10^{3} × 1.602 × 10^{-19} ≈ 4.8 × 10^{5} Pa, about 4.8 bar. A 5.3 T field provides magnetic pressure B^{2}/(2μ_{0}) ≈ 1.12 × 10^{7} Pa, so the plasma beta, pressure ratio, is about 4.3 percent — typical of tokamak operation and a reminder of how inefficiently magnetic pressure is used.

**Example 2 — Tritium burn rate.** A reactor produces 500 MW of fusion power. Each reaction releases 17.6 MeV = 2.82 × 10^{-12} J and consumes one tritium nucleus. Reaction rate = 5.0 × 10^{8}/2.82 × 10^{-12} ≈ 1.77 × 10^{20} per second. Tritium mass burned per day = 1.77 × 10^{20} × 86400/(6.022 × 10^{23}) × 3 g ≈ 0.076 kg, about 76 grams per day. Small in mass, but tritium must be bred at least this fast in the blanket, plus losses and decay, or the reactor starves.

**Example 3 — Q and recirculating power.** A plant produces 2000 MW fusion power with Q = 10, meaning 200 MW of external heating power delivered to the plasma. Thermal power to the turbine is roughly 2200 MW; at 40 percent conversion, gross electric output is 880 MW. If heating systems are 50 percent efficient from electricity to plasma, they draw 400 MW electric, leaving 480 MW net before other plant loads. The arithmetic shows why Q = 1, scientific breakeven, is nowhere near an economic power plant, and why ignition or high Q is required.

## Exercises

1. Compute the energy per kilogram of D–D fuel using an average of 3.65 MeV per reaction of two deuterons, and compare with D–T and fission.
2. A plasma has n = 5 × 10^{19} m^{-3}, T = 10 keV, τ_{E} = 1.0 s. Compute its triple product and state how far it falls short of 3 × 10^{21} keV·s/m^{3}. Which single improvement, doubling n or doubling τ_{E}, helps fusion power density more?
3. Why does only 3.5 MeV of the 17.6 MeV D–T energy heat the plasma, and where does the neutron energy go in a power reactor?
4. Explain why bremsstrahlung losses make proton–boron-11 fusion, despite its aneutronic appeal, far harder than D–T, using charge dependence.
5. An inertial-confinement capsule has n = 10^{31} m^{-3} and τ = 10^{-10} s at T = 10 keV. Compute the triple product and compare with the tokamak of Example 1.
6. Deuterium abundance in seawater is about 1 in 6400 hydrogen atoms. Estimate the fusion energy in one litre of seawater if its deuterium were burned with tritium bred from lithium, stating assumptions.

### Solutions

1. Two deuterons mass 4 u = 6.64 × 10^{-27} kg; energy 3.65 MeV = 5.85 × 10^{-13} J. Per kilogram: 8.8 × 10^{13} J, similar to fission per kilogram of ^{235}U and about a quarter of D–T per kilogram, though D–D fuel needs no tritium breeding.
2. Triple product = 5 × 10^{19} × 10 × 1 = 5 × 10^{20}, a factor of 6 short. Fusion power density scales as n^{2}, so doubling density quadruples fusion power and doubles the triple product, while doubling τ_{E} only doubles the triple product; density is the stronger lever, limited by pressure and stability.
3. The alpha particle is charged, so magnetic fields confine it and collisions thermalise its 3.5 MeV into the plasma. The neutron is neutral and escapes, depositing 14.1 MeV as heat in the surrounding blanket, where it also breeds tritium from lithium; that heat drives the turbine.
4. Bremsstrahlung scales with ion charge squared (and electron density), so boron (Z = 5) radiates far more per ion than hydrogen isotopes, while the required temperature is much higher. For proton–boron, radiation losses rival or exceed fusion alpha heating across much of the range, demanding exceptional confinement and possibly non-thermal schemes.
5. Triple product = 10^{31} × 10 × 10^{-10} = 10^{22} keV·s/m^{3}, above the tokamak value and the ignition threshold on paper. In practice only a central hot spot ignites and burn must propagate into surrounding dense fuel before the capsule disassembles.
6. One litre of water contains about 55.5 mol of H_{2}O, hence 111 mol of hydrogen atoms; deuterium is 111/6400 ≈ 0.0173 mol. Each deuteron burned in D–T releases 17.6 MeV, so energy ≈ 0.0173 × 6.022 × 10^{23} × 2.82 × 10^{-12} ≈ 2.9 × 10^{10} J, roughly the energy in 700 litres of petrol. Assumptions: complete burn and tritium supplied from lithium, not counted in the litre.

## Essay prompts

1. Derive the Lawson criterion in words and symbols, explaining the role of alpha heating, confinement time, and reactivity. Why is the triple product, rather than temperature alone, the honest measure of fusion progress?
2. D–T is the easiest fusion reaction and also the dirtiest, producing energetic neutrons and requiring bred tritium. Argue for and against building first-generation reactors on D–T rather than waiting for advanced fuels.
