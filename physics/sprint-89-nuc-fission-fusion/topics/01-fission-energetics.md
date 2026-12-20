# Topic 1 — Fission: Splitting Heavy Nuclei

A uranium nucleus is a tightly bound object, yet splitting it in two releases energy. That sounds paradoxical only if binding is imagined as a glue that must always cost energy to break. The resolution is that the two fragments are bound even more tightly, per nucleon, than the original nucleus. Fission is therefore a rearrangement from a less favourable binding configuration to a more favourable one, and the difference in binding energy appears as kinetic energy of the fragments, neutrons, and radiation. The same binding-energy curve that explains fission at the heavy end explains fusion at the light end: both move nuclei toward the peak of binding near iron and nickel.

## Binding energy and the curve

The binding energy B of a nucleus is the energy that would be needed to separate it into free protons and neutrons. Equivalently, the bound nucleus has less mass than its separated constituents, by Δm = B/c^{2}. The useful quantity is binding energy per nucleon, B/A, where A is the mass number. For light nuclei B/A rises steeply with A, reaches a broad maximum of about 8.8 MeV per nucleon near A ≈ 56–62, then declines slowly to about 7.6 MeV per nucleon for uranium. The decline at large A is caused mainly by Coulomb repulsion between protons, which grows faster than the short-range strong attraction.

A heavy nucleus such as ^{235}U has B/A ≈ 7.59 MeV. Typical fission fragments near A ≈ 95 and A ≈ 140 have B/A ≈ 8.3 MeV. The gain is roughly 0.7 MeV per nucleon over about 235 nucleons, or roughly 165 MeV. Adding energy carried by emitted neutrons, prompt gamma rays, and the subsequent beta decays of the neutron-rich fragments brings the total recoverable energy to about 200 MeV per fission. This is the central number of fission physics:

$$ E_{fission} ≈ 200 MeV = 200 × 10^{6} × 1.602 × 10^{-19} J ≈ 3.2 × 10^{-11} J $$

One fission is a microscopic amount of energy. Its power comes from numbers: a kilogram of ^{235}U contains about 2.56 × 10^{24} nuclei, so complete fission of one kilogram releases about 8.2 × 10^{13} J, roughly 23 GWh of heat. Burning one kilogram of coal releases roughly 24 MJ, so fissioning a kilogram of ^{235}U releases about three million times as much energy. Chemical reactions release electron-volts per atom; fission releases hundreds of mega-electron-volts per nucleus.

## What a fission event looks like

Thermal-neutron-induced fission of ^{235}U is written schematically as

$$ ^{235}U + n → ^{236}U^{*} → fragment_{1} + fragment_{2} + ν n + energy $$

where the asterisk denotes an excited compound nucleus and ν, the number of neutrons emitted, averages about 2.43 for thermal fission of ^{235}U. The split is rarely into equal halves. The mass distribution is double-humped, peaking near A ≈ 95 and A ≈ 140, because shell structure makes certain fragment configurations especially favourable. A representative channel is

$$ ^{235}U + n → ^{141}Ba + ^{92}Kr + 3n $$

which conserves mass number (235 + 1 = 141 + 92 + 3) and charge (92 = 56 + 36). Many other channels occur.

The energy partition matters for reactor engineering. Of the roughly 200 MeV, about 165–170 MeV appears as kinetic energy of the two fragments, which stop within micrometres in solid fuel and deposit their energy as heat exactly where it is wanted. Prompt neutrons carry about 5 MeV in total, prompt gamma rays about 7 MeV, and the later beta and gamma decays of fission products add roughly 13 MeV over times from seconds to years. Antineutrinos from beta decay carry away about 10 MeV and are effectively lost. A small, crucial fraction is released late: this decay heat continues after the chain reaction stops, a fact that dominates reactor safety in Topic 8.

## Why some nuclei fission easily and others do not

