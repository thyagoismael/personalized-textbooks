# Topic 3 — Binding Energy and Mass Defect

Weigh a helium-4 atom precisely and you get 4.002603 u. Now weigh its ingredients separately: two hydrogen atoms (2 × 1.007825 u) and two neutrons (2 × 1.008665 u) total 4.032980 u. The assembled atom is lighter than its parts by 0.030377 u — about 0.75 percent of its mass has vanished. It has not vanished, of course: it was carried away as energy when the nucleus formed, exactly as E = mc² requires. This mass difference, the **mass defect**, is the key to nuclear energy, nuclear stability, and the origin of the elements. If you understand one curve in nuclear physics, it is the binding energy per nucleon plotted against A.

## Binding energy defined

The **binding energy** B of a nucleus is the energy required to disassemble it completely into free protons and neutrons — equivalently, the energy released when those nucleons assemble into the nucleus. Using atomic masses so that electron masses cancel (Z hydrogen atoms supply Z protons and Z electrons, matching the Z electrons of the product atom):

$$ B = [Z m(¹H) + N m_n − m(\text{atom})] c² $$

with masses in u and c² converting at 931.49 MeV per u. For helium-4: B = 0.030377 u × 931.49 MeV/u = 28.30 MeV. To tear a helium nucleus apart you must supply 28.3 MeV; conversely, forming one from free nucleons releases 28.3 MeV.

Scale matters. Chemical binding energies are a few electronvolts per atom. Nuclear binding energies are millions of electronvolts per nucleon — roughly a million times larger. That factor of a million is why nuclear reactions release a million times more energy per atom than chemical ones, and why a kilogram of nuclear fuel rivals millions of kilograms of coal.

## Binding energy per nucleon

Total binding energy grows with A, so to compare stability across nuclei we divide by A. The **binding energy per nucleon**, B/A, tells us how tightly bound the average nucleon is:

- Deuterium (H-2): B = 2.22 MeV, B/A = 1.11 MeV — barely bound.
- Helium-4: B/A = 7.07 MeV — remarkably tight for so light a nucleus.
- Carbon-12: B = 92.16 MeV, B/A = 7.68 MeV.
- Oxygen-16: B = 127.6 MeV, B/A = 7.98 MeV.
- Iron-56: B = 492.3 MeV, B/A = 8.79 MeV.
- Lead-208: B = 1636 MeV, B/A = 7.87 MeV.
- Uranium-235: B = 1783.9 MeV, B/A = 7.59 MeV.

Plotted against A, B/A rises steeply from hydrogen, jumps at helium-4, climbs to a broad maximum of about 8.8 MeV near A ≈ 56–62, then declines slowly to about 7.6 MeV at uranium. The peak is at nickel-62 (B/A = 8.795 MeV), with iron-58 and iron-56 close behind; iron's fame as the endpoint comes from stellar physics, where iron-56 is the main product. The shape of this curve is the whole story of nuclear energetics:

