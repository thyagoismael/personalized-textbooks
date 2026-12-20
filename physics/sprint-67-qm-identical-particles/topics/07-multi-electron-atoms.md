# Topic 7 — Multi-Electron Atoms and the Periodic Table

A printed periodic table hangs in classrooms across Brazil. Its shape looks arbitrary until you know the filling rules. Then every row length, every column of similar chemistry, every noble gas at the row end becomes arithmetic. The rules are three: exclusion limits occupancy, screening sets orbital energies, and electrons fill lowest energy first. This topic turns those rules into the table, with numbers.

## Orbitals and occupancy

In a multi-electron atom, each electron moves approximately in the average field of the nucleus plus all other electrons. This is the **central-field approximation**. Orbitals keep hydrogen-like labels: principal quantum number n = 1, 2, 3, ..., angular momentum l = 0, 1, 2, 3 labelled s, p, d, f, and magnetic quantum number m_l taking 2l + 1 values. Each orbital (n, l, m_l) holds two electrons, spin up and down, by exclusion. So subshell capacities are: s holds 2, p holds 6, d holds 10, f holds 14. In general, 2(2l + 1). A full shell n holds 2n^2 electrons: n = 1 holds 2, n = 2 holds 8, n = 3 holds 18, n = 4 holds 32. Those numbers, 2, 8, 18, 32, are latent in the table's structure.

Unlike hydrogen, orbital energy in multi-electron atoms depends on l as well as n. The reason is **penetration**. An s orbital has probability density near the nucleus and penetrates inner shells, feeling less screening and higher effective charge. A p orbital penetrates less, d still less, f least. So within one shell, energy rises with l: E(ns) < E(np) < E(nd) < E(nf). Penetration also causes crossover between shells: 4s fills before 3d, because 4s penetrates the argon core and drops below 3d in energy for potassium and calcium. The **Aufbau principle**, from the German for building up, says: fill orbitals in order of increasing energy, respecting exclusion and Hund's rule for degenerate orbitals. The standard order is:

1s, 2s, 2p, 3s, 3p, 4s, 3d, 4p, 5s, 4d, 5p, 6s, 4f, 5d, 6p, 7s, 5f, 6d, 7p

The (n + l) rule generates this order: fill by increasing n + l, and for equal n + l, lower n first. Check 4s: n + l = 4. 3d: n + l = 5. So 4s first. Correct. The rule is empirical, summarising screening calculations, with known exceptions such as chromium and copper where half-filled and filled d subshells gain exchange stability.

## Building the table

Hydrogen: 1s^1. Helium: 1s^2, shell closed, inert. Lithium, Z = 3: 1s^2 2s^1. The outer electron is screened by the 1s pair, sees effective charge near 1.3, and is weakly bound: ionisation energy 5.39 eV. Lithium is a reactive metal, eager to lose that electron and reach the helium configuration. Beryllium: 1s^2 2s^2. Boron through neon fill 2p: B 2p^1, C 2p^2 with parallel spins by Hund's rule, N 2p^3 half-filled, O 2p^4, F 2p^5, Ne 2p^6 closed shell, inert. Row length 8, matching 2s + 2p capacity 2 + 6.

Sodium repeats lithium's pattern one shell out: [Ne]3s^1, ionisation 5.14 eV, reactive metal. Magnesium [Ne]3s^2. Aluminium to argon fill 3p, ending at argon, inert. Potassium is [Ar]4s^1, not [Ar]3d^1, because 4s penetrates. Calcium [Ar]4s^2. Then scandium to zinc fill 3d, ten elements, the transition metals. Their chemistry is rich because 4s and 3d energies are close, and both participate in bonding. Gallium to krypton fill 4p. Row lengths run 2, 8, 8, 18, 18, 32, 32. Each length is a sum of subshell capacities in filling order. The table's shape is exclusion plus screening, drawn as a chart.

Ionisation energies show the pattern numerically. Across period 2: Li 5.39, Be 9.32, B 8.30, C 11.26, N 14.53, O 13.62, F 17.42, Ne 21.56 eV. General rise, because nuclear charge grows while electrons enter the same shell and screen imperfectly, so effective charge rises and binding strengthens. Dips at B and O have specific causes: boron's 2p electron is less penetrating than beryllium's 2s, easier to remove. Oxygen's fourth 2p electron must pair against Hund alignment, paying repulsion, easier to remove than nitrogen's half-filled arrangement. Details like these are where exchange and penetration stop being vocabulary and start predicting data.