Fission must overcome a fission barrier: as the nucleus deforms from spherical toward two separated fragments, surface energy first rises before Coulomb repulsion takes over and pulls the fragments apart. In the liquid-drop picture, the competition is captured by the fissility parameter, proportional to Z^{2}/A. For ^{235}U, Z^{2}/A = 92^{2}/235 ≈ 36.0. When a thermal neutron is absorbed, the compound nucleus ^{236}U is formed with excitation energy equal to the neutron separation energy, about 6.5 MeV, which exceeds its fission barrier of about 5.7 MeV. Fission therefore proceeds even for a neutron of essentially zero kinetic energy. Such nuclei are called fissile: ^{235}U, ^{239}Pu, and ^{233}U are the standard examples.

For ^{238}U the arithmetic differs. Absorbing a neutron forms ^{239}U with excitation about 4.8 MeV, below a barrier of about 6.2 MeV, because pairing effects make the separation energy smaller for this even–odd combination. A thermal neutron therefore almost never induces fission in ^{238}U; the neutron must bring roughly 1 MeV or more of kinetic energy. ^{238}U is fissionable by fast neutrons but not fissile. This single MeV-scale difference shapes the entire fuel cycle: natural uranium is 99.3 percent ^{238}U and only 0.72 percent ^{235}U, so reactors either enrich the ^{235}U fraction or use a moderator efficient enough to sustain a chain reaction on natural uranium.

## Cross sections: the probability language

Whether an incoming neutron causes fission, is captured, or scatters is expressed through cross sections, measured in barns, where 1 barn = 10^{-28} m^{2}. A cross section is an effective target area per nucleus: reaction rate equals neutron flux times number of target nuclei times cross section. For thermal neutrons (energy about 0.025 eV, speed about 2200 m/s), ^{235}U has a fission cross section of about 585 barns and a total absorption cross section of about 680 barns. ^{238}U at thermal energy has a capture cross section of only about 2.7 barns and essentially no fission. The ratio of roughly two hundred explains why the rare ^{235}U dominates thermal fission despite its low abundance.

Cross sections depend strongly on neutron energy, following a 1/v law at low energy, showing capture resonances at intermediate energies, and falling to a few barns at fast energies. Reactor design arranges neutron energies so the right cross sections win.

> **Misconception:** Fission energy comes from converting matter into energy, as if mass simply vanishes. The precise statement is that the products have slightly less total rest mass than the reactants — by about 200 MeV/c^{2}, roughly 0.09 percent of the mass involved — and that mass difference equals the kinetic and radiant energy released, by E = mc^{2}. The nucleons themselves almost all survive; they are rearranged into more tightly bound nuclei. Chemistry also involves mass differences, but a billion times smaller per reaction, which is why E = mc^{2} is never noticed there.

## Worked examples

**Example 1 — Energy from one gram.** How much energy is released by complete fission of 1.00 g of ^{235}U, and how long would it power a 100 W load? Number of nuclei: (1.00/235) × 6.022 × 10^{23} ≈ 2.56 × 10^{21}. Energy: 2.56 × 10^{21} × 3.2 × 10^{-11} J ≈ 8.2 × 10^{10} J. At 100 W, time = 8.2 × 10^{10}/100 = 8.2 × 10^{8} s ≈ 26 years. In practice no fuel is fissioned completely; this is the scale set by physics, not an engineering promise.

**Example 2 — Binding-energy estimate.** Estimate the fission energy from B/A values: ^{235}U at 7.59 MeV per nucleon, fragments averaging 8.30 MeV per nucleon, with 233 nucleons ending in fragments and 2–3 free neutrons. Initial binding: 235 × 7.59 ≈ 1784 MeV. Final fragment binding: 233 × 8.30 ≈ 1934 MeV. Difference: about 150 MeV, to which neutron kinetic energy and later beta decays add tens of MeV, consistent with the roughly 200 MeV total. The estimate is rough because B/A varies between fragment pairs, but it shows where the energy lives.

