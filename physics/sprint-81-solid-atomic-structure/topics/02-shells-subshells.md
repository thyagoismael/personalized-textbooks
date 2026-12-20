# Topic 2 — Electron Shells, Subshells, and the Aufbau Principle

Write down the electron configuration of iron — 1s²2s²2p⁶3s²3p⁶4s²3d⁶ — and you have compressed a great deal of physics into one line: quantum numbers, the Pauli exclusion principle, screening, and the competition between subshells. This topic builds that notation from scratch. The reward is that the periodic table stops being a chart to memorise and becomes a direct printout of how orbitals fill.

## Quantum numbers and capacities

In the central-field model each orbital carries three quantum numbers. The principal quantum number n = 1, 2, 3, … sets the rough size and energy scale. The orbital angular momentum quantum number l takes values 0, 1, …, n − 1, labelled s, p, d, f, g for l = 0, 1, 2, 3, 4. The magnetic quantum number m runs from −l to +l in integer steps, giving 2l + 1 distinct spatial orbitals per subshell: one s orbital, three p orbitals, five d, seven f. Finally each electron has spin, with two possible projections, m(s) = ±1/2.

The **Pauli exclusion principle** states that no two electrons in an atom share all four quantum numbers. Equivalently, each spatial orbital holds at most two electrons, and if it holds two their spins must be opposite — a **spin pair**. A subshell with angular momentum l therefore holds at most 2(2l + 1) electrons: s holds 2, p holds 6, d holds 10, f holds 14. A full shell n, summing over l = 0 to n − 1, holds 2n² electrons: 2, 8, 18, 32 for n = 1, 2, 3, 4. These capacities — 2, 6, 10, 14 — are the widths of the blocks of the periodic table, as Topic 3 will show.

Notation: a subshell is written nl with a superscript count, so 3d⁶ means six electrons in the n = 3, l = 2 subshell. A filled inner core is often abbreviated by the preceding noble gas: iron is [Ar]4s²3d⁶, since argon (Z = 18) accounts for 1s²2s²2p⁶3s²3p⁶.

## The Aufbau principle and the Madelung rule

The **Aufbau principle** (German for "building up") says: construct the ground-state configuration by adding electrons one at a time to the lowest-energy available orbital, respecting Pauli. The subtlety is the energy ordering of subshells in a many-electron atom. Because of penetration (Topic 1), s subshells drop below d subshells of lower n: 4s fills before 3d, 5s before 4d, 6s before 4f and 5d. The empirical summary is the **Madelung rule** (also called the n + l rule): subshells fill in order of increasing n + l, and for equal n + l, lower n first. This generates the sequence

$$ 1s, 2s, 2p, 3s, 3p, 4s, 3d, 4p, 5s, 4d, 5p, 6s, 4f, 5d, 6p, 7s, 5f, 6d, 7p $$

Check a few: 4s has n + l = 4, 3d has 5, so 4s first. 4f and 5d and 6p all have n + l = 7; lowest n first gives 4f, then 5d, then 6p — but 6s (n + l = 6) precedes all of them. The rule is empirical, a summary of how screening shifts energies, not a law of nature. Orbital energies also change as electrons are added: once 3d starts filling, its energy drops below 4s, which is why transition-metal atoms ionise by losing 4s electrons first even though 4s filled first. Filling order and removal order are not mirror images, because the atom reorganises as charge changes.

## Hund's rules

Within a partly filled subshell, how are electrons distributed among its orbitals and spins? **Hund's first rule**: the ground state maximises the total spin S — electrons occupy separate orbitals with parallel spins before pairing up. Two effects cooperate. Parallel-spin electrons are kept apart by antisymmetry (exchange), reducing repulsion; and electrons in different orbitals are on average farther apart than two in the same orbital. Pairing costs energy, so it is deferred. Carbon (1s²2s²2p²) therefore has its two 2p electrons in different p orbitals with parallel spins, not paired in one. Nitrogen (2p³) has three parallel spins, one per orbital — a half-filled subshell. Oxygen (2p⁴) must pair one orbital, leaving two unpaired electrons; this is why molecular oxygen, by related reasoning, is paramagnetic, a famous success of molecular orbital theory.

Hund's second and third rules concern total orbital angular momentum L and total angular momentum J, and matter for spectroscopy (Topic 5). For configurations, the first rule is the workhorse: maximise unpaired parallel spins within a degenerate subshell.

## Exceptions: chromium, copper, and friends

The Madelung sequence predicts chromium (Z = 24) as [Ar]4s²3d⁴, but the actual ground state is [Ar]4s¹3d⁵. Copper (Z = 29) is [Ar]4s¹3d¹⁰, not 4s²3d⁹. In both cases an electron moves from 4s to 3d to reach a half-filled (d⁵) or filled (d¹⁰) subshell. The energy difference between 4s and 3d is small, and the exchange stabilisation of maximum parallel spins (for d⁵, five parallel spins) or the symmetry of a filled subshell tips the balance. Similar exceptions occur for niobium, molybdenum, palladium ([Kr]4d¹⁰, with no 5s electron at all), silver, and gold. These are not failures of quantum mechanics — full calculations get them right — but reminders that the n + l rule is a mnemonic for near-degenerate levels, and near-degeneracy means details decide.

A related caution: configurations describe the dominant arrangement, not an exact state. The true ground state is a superposition of configurations with the same symmetry, usually dominated by one. For most elements the label is an excellent summary; for some transition metals two configurations compete closely.

## Valence electrons

