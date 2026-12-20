# Topic 7 — Nuclear Stability and the Valley of Stability

Of the thousands of possible combinations of protons and neutrons, only about 280 are stable. The rest transform — by beta decay, alpha decay, fission, or direct particle emission — toward that stable set. This topic maps where stability lies and why: the **valley of stability** in the (Z, N) plane, the competition between Coulomb repulsion and asymmetry energy that bends the valley, the pairing zigzag, and the boundaries (drip lines) beyond which nuclei cannot hold their nucleons at all. Decay mechanisms themselves belong to the next sprint; here the question is the energy landscape that makes decay necessary or impossible.

## The shape of the valley

Plot neutron number N against proton number Z for all stable nuclei. For light nuclei the points hug the line N = Z: He-4, C-12, O-16, Ca-40 all have equal numbers. As Z grows the valley bends toward neutron excess: Fe-56 has N/Z = 30/26 = 1.15; Sn-120 has 70/50 = 1.40; Pb-208 has 126/82 = 1.54. No stable nucleus has N < Z except H-1 (and He-3, with N = 1, Z = 2, a special light case). The valley ends at lead: every nucleus with Z > 82 is radioactive, however favorable its N/Z ratio.

The bend is the compromise derived in Topic 5. Asymmetry energy, a_a(N−Z)²/A, penalizes imbalance and pulls toward N = Z. Coulomb energy, a_cZ(Z−1)/A^(1/3), penalizes protons and pulls toward neutron excess, with a strength growing as A^(2/3). Minimizing total mass at fixed A gave the valley floor:

$$ Z_\text{stable} ≈ A / (2 + 0.0154 A^(2/3)) $$

At A = 16 this gives Z = 7.7 (oxygen, Z = 8, is stable); at A = 208, Z = 82 (lead). The formula captures the bend with no adjustable input beyond the mass-formula coefficients.

## Beta stability: parabolas at fixed A

Fix A and vary Z: isobars form a sequence connected by beta decay, in which a neutron converts to a proton (β⁻ decay, Z increases by 1) or a proton converts to a neutron (β⁺ decay or electron capture, Z decreases by 1), at constant A. Atomic mass as a function of Z at fixed A is approximately a parabola — the asymmetry and Coulomb terms are quadratic in Z — with its minimum at the valley floor. Nuclei on either side decay downhill in mass toward the minimum. This is why beta decay is best understood as a nucleus sliding toward the valley floor along a line of constant A.

Pairing splits the picture for even A: even–even isobars sit on a lower parabola, odd–odd on a higher one, offset by about 2δ. Consequently an even-A mass chain can have two or even three stable isobars (for example A = 120: Sn-120 and Te-120 both stable, with odd–odd Sb-120 between them higher in mass, decaying either way). For odd A there is a single parabola and typically exactly one stable isobar per A. These patterns, visible directly on the chart of nuclides, follow from the mass formula plus pairing with no further assumptions.

Mass differences decide everything, and they must be computed with atomic masses consistently. For β⁻ decay, Q = [m(atom, Z) − m(atom, Z+1)]c²; the emitted electron is automatically accounted for because the daughter atom has one more electron. For β⁺ decay, Q = [m(atom, Z) − m(atom, Z−1) − 2m_e]c², because the daughter atom has one fewer electron and a positron is created: β⁺ decay requires a mass difference exceeding 2m_ec² = 1.022 MeV, while electron capture (a proton absorbs an orbital electron) has no such threshold. Carbon-14 decays to nitrogen-14 with Q = 0.156 MeV: small because C-14 sits just off the valley floor, which is why its half-life is 5,730 years rather than seconds. Large Q generally means fast decay, though selection rules and barriers modulate rates enormously.

## Alpha stability and the end of the valley

Beta stability is not enough for heavy nuclei. A nucleus can also reduce A by emitting an alpha particle (He-4 nucleus), whose exceptional binding (28.3 MeV) makes the process energetically favorable for most nuclei with A above about 150, even though a Coulomb barrier delays it — sometimes for billions of years, as in U-238 (half-life 4.5 × 10⁹ years). The valley of beta stability continues past lead in the mass-formula sense, but alpha decay and spontaneous fission drain it: every nucleus beyond lead is unstable to reducing A, whatever its N/Z. Bismuth-209, once the heaviest "stable" nucleus, alpha-decays with a half-life around 10¹⁹ years, a billion times the age of the universe, yet unstable in principle.

## Drip lines: the edge of existence

Push N far above the valley at fixed Z and eventually the last neutron is unbound: its separation energy S_n falls to zero and the nucleus emits neutrons immediately. The boundary is the **neutron drip line**. Similarly, proton-rich nuclei reach a **proton drip line** where S_p = 0, though Coulomb barriers can briefly hold protons in even when slightly unbound. Between the drip lines lie all bound nuclei: perhaps 6,000–7,000 in total, of which about 3,300 have been made. The neutron drip line's location is still largely unexplored for medium and heavy nuclei, because producing such neutron-rich species is hard; the proton drip line is better mapped, since proton-rich nuclei are easier to make and their Coulomb barriers aid detection.

Near the drip lines, structure changes character: weakly bound neutrons form halos (Topic 2), shell gaps can weaken or shift, and new magic numbers may appear or old ones dissolve. The valley floor is well surveyed; its distant walls are frontier territory, relevant both to nuclear theory and to astrophysics, where explosive environments push matter far from stability before it decays back.

## Why so few stable nuclei?