**Example 3 — Fission rate of a power reactor.** A reactor produces 3000 MW of heat. Assuming 200 MeV of recoverable energy per fission, find the fission rate and the mass fissioned per day. Rate = 3.0 × 10^{9} J/s divided by 3.2 × 10^{-11} J ≈ 9.4 × 10^{19} fissions per second. Per day: 9.4 × 10^{19} × 86400 ≈ 8.1 × 10^{24} fissions, which is 13.5 mol, or about 3.2 kg of heavy nuclei fissioned per day. A large reactor thus consumes kilograms per day, not tonnes — the tonnes of fuel loaded are mostly ^{238}U and oxygen, present for neutron economy and endurance.

## Exercises

1. Compute the energy released by complete fission of 10 kg of ^{235}U in joules and in GWh. Compare with burning 10 kg of coal at 24 MJ/kg.
2. A fragment pair has A = 95 and A = 138, with 3 neutrons emitted from ^{236}U. Check mass-number conservation. If the fragments have charges 38 and 54, check charge conservation and name the elements (Z = 38 is strontium, Z = 54 is xenon).
3. Using B/A = 7.59 MeV for ^{235}U and 8.79 MeV for ^{56}Fe, explain quantitatively why fission fragments near A = 140, not iron, are the typical products, even though iron is more bound per nucleon.
4. Thermal neutron flux is 1.0 × 10^{17} neutrons per m^{2} per second. A target contains 1.0 × 10^{24} nuclei of ^{235}U. Using a fission cross section of 585 barns, find the fission rate and thermal power.
5. The neutron separation energy of ^{236}U is 6.5 MeV and its fission barrier is 5.7 MeV; for ^{239}U the values are 4.8 MeV and 6.2 MeV. Explain, with numbers, why thermal neutrons fission ^{235}U but not ^{238}U, and estimate the minimum neutron kinetic energy needed for ^{238}U fission.
6. Fission fragments carry 168 MeV shared inversely with fragment mass. For fragments of A = 95 and A = 141, find each fragment kinetic energy, using equal and opposite momenta.

### Solutions

1. Scaling Example 1 by 10^{4}: about 8.2 × 10^{14} J, which is 8.2 × 10^{14}/3.6 × 10^{12} ≈ 228 GWh of heat. Coal gives 240 MJ = 2.4 × 10^{8} J. The ratio is about 3.4 × 10^{6}.
2. 95 + 138 + 3 = 236, matching the compound nucleus. Charges: 38 + 54 = 92, matching uranium. The fragments are strontium and xenon isotopes, both neutron-rich and therefore beta-unstable.
3. B/A alone does not decide the channel; the path matters. Splitting into iron plus a complement near A = 180 would require extreme asymmetry against a high barrier, and charge conservation forces one fragment to be very proton-rich or neutron-rich. The observed double-humped distribution near A = 95 and 140 reflects barrier heights and shell effects along the deformation path, not just final binding.
4. Rate = flux × nuclei × cross section = 10^{17} × 10^{24} × 585 × 10^{-28} = 5.85 × 10^{15} fissions per second. Power = 5.85 × 10^{15} × 3.2 × 10^{-11} ≈ 1.9 × 10^{5} W, about 190 kW.
5. Absorbing a thermal neutron excites ^{236}U to 6.5 MeV, above its 5.7 MeV barrier, so fission proceeds. For ^{239}U, 4.8 MeV is below the 6.2 MeV barrier by 1.4 MeV, so the neutron must supply of order 1 MeV of kinetic energy (slightly less in the centre-of-mass accounting), matching the observed fast-neutron threshold.
6. Equal momenta give energies inversely proportional to mass: E_{light}/E_{heavy} = 141/95 ≈ 1.48, with sum 168 MeV. Hence E_{heavy} = 168/2.48 ≈ 68 MeV and E_{light} ≈ 100 MeV. The lighter fragment flies faster and carries more energy.

## Essay prompts

1. The binding-energy-per-nucleon curve explains both fission and fusion. Sketch it in words, mark where each process sits, and explain why neither process can extract energy by moving nuclei away from the iron peak. What sets the peak position?
2. "Nuclear fuel is a million times more energy-dense than chemical fuel, so reactors should be tiny." Identify the true physics in this claim and the engineering reasons — heat removal, neutron economy, shielding, control — why power reactors are nevertheless large.