## Effective charge estimates

**Slater's rules** estimate screening constants quickly. For an ns or np electron, each other electron in the same shell screens 0.35, each electron in shell n − 1 screens 0.85, each in lower shells screens 1.00. For sodium's 3s electron: same shell others 0, n − 1 shell (n = 2) has 8 electrons screening 0.85 each, lower shell 2 electrons screening 1.00 each. Total screening S = 8 × 0.85 + 2 × 1.00 = 8.80. Z_eff = 11 − 8.80 = 2.20. Hydrogen-like estimate of binding: 13.6 × Z_eff^2/n^2 = 13.6 × 4.84/9 = 7.3 eV, against measured 5.14 eV. Crude, correct order, right trend. For lithium 2s: S = 2 × 0.85 = 1.70, Z_eff = 3 − 1.70 = 1.30, binding estimate 13.6 × 1.69/4 = 5.7 eV against 5.39 eV measured. Surprisingly good. Slater rules are engineering approximation: fast, transparent, limited.

Atomic size follows the same logic. Across a period, rising Z_eff pulls the outer shell inward: atomic radii shrink from lithium, about 152 pm, to fluorine, about 64 pm, covalent radii. Down a group, a new shell adds size despite higher Z: lithium 152 pm, sodium 186 pm, potassium 227 pm. Chemistry's trends are screening arithmetic with measured constants.

> **Misconception:** "Electrons fill shells in order n = 1, then 2, then 3, completing each before starting the next." Wrong. Penetration reorders subshells: 4s fills before 3d, 6s before 4f. If shells filled strictly by n, potassium would be a transition-metal-like element and the table would have row lengths 2, 8, 18, 32 with no repeats. Observed rows 2, 8, 8, 18, 18 refute strict n ordering directly.

## Worked examples

**Example 1 — iron configuration.** Iron, Z = 26. Fill in Aufbau order: 1s^2 2s^2 2p^6 3s^2 3p^6 4s^2 3d^6. Count: 2 + 2 + 6 + 2 + 6 + 2 + 6 = 26. Correct. In shorthand, [Ar]4s^2 3d^6. The 3d subshell has 6 electrons in 5 orbitals: by Hund's rule, five spin-up first, then one pairs. Four unpaired electrons remain, giving iron atoms a large magnetic moment and setting up ferromagnetism through exchange, Topic 5. Iron ions Fe2+ lose the 4s electrons first, giving [Ar]3d^6, because once 3d is occupied it drops below 4s in energy. Filling order and removal order differ. Memorising without that distinction causes errors.

**Example 2 — Slater estimate for chlorine.** Chlorine, Z = 17, configuration [Ne]3s^2 3p^5. Estimate Z_eff for a 3p electron. Same shell (n = 3) other electrons: 6, screening 0.35 each, total 2.10. Shell n − 1 = 2: 8 electrons × 0.85 = 6.80. Lower: 2 × 1.00 = 2.00. S = 10.90. Z_eff = 17 − 10.90 = 6.10. Strong effective charge, tightly held outer electrons, high ionisation energy, measured 12.97 eV, and strong tendency to gain one electron to close the shell. Chlorine's reactivity as an oxidiser is visible in this number.

**Example 3 — row lengths.** Verify period 4 length. Filling order segment: 4s (2), 3d (10), 4p (6). Total 18 elements, potassium Z = 19 to krypton Z = 36. Count: 36 − 19 + 1 = 18. Correct. Period 6: 6s (2), 4f (14), 5d (10), 6p (6), total 32, caesium 55 to radon 86: 86 − 55 + 1 = 32. The long rows exist because f subshells, capacity 14, finally enter.

## Calculation exercises

