# Topic 3 — Molecular Orbitals

Liquid oxygen is attracted to a magnet. Pour it between the poles of a strong magnet and it clings there, defying gravity, because each O₂ molecule carries a net electron spin — it is paramagnetic, with two unpaired electrons. Yet the Lewis structure O=O, with every electron paired in a double bond, predicts diamagnetism. This was a famous failure of the simple sharing picture, and its resolution is the molecular orbital (MO) theory: electrons belong to the molecule as a whole, occupying orbitals spread over all the nuclei, and bonding is the net result of filling bonding orbitals lower in energy than the atomic orbitals they came from, while keeping antibonding orbitals as empty as possible. MO theory also explains why He₂ does not exist, why O₂⁺ is more strongly bound than O₂, and it is the direct ancestor of the band theory of solids.

## LCAO: building molecular orbitals

The standard construction is **LCAO**, linear combination of atomic orbitals. Take two identical atomic orbitals, φ_A and φ_B, on neighbouring atoms. They combine in two ways. The in-phase combination, ψ_bonding ∝ φ_A + φ_B, piles electron density between the nuclei, where it is attracted to both; its energy lies below the atomic orbital energy. The out-of-phase combination, ψ_antibonding ∝ φ_A − φ_B, has a node — a surface of zero density — between the nuclei, excludes density from the bonding region, and lies above the atomic energy, typically by more than the bonding orbital lies below. Each MO holds two electrons of opposite spin, by the Pauli principle, and electrons fill the lowest available MOs first.

The hydrogen molecular ion H₂⁺, with a single electron, is the cleanest case and is soluble almost exactly. The electron occupies the bonding combination of two 1s orbitals; the result is a bound molecule with bond length 106 pm and dissociation energy 2.65 eV. One electron, shared between two protons, is enough to bond — no pair is required, contrary to the Lewis picture. Add a second electron (H₂) and it pairs in the same bonding orbital: the bond shortens to 74 pm and strengthens to 4.48 eV. Add a third (HeH, or H₂⁻) and it must enter the antibonding orbital, cancelling much of the gain. Add a fourth (He₂) and bonding and antibonding are both full: net bond order zero, no molecule. The **bond order** in MO theory is

$$ bond order = (N_bonding − N_antibonding)/2 $$

counting electrons. H₂⁺ has order 1/2, H₂ order 1, He₂ order 0. Because the antibonding level rises more than the bonding level falls, a full pair of both is net repulsive at chemical distances — which is why closed shells repel and matter takes up space.

## σ and π molecular orbitals; the second row