**Fusion** of light nuclei moves them up the curve toward the peak, releasing energy. Fusing four protons into helium-4 (the net of the Sun's proton–proton chain, with two protons converting to neutrons) releases 26.7 MeV. **Fission** of a heavy nucleus into two medium fragments also moves up the curve: splitting uranium-235 (B/A = 7.59) into fragments near A ≈ 117 (B/A ≈ 8.5) gains roughly 0.9 MeV per nucleon × 235 nucleons ≈ 200 MeV per fission, the observed value. Nuclei near the peak can gain energy neither way: iron is nuclear ash, the end of the line for energy-producing reactions in stars.

Note the asymmetry: the curve is steep on the light side and shallow on the heavy side. Fusing hydrogen to helium gains about 6–7 MeV per nucleon; fissioning uranium gains under 1 MeV per nucleon. Per unit mass, fusion is several times more energetic than fission, which is why hydrogen bombs outclass fission bombs and why stars burn hydrogen for billions of years.

## Why the curve has this shape

Two competing effects shape B/A, and Topic 5 will quantify them. The strong force attracts neighboring nucleons; interior nucleons, surrounded by neighbors, are bound most tightly, while surface nucleons have fewer neighbors and are bound less. In a light nucleus most nucleons are on the surface, so B/A is small; as A grows the surface fraction shrinks and B/A rises toward the bulk value near 8.8 MeV. Working the other way, proton–proton Coulomb repulsion grows roughly as Z²/A^(1/3) and eventually overwhelms the surface gain: for heavy nuclei each added proton repels all the others, dragging B/A down. The peak near iron is where the two trends balance. Beyond lead, Coulomb repulsion makes nuclei so fragile that alpha decay and spontaneous fission become energetically favorable even though the nuclei remain bound overall.

## Mass defect and precision mass measurement

Mass defects are small fractions — under 1 percent — yet modern mass spectrometers measure atomic masses to one part in 10⁹ or better, so binding energies are known to kiloelectronvolt precision for thousands of nuclides. These mass tables are among the most valuable datasets in physics: from masses alone one can compute the energy of any proposed reaction, predict which decays are allowed, and test models of nuclear structure. A reaction releases energy (is **exothermic**, Q > 0) exactly when the total mass of the products is less than the total mass of the reactants:

$$ Q = (m_\text{initial} − m_\text{final}) c² $$

If Q < 0 the reaction needs energy input and cannot proceed spontaneously. Almost every question of the form "can this nucleus decay this way?" reduces to comparing masses in a table.

One caution: binding energy is defined relative to free nucleons, but stability against a particular decay depends on mass differences between specific nuclei, not on B/A alone. A nucleus can have high B/A yet still decay if a neighboring nucleus is bound even more tightly. Carbon-14 (B/A = 7.52 MeV) decays to nitrogen-14 (B/A = 7.48 MeV) — wait, that seems backwards. The resolution is that decay converts a neutron into a proton, and the neutron is heavier than the proton by 1.29 MeV/c²; total mass, not B/A alone, decides. Topic 7 returns to this bookkeeping, which is where most student errors live.

> **Misconception:** Mass is "converted into energy" in nuclear reactions as if mass disappears and energy appears from nowhere, or, conversely, that binding energy is a kind of glue added to the nucleus. The correct picture: a bound system has less total energy than its separated parts, and by E = mc² less energy means less mass. The mass defect is not missing matter; it is the negative potential energy of the bound state, counted in the mass. Energy and mass are conserved together, always.

## Worked examples

**Example 1.** Compute B and B/A for carbon-12 from atomic masses: m(¹H) = 1.007825 u, m_n = 1.008665 u, m(¹²C) = 12.000000 u.
Ingredients: 6 × 1.007825 + 6 × 1.008665 = 6.046950 + 6.051990 = 12.098940 u. Defect: 0.098940 u. B = 0.098940 × 931.49 = 92.16 MeV; B/A = 7.68 MeV.

**Example 2.** Estimate the energy released when two deuterium nuclei fuse to form helium-4 (ignoring the detailed reaction path). B(deuteron) = 2.22 MeV each; B(He-4) = 28.30 MeV.
Energy released = final binding − initial binding = 28.30 − 2 × 2.22 = 23.86 MeV. (In practice D + D usually gives He-3 + n or H-3 + p, releasing 3.27 or 4.03 MeV; direct D + D → He-4 + gamma is rare. The binding-energy arithmetic gives the energy if that channel occurred.)

**Example 3.** How much mass is converted to energy when 1.00 kg of uranium-235 fissions completely, releasing 200 MeV per fission?
Number of nuclei: 1.00 kg/(235 × 1.66054 × 10⁻²⁷ kg) = 2.56 × 10²⁴. Energy: 2.56 × 10²⁴ × 200 MeV × 1.602 × 10⁻¹³ J/MeV = 8.2 × 10¹³ J. Mass equivalent: E/c² = 8.2 × 10¹³/(9.00 × 10¹⁶) = 9.1 × 10⁻⁴ kg, about 0.9 g of the original kilogram. The other 999.1 g remains as fission products and neutrons.

## Exercises

1. Compute B and B/A for oxygen-16: atomic mass 15.994915 u.
2. Compute B/A for lead-208: atomic mass 207.976652 u. Compare with iron-56 (8.79 MeV) and explain the difference qualitatively.
3. The atomic mass of H-3 (tritium) is 3.016049 u and of He-3 is 3.016029 u. Tritium decays to He-3 by beta decay. Compute Q in MeV. (Atomic masses: the emitted electron is accounted for because the daughter atom has one more electron.)
4. Estimate the energy released per fission of U-238 into two equal A = 119 fragments with B/A = 8.50 MeV, given B/A(U-238) = 7.57 MeV. Why does this not mean U-238 fissions readily?
5. Fusing 1.00 kg of deuterium completely into helium-4 (via the idealized channel of Example 2) releases how much energy? Compare with 1.00 kg of U-235 fission (8.2 × 10¹³ J) and with burning 1.00 kg of coal (≈ 3 × 10⁷ J).
6. A nucleus has B/A = 8.00 MeV at A = 100. A neighboring isobar has B/A = 8.01 MeV. Roughly how much energy is released if the first transforms into the second at fixed A, ignoring nucleon mass differences? Why is the ignoring dangerous?

### Solutions

1. Ingredients: 8 × 1.007825 + 8 × 1.008665 = 8.062600 + 8.069320 = 16.131920 u. Defect = 16.131920 − 15.994915 = 0.137005 u. B = 127.6 MeV; B/A = 7.98 MeV.
2. Ingredients: 82 × 1.007825 + 126 × 1.008665 = 82.64165 + 127.09179 = 209.73344 u. Defect = 209.73344 − 207.976652 = 1.75679 u. B = 1636 MeV; B/A = 7.87 MeV. Lead's nucleons are less tightly bound on average because Coulomb repulsion among 82 protons subtracts energy, an effect growing faster than A.
3. Q = (3.016049 − 3.016029) u × 931.49 MeV/u = 0.000020 × 931.49 = 0.0186 MeV = 18.6 keV. Small, which is why tritium's half-life is a leisurely 12.3 years.
4. Gain per nucleon = 8.50 − 7.57 = 0.93 MeV; total ≈ 0.93 × 238 ≈ 221 MeV. Energetically favorable, but the nucleus must pass through highly deformed shapes of higher energy (the fission barrier, Topic 5) to get there; at ordinary temperatures it essentially never does. Energy release says nothing about rate.
5. Deuterons in 1 kg: 1.00/(2.014 × 1.66054 × 10⁻²⁷) = 2.99 × 10²⁶, forming 1.495 × 10²⁶ helium nuclei. Energy = 1.495 × 10²⁶ × 23.86 MeV × 1.602 × 10⁻¹³ J/MeV = 5.7 × 10¹⁴ J, about 7 times fission per kilogram and about 2 × 10⁷ times coal.
6. ΔB ≈ 100 × 0.01 = 1.0 MeV. Dangerous because transforming at fixed A converts neutrons to protons or vice versa, and the neutron–proton mass difference (1.29 MeV/c²) is comparable to the binding difference; total atomic masses must be compared, as in Exercise 3.

## Essay prompts

1. The binding-energy-per-nucleon curve explains both fusion and fission as moves toward the iron peak. Discuss why stars nevertheless stop at iron, why elements heavier than iron require supernovae or neutron-star mergers, and what the shallowness of the curve beyond iron implies for fission energy per unit mass.
2. "Mass defect" language can mislead. Explain carefully, using helium-4, where the "missing" mass went, why a bound system weighs less, and how this is consistent with conservation laws rather than an exception to them.