The electrons that matter for chemistry are the **valence electrons**: those in the outermost, partly filled subshells, loosely bound and spatially extended. Core electrons in filled inner shells are tightly bound and chemically inert, which is why noble-gas cores can be treated as frozen units. For main-group elements, valence electrons are those with the highest n: sodium [Ne]3s¹ has one, chlorine [Ne]3s²3p⁵ has seven. For transition metals, both the ns and (n − 1)d electrons are chemically active, since their energies are close: iron's 4s²3d⁶ gives it access to oxidation states +2 and +3 readily. Counting valence electrons is counting the atom's chemical handles, and elements with the same count in the same arrangement behave similarly — the deep reason for groups in the periodic table.

> **Misconception:** The Aufbau order is the energy order of orbitals in the finished atom, so 4s electrons, filled before 3d, must be more tightly bound and removed last. In reality orbital energies shift as electrons are added and removed. In neutral iron the 3d level lies below 4s, and Fe²⁺ is [Ar]3d⁶: both 4s electrons leave first. Filling order describes a construction recipe for neutral atoms, not a fixed ladder inside every ion.

## Worked examples

**Example 1 — Building potassium and calcium.** Argon ends at 3p⁶ (Z = 18). The next subshell by n + l is 4s (n + l = 4) before 3d (n + l = 5). Potassium (Z = 19) is [Ar]4s¹; calcium (Z = 20) is [Ar]4s². Only at scandium (Z = 21) does 3d begin: [Ar]4s²3d¹. This is why potassium resembles sodium ([Ne]3s¹) chemically — one s valence electron — rather than starting a d-block at Z = 19.

**Example 2 — Unpaired electrons in iron and Fe³⁺.** Iron is [Ar]4s²3d⁶. The five 3d orbitals first take five parallel-spin electrons (Hund), and the sixth pairs up, leaving 4 unpaired electrons. Fe³⁺ loses the two 4s electrons and one 3d electron, giving [Ar]3d⁵: five parallel spins, 5 unpaired electrons, a half-filled subshell. The stability of this arrangement helps explain why Fe³⁺ is so common. Magnetic measurements confirm the unpaired counts through the paramagnetic moment, roughly √(N(N + 2)) Bohr magnetons for N unpaired electrons: about 4.90 for iron's d⁶ arrangement in ionic compounds and 5.92 for d⁵.

**Example 3 — Capacities and period lengths.** Period 4 of the table runs from potassium (Z = 19) to krypton (Z = 36): 18 elements. The filling sequence over this range is 4s (2 electrons), 3d (10), 4p (6), totalling 2 + 10 + 6 = 18. Period 6 runs from caesium (Z = 55) to radon (Z = 86): 32 elements, from 6s (2) + 4f (14) + 5d (10) + 6p (6) = 32. The period lengths 2, 8, 8, 18, 18, 32, 32 are just subshell capacities read in Madelung order.

## Exercises

1. Write ground-state configurations (noble-gas shorthand) for sulfur (Z = 16), bromine (Z = 35), and strontium (Z = 38). State the number of valence electrons in each.
2. How many electrons can the n = 4 shell hold in total? List its subshells with capacities, and explain why period 4 nevertheless contains only 18 elements.
3. Apply Hund's first rule to manganese (Z = 25) and to Mn²⁺. How many unpaired electrons does each have?
4. Predict configurations for chromium (Z = 24) and copper (Z = 29) from the Madelung rule, then state the actual configurations and the reason for the difference.
5. An atom has configuration [Kr]5s²4d¹⁰5p². Identify the element, its group, and its number of valence electrons.
6. The 4s subshell fills before 3d, yet Fe²⁺ is [Ar]3d⁶ rather than [Ar]4s²3d⁴. Explain the apparent contradiction in terms of changing orbital energies.

### Solutions

1. Sulfur: [Ne]3s²3p⁴, 6 valence electrons. Bromine: [Ar]4s²3d¹⁰4p⁵, 7 valence electrons (4s and 4p). Strontium: [Kr]5s², 2 valence electrons.
2. The n = 4 shell holds 2n² = 32 electrons: 4s (2), 4p (6), 4d (10), 4f (14). Period 4 contains 18 elements because filling follows n + l, not n alone: 4d and 4f fill in later periods (5 and 6 respectively), while 3d fills during period 4.
3. Manganese is [Ar]4s²3d⁵: five parallel 3d spins, 5 unpaired electrons. Mn²⁺ loses both 4s electrons, giving [Ar]3d⁵, still 5 unpaired. The half-filled d subshell is retained in both.
4. Madelung predicts Cr as [Ar]4s²3d⁴ and Cu as [Ar]4s²3d⁹. Actually Cr is [Ar]4s¹3d⁵ and Cu is [Ar]4s¹3d¹⁰. The 4s–3d gap is small, and exchange stabilisation of the half-filled d⁵ (maximum parallel spins) or filled d¹⁰ subshell outweighs the cost of promoting a 4s electron.
5. Counting electrons: 36 + 2 + 10 + 2 = 50, so the element is tin (Sn). Valence electrons are 5s²5p², four in total, placing it in group 14.
6. Orbital energies depend on occupation and charge. In the neutral atom being built, 4s lies below empty 3d, so it fills first. Once 3d is occupied it contracts and drops in energy; in the ion, with less screening, 3d lies well below 4s, so the spatially outer, higher-energy 4s electrons are removed first. There is no fixed ladder independent of the atom's state.

## Essay prompts

1. The Madelung rule is empirical, has exceptions, and yet organises the whole periodic table. Discuss what physical mechanism it summarises, why exceptions cluster where they do, and what it would take for the rule to be replaced by something exact.
2. Hund's first rule is often stated as "electrons prefer to be unpaired." Give the actual physical reasons — exchange and spatial separation — and assess how far the slogan can be trusted, using oxygen's configuration and one transition-metal ion as evidence.