Atomic p orbitals combine head-on into σ and σ* (antibonding, starred) MOs, and side-by-side into π and π* MOs. For second-row diatomics the valence MOs from 2s and 2p orbitals fill in an order that changes across the row because 2s–2p mixing pushes the σ orbital from 2p_z up in energy for the lighter elements. For B₂, C₂, and N₂ the order places the two π orbitals below that σ orbital; for O₂ and F₂ the σ comes first. The consequences are observable: B₂ is paramagnetic with two unpaired electrons in separate π orbitals (Hund's rule), C₂ has bond order 2 with all electrons paired, and N₂ has bond order 3, all paired, with the short, strong bond (110 pm, 945 kJ/mol) already met.

Oxygen is the showcase. O₂ has 12 valence electrons. Filling the MOs gives, in shorthand, (σ_2s)²(σ*_2s)²(σ_2p)²(π_2p)⁴(π*_2p)², where the last two electrons enter the two degenerate π* orbitals singly, with parallel spins, by Hund's rule. Bond order = (8 − 4)/2 = 2, matching the double bond, but the two unpaired electrons make O₂ a triplet, paramagnetic — exactly as the liquid-oxygen experiment shows. Remove one π* electron to make O₂⁺: bond order rises to 2.5, the bond shortens from 121 pm to about 112 pm, and the bond strengthens. Add electrons instead: superoxide O₂⁻ has order 1.5, peroxide O₂²⁻ order 1 with a long 149 pm bond. Ionization strengthening a bond is impossible in the Lewis picture and routine in MO theory whenever the electron leaves an antibonding orbital.

## Heteronuclear molecules, polarity, and frontier orbitals

When the two atoms differ, the bonding MO is weighted toward the more electronegative atom (whose atomic orbitals lie lower) and the antibonding MO toward the less electronegative. In HF the bonding orbitals are mostly fluorine in character; in CO, isoelectronic with N₂ and bond order 3, the highest occupied MO is concentrated on carbon, which is why CO binds to metals and to haem iron through carbon, not oxygen — a fact with lethal consequences, since CO outcompetes O₂ for haemoglobin by a factor of about 240.

Two orbitals dominate reactivity: the **HOMO**, highest occupied molecular orbital, and the **LUMO**, lowest unoccupied. Their energy gap sets the lowest electronic excitation, hence colour and photochemistry; a gap of 2–3 eV absorbs visible light. Donor–acceptor chemistry is HOMO of one molecule overlapping LUMO of another. In extended systems the MOs multiply into bands: N atoms give N levels per atomic orbital, spaced so closely in a solid that they form a continuous band, filled up to the Fermi level. Metals, semiconductors, and insulators are MO theory with N of order 10²³ — the subject of the sprints that follow this one.

> **Misconception:** Antibonding orbitals are just "the opposite" of bonding orbitals, equal and opposite in energy, and electrons in them simply fail to bond. In fact the antibonding level is destabilized more than the bonding level is stabilized, because the node forces higher kinetic energy and the density is pushed onto the nuclei where repulsion is stronger. That asymmetry is why He₂ is repulsive, why closed-shell atoms have a definite size, and why adding electrons beyond a full bonding shell weakens bonds so effectively. A second error is to picture MO electrons as smeared glue with no structure: MOs have nodes, symmetry, and directionality, and it is exactly that structure that spectroscopy and reactivity read.

## Worked examples

**Example 1 — Bond orders across the oxygen family.** O₂: 8 bonding, 4 antibonding valence electrons, order (8−4)/2 = 2, length 121 pm, dissociation 498 kJ/mol. O₂⁺: one fewer antibonding electron, order 2.5, length about 112 pm. O₂⁻: one more, order 1.5, length about 128 pm. O₂²⁻ (peroxide): order 1, length 149 pm. Each step of 0.5 in bond order changes the length by roughly 10–20 pm, monotonically: bond order is a quantitative predictor, not just a label.

**Example 2 — Why He₂⁺ exists but He₂ does not.** He₂⁺ has three electrons total: two in the bonding σ_1s orbital, one in σ*_1s. Bond order = (2−1)/2 = 0.5, so it is bound, with dissociation energy about 2.5 eV and bond length about 108 pm — comparable to H₂⁺, as expected for a one-net-electron bond. He₂ adds a fourth electron, filling σ*_1s: order 0, unbound except for van der Waals attraction of order 0.001 eV. In mass spectrometers and helium plasmas He₂⁺ is routine; neutral He₂ is essentially nonexistent.

**Example 3 — HOMO–LUMO gap and colour.** A molecule absorbing at 500 nm (green) has an electronic gap E = hc/λ = 1240 eV·nm/500 nm ≈ 2.48 eV, and appears reddish-purple, the complementary colour. Widening the gap to 4 eV moves absorption to 310 nm, in the ultraviolet, and the material looks colourless — as with diamond (gap 5.5 eV) or table salt. Narrowing it toward 1 eV gives infrared absorption and, in a solid, a semiconductor. Conjugated π systems shrink the gap as they lengthen, which is why long polyenes and dyes are coloured while isolated double bonds absorb only in the ultraviolet.

## Exercises

1. Give MO bond orders and predict relative bond lengths for H₂⁺, H₂, and H₂⁻ (the last has 3 electrons). Which is most strongly bound?
2. NO has 11 valence electrons, one more than N₂. Predict its bond order, magnetism, and whether NO⁺ has a shorter or longer bond than NO.
3. F₂ has 14 valence electrons. Write the valence MO filling, find the bond order, and explain why F₂ is nevertheless a weak bond (159 kJ/mol).
4. B₂ is paramagnetic and C₂ diamagnetic. Using the light-element MO order (π below σ_2p), show how the fillings produce this.
5. A dye absorbs maximally at 620 nm. Compute the HOMO–LUMO gap in eV and kJ/mol. What colour does it appear?
6. CO and N₂ are isoelectronic with bond order 3, yet CO is far more reactive toward metals. Explain using orbital composition rather than bond order.

### Solutions

1. H₂⁺: (2 bonding electrons counting one: N_b = 1, N_a = 0) order 0.5. H₂: order 1. H₂⁻: N_b = 2, N_a = 1, order 0.5. H₂ is shortest (74 pm) and strongest (4.48 eV); H₂⁺ is 106 pm and 2.65 eV; H₂⁻ is weakly bound at best, since the antibonding electron cancels half the bonding and electron repulsion is large.
2. NO: the eleventh valence electron enters a π* orbital, so bond order = 2.5 and the molecule has one unpaired electron — paramagnetic. Removing it to form NO⁺ raises the order to 3, so NO⁺ has a shorter, stronger bond (about 106 pm versus 115 pm for NO).
3. Filling: (σ_2s)²(σ*_2s)²(σ_2p)²(π_2p)⁴(π*_2p)⁴. Bonding electrons 8, antibonding 6, order = 1. The bond is weak because four π* electrons nearly cancel the π bonding, leaving effectively a σ bond between two small atoms whose lone pairs repel strongly at 142 pm.
4. B₂ has 6 valence electrons: (σ_2s)²(σ*_2s)²(π_2p)², the last two in separate degenerate π orbitals with parallel spins — paramagnetic, order 1. C₂ has 8: (σ_2s)²(σ*_2s)²(π_2p)⁴, all paired — diamagnetic, order 2. The π-below-σ order is essential; with the O₂ order both predictions would differ.
5. E = 1240/620 = 2.00 eV per photon, or 2.00 × 96.5 = 193 kJ/mol. Absorbing orange-red light, it appears blue-green (cyan), the complementary colour.
6. Bond order counts net bonding but not where the frontier orbitals sit. In CO the HOMO is a lone-pair-like orbital concentrated on carbon, high in energy and well directed to donate into empty metal orbitals, while π* LUMOs accept back-donation. N₂'s HOMO is lower and symmetric, a poor donor. Reactivity is frontier-orbital geography, not just bond strength.

## Essay prompts

1. Liquid oxygen clinging to a magnet refuted the Lewis structure of O₂. Reconstruct the MO filling of O₂, show where the unpaired electrons sit, and discuss what this episode teaches about the status of simple bonding models.
2. From H₂⁺ to a metal: explain how molecular orbitals become bands as N grows, what determines whether the resulting solid is a metal, semiconductor, or insulator, and why bond order per atom saturates rather than growing without limit.