Counting pulls the story together. Bound nuclei number in the thousands because the strong force binds a wide range of N for each Z. Stable nuclei number only about 280 because stability demands simultaneous minima against beta decay (right N/Z), alpha decay and fission (not too heavy), and particle emission (inside drip lines) — and pairing plus shell effects further select favorites. The stable set is the floor of a deep, narrow valley in a vast landscape, which is why the chart of nuclides (Topic 8) shows a thin black band of stability surrounded by a sea of radioactivity.

> **Misconception:** A radioactive nucleus is "unstable" in the sense of being weakly bound or about to fall apart into nucleons, and stable nuclei are those with the highest B/A. In fact most radioactive nuclei are bound by hundreds of MeV and decay only because a neighboring nucleus is bound slightly more; U-238 has B/A = 7.57 MeV yet alpha-decays, while He-4 with B/A = 7.07 MeV is perfectly stable. Stability is always relative to specific alternative configurations, decided by mass differences, not by B/A alone.

## Worked examples

**Example 1.** Predict the valley-floor Z for A = 90 and identify the stable isobar.
Z ≈ 90/(2 + 0.0154 × 90^(2/3)) = 90/(2 + 0.0154 × 20.1) = 90/2.31 = 39.0. The stable A = 90 isobar is Zr-90 (Z = 40), close to the prediction; Sr-90 (Z = 38) is radioactive, decaying toward zirconium — a well-known fission product.

**Example 2.** C-14 (atomic mass 14.003242 u) decays to N-14 (14.003074 u). Compute Q and explain the long half-life qualitatively.
Q = (14.003242 − 14.003074) × 931.49 = 0.000168 × 931.49 = 0.156 MeV. The small energy release leaves little phase space for the emitted electron and antineutrino, so decay is slow: half-life 5,730 years. Small Q, slow beta decay is a reliable rule of thumb.

**Example 3.** Na-22 (mass 21.994437 u) decays to Ne-22 (21.991386 u). Show both β⁺ decay and electron capture are energetically allowed.
Mass difference: 0.003051 u × 931.49 = 2.842 MeV. Electron capture Q = 2.842 MeV > 0, allowed. β⁺ Q = 2.842 − 1.022 = 1.820 MeV > 0, also allowed. In practice Na-22 decays about 90 percent by β⁺ and 10 percent by electron capture.

## Exercises

1. Compute N/Z for Ca-40, Fe-56, Ag-107 (Z = 47), and Pb-208. Plot or describe the trend.
2. Use the valley formula to predict stable Z at A = 40, 120, and 197. Compare with Ca (20), Sn (50), Au (79).
3. At A = 64, stable isobars are Ni-64 (Z = 28) and Zn-64 (Z = 30); Cu-64 (Z = 29) decays both ways. Explain using pairing parabolas.
4. F-18 (mass 18.000938 u) decays to O-18 (17.999160 u). Compute Q for electron capture and for β⁺ decay. Which dominates in practice is β⁺ (about 97 percent); is that consistent with energetics alone?
5. The neutron separation energy of O-24 is about 4.1 MeV, while O-25 and O-26 are unbound or barely bound. What does this say about the neutron drip line for oxygen, and why is it reached at such modest N?
6. Explain why there are no stable nuclei with Z > 82 even though the valley formula predicts an optimal Z for A = 238 close to 92.

### Solutions

1. Ca-40: 20/20 = 1.00. Fe-56: 30/26 = 1.15. Ag-107: 60/47 = 1.28. Pb-208: 126/82 = 1.54. The ratio climbs steadily with A as Coulomb repulsion demands more neutrons per proton.
2. A = 40: Z = 40/(2 + 0.0154 × 11.7) = 40/2.18 = 18.3 (stable Ca-40, Z = 20; also Ar-40, Z = 18, is stable — even-A double stability). A = 120: Z = 50.5 (Sn-120 stable). A = 197: Z = 197/(2 + 0.0154 × 33.9) = 197/2.52 = 78.1 (Au-197, Z = 79, the only stable gold isotope).
3. Even A: even–even Ni-64 and Zn-64 lie on the lower mass parabola; odd–odd Cu-64 lies on the upper parabola, higher in mass than both neighbors, so it can decay by β⁻ to Zn-64 and by β⁺/capture to Ni-64. Both channels are observed.
4. Difference: 0.001778 u × 931.49 = 1.656 MeV. Electron capture Q = 1.656 MeV; β⁺ Q = 1.656 − 1.022 = 0.634 MeV. Both allowed. Energetics alone does not fix branching ratios; rates depend on phase space and atomic electron overlap, and here β⁺ wins despite smaller Q because capture requires an orbital electron to be inside the nucleus, a rare overlap for light atoms.
5. Oxygen's drip line lies near N = 16 (O-24 is the heaviest bound oxygen isotope). Light nuclei have small A, so asymmetry energy grows quickly with N − Z and overwhelms the attraction sooner; also the N = 16 shell region influences binding. Drip lines are reached at modest neutron excess for light elements and only at large excess for heavy ones.
6. The valley formula minimizes mass at fixed A, giving beta stability only. Heavy nuclei can also lower their mass by alpha emission or fission, reducing A toward lead. Coulomb energy makes those channels exothermic beyond lead, so no Z > 82 nucleus is stable against all decay modes, however optimal its N/Z.

## Essay prompts

1. The valley of stability bends because two energy terms compete. Derive the bend qualitatively from Coulomb and asymmetry terms, and explain the pairing parabolas and the existence of multiple stable isobars at even A.
2. Stability is relative, not absolute. Discuss with examples (He-4 vs U-238, C-14, Bi-209) why B/A alone cannot decide stability, and what comparisons actually decide each decay channel.