1. Write full electron configurations for carbon (Z = 6), oxygen (Z = 8), and neon (Z = 10). State unpaired electron counts.
2. Write configurations for sodium (11), chlorine (17), and argon (18) in noble-gas shorthand.
3. Using the (n + l) rule, order these subshells by filling: 3d, 4s, 4p, 5s, 4d. Show n + l for each.
4. Compute subshell capacities for l = 0, 1, 2, 3 and shell capacities for n = 1, 2, 3, 4. Confirm 2n^2.
5. Slater estimate: Z_eff for lithium 2s electron and for potassium 4s electron ([Ar]4s^1; shells: n − 1 has 8 electrons, lower shells 10). Compare binding estimates 13.6 Z_eff^2/n^2 with measured ionisation, Li 5.39 eV, K 4.34 eV.
6. Period 5 runs from rubidium, Z = 37, to xenon, Z = 54. Confirm its length from subshell capacities in filling order.
7. Chromium, Z = 24, is [Ar]4s^1 3d^5, not [Ar]4s^2 3d^4. Count unpaired electrons in both arrangements and explain the exception using exchange.
8. Ionisation energies: Na 5.14 eV, Mg 7.65 eV, Al 5.99 eV. Explain the dip at aluminium using penetration.

## Essay prompts

1. Derive the periodic table's row lengths 2, 8, 8, 18, 18, 32 from exclusion, subshell capacities, and penetration ordering. Where would strict n-ordering put potassium, and what observation refutes it?
2. Noble gases are inert, alkali metals reactive, halogens eager to gain electrons. Explain all three from shell closure, screening, and ionisation or affinity energies, with numbers for one example of each.
3. Slater's rules are crude yet useful. State what they assume, test them on lithium and sodium, and describe a situation where you would not trust them for an engineering decision.

## Solutions

1. Carbon: 1s^2 2s^2 2p^2, two unpaired, parallel spins by Hund. Oxygen: 1s^2 2s^2 2p^4, two unpaired. Neon: 1s^2 2s^2 2p^6, zero unpaired, closed shell.
2. Sodium: [Ne]3s^1. Chlorine: [Ne]3s^2 3p^5. Argon: [Ne]3s^2 3p^6.
3. 4s: n + l = 4. 3d: 5. 4p: 5. 5s: 5. 4d: 6. Order by n + l, ties by lower n: 4s, 3d, 4p, 5s, 4d. Matches Aufbau order.
4. Capacities 2(2l + 1): s 2, p 6, d 10, f 14. Shells: n = 1: 2. n = 2: 2 + 6 = 8. n = 3: 2 + 6 + 10 = 18. n = 4: 2 + 6 + 10 + 14 = 32. Equals 2n^2 in each case.
5. Lithium: S = 2 × 0.85 = 1.70, Z_eff = 1.30, estimate 13.6 × 1.69/4 = 5.7 eV, measured 5.39. Potassium: S = 8 × 0.85 + 10 × 1.00 = 6.80 + 10.00 = 16.80, Z_eff = 19 − 16.80 = 2.20, estimate 13.6 × 4.84/16 = 4.1 eV, measured 4.34. Both within about 6 percent. Good for a hand rule.
6. Filling segment: 5s (2), 4d (10), 5p (6), total 18. Check: 54 − 37 + 1 = 18. Correct.
7. [Ar]4s^2 3d^4: 3d has 4 unpaired, 4s paired, total 4 unpaired. [Ar]4s^1 3d^5: 3d half-filled with 5 unpaired, 4s 1 unpaired, all parallel, total 6 unpaired. Extra exchange stabilisation from maximum parallel spins outweighs the small 4s-3d energy gap. Hund physics again.
8. Magnesium removes a 3s electron, penetrating, relatively tightly bound. Aluminium removes a 3p electron, less penetrating, more screened, higher in energy despite higher Z. Penetration beats nuclear charge for this step, so ionisation dips.

## Summary

Multi-electron atoms fill orbitals under three constraints: exclusion caps subshells at 2, 6, 10, 14 for s, p, d, f; screening and penetration order orbital energies, summarised by the Aufbau and (n + l) rules; Hund's rule maximises spin in degenerate orbitals through exchange. Row lengths 2, 8, 8, 18, 18, 32, noble-gas inertness, alkali reactivity, and ionisation trends all follow. Slater's rules estimate effective charge well enough for trends: lithium Z_eff = 1.30, sodium 2.20, chlorine 3p electron 6.10. The periodic table is applied exchange symmetry.

**What you can now do:** write electron configurations, predict unpaired counts and magnetic character, estimate Z_eff and ionisation trends, and explain table structure and its main exceptions from first principles.

Forward link: Topic 8 leaves single atoms for bulk matter, where fermion filling and boson condensation become metals, superconductors, superfluids, and stars.
