# Topic 8 — The Chart of Nuclides

Every fact in this sprint can be drawn on one map. The **chart of nuclides** plots each known nucleus as a square with proton number Z on the vertical axis and neutron number N on the horizontal axis. It is the nuclear counterpart of the periodic table, but far larger: the periodic table has 118 boxes, one per element, while the chart has thousands of boxes, one per nuclide, each annotated with mass, half-life, decay modes, and spin. Learning to read this chart is learning to see nuclear structure at a glance — stability, shells, decay paths, and the frontiers of the known.

## Anatomy of the chart

Each square is one nuclide, identified by its coordinates (N, Z). Moving horizontally along a row keeps Z fixed and varies N: a row is the isotopes of one element. Moving vertically up a column keeps N fixed: isotones. Moving along a diagonal of constant N + Z keeps A fixed: isobars, the path of beta decay. Stable nuclides form the narrow black band of the valley of stability, running from hydrogen at the origin, along N = Z for light nuclei, then bending rightward (neutron-rich) as Z grows, ending at lead. Around the band, thousands of radioactive nuclides spread toward the drip lines, colored on printed charts by their dominant decay mode: beta-minus emitters on the neutron-rich side, beta-plus and electron-capture emitters on the proton-rich side, alpha emitters at the heavy end.

Magic numbers appear as visible structure: rows and columns at Z or N = 2, 8, 20, 28, 50, 82, 126 contain more stable nuclides and longer-lived species, and the valley widens or kinks there. Tin's row (Z = 50) holds ten stable squares; lead's doubly magic corner (Z = 82, N = 126) anchors the end of stability. Even without numbers, an experienced reader sees shell closures as stripes on the chart.

## Reading decay paths

Decay modes are moves on the chart. Beta-minus decay converts a neutron to a proton: (N, Z) → (N−1, Z+1), one step up-left along an isobar diagonal, toward the valley from the neutron-rich side. Beta-plus decay and electron capture move down-right: (N+1, Z−1). Alpha decay removes two protons and two neutrons: (N−2, Z−2), a jump down-left along a line of constant N − Z, repeated in the heavy decay chains that march from uranium and thorium down to lead. Neutron emission moves one step left; proton emission one step down. Fission is a leap off the heavy end into two fragments near the middle of the chart, typically neutron-rich for their Z, which then beta-decay back to stability — the origin of fission-product radioactivity.

This geometric view turns decay chains into paths. A nucleus far on the neutron-rich side undergoes a staircase of beta-minus decays, each step climbing toward the valley, with half-lives generally lengthening as the valley approaches and Q values shrink. The r-process in astrophysics — rapid neutron capture in supernovae and neutron-star mergers — drives matter far to the neutron-rich side of the chart, along paths near the drip line, before it decays back through the valley, synthesizing roughly half the elements heavier than iron. The chart is thus also a map of element origins: the s-process (slow neutron capture in stars) creeps along the valley floor, the r-process races along its neutron-rich wall.

## The known, the predicted, and the frontier

About 3,300 nuclides have been experimentally identified, each with at least a measured half-life or mass. Mass measurements exist for roughly 2,500 of them to useful precision. Theory predicts 6,000–7,000 bound nuclides between the drip lines, so more than half the chart remains unexplored, mostly on the neutron-rich side where production is hardest. Facilities that fragment heavy beams or fission uranium and separate the products in flight are steadily pushing into this territory, discovering dozens of new nuclides per year. Each new square tests mass models extrapolated far from stability — models that also feed astrophysical simulations of element synthesis, where the relevant nuclei cannot yet be made in laboratories at all.

At the heavy corner, synthesis proceeds by fusion: colliding a projectile with a target to form a compound nucleus that cools by evaporating a few neutrons. Elements up to 118 have been made this way, a few atoms at a time, identified by their alpha-decay chains stepping down-left across the chart to known nuclei. The predicted island of stability near N = 184 (Topic 6) lies beyond current reach because available target–projectile combinations are too neutron-poor; reaching it is a central goal of superheavy-element research.

## Data behind the chart

Behind each square lies evaluated data: atomic mass, half-life, decay modes and branching ratios, spins, parities, magnetic moments, and level schemes, compiled in international databases such as the Atomic Mass Evaluation and ENSDF. These compilations are living documents, revised as measurements improve. For the working physicist the chart plus mass table answer most first questions: Is this nuclide stable? What does it decay to, with what Q value and half-life? How tightly is the last neutron bound? The habit to build is: locate the nuclide, note its position relative to the valley and to magic numbers, then estimate before calculating. Position predicts behavior: far neutron-rich means beta-minus decay with large Q and short half-life; near a magic number means extra stability; heavy and proton-rich means alpha decay or fission competes.

A final perspective: the chart is finite. Unlike chemistry, where molecules are inexhaustible, nuclei run out — drip lines bound them on both sides, fission bounds them above. The complete chart, perhaps 7,000 squares, is a finite object that physics can in principle finish mapping. This sprint has supplied the concepts that explain its shape: nucleons and isotopes (Topic 1), size and saturation (Topics 2 and 4), binding energy (Topic 3), the drop model (Topic 5), shells (Topic 6), and stability (Topic 7). The chart is where they all meet.

> **Misconception:** The chart of nuclides is just a bigger periodic table, with elements arranged by mass. The periodic table organizes elements by Z and electron structure; the chart organizes individual nuclei by both Z and N, and its patterns — valley, magic stripes, decay diagonals — are nuclear, not chemical. A related error is reading A as an axis: A is the diagonal direction, not a coordinate, which is why beta decay moves diagonally.

## Worked examples

**Example 1.** Locate Sr-90 (Z = 38, N = 52) relative to the valley and predict its decay.
At A = 90 the stable isobar is Zr-90 (Z = 40). Sr-90 has two fewer protons than the valley floor at its A, so it is neutron-rich and beta-minus decays: Sr-90 → Y-90 → Zr-90, two steps up-left. Half-lives: 28.8 years, then 64 hours. This chain is why Sr-90 is a long-lived fission product of concern.

**Example 2.** U-238 alpha-decays repeatedly (with beta decays interspersed) to Pb-206. How many alpha decays occur in the full chain?
Each alpha decay reduces A by 4; beta decays keep A fixed. ΔA = 238 − 206 = 32, so 32/4 = 8 alpha decays. Charge check: 8 alphas reduce Z by 16, from 92 to 76; reaching lead (Z = 82) requires 6 beta-minus decays to raise Z by 6. The known U-238 chain indeed has 8 alpha and 6 beta decays.

**Example 3.** A nuclide is discovered at Z = 28, N = 50. What is special about its position, and what behavior would you predict?
Both coordinates are magic (28 and 50): this is Ni-78, doubly magic. Predict extra binding for its mass, spherical shape, and a relatively long half-life for so neutron-rich a nucleus (N/Z = 1.79). Observed half-life is about 0.11 s — short in absolute terms, but long compared with neighbors, and its structure is a key test of shell persistence far from stability.

## Exercises

1. On the chart, describe the moves for: beta-minus decay, electron capture, alpha decay, neutron emission, proton emission. Give (ΔN, ΔZ) for each.
2. Th-232 decays ultimately to Pb-208. How many alpha and beta-minus decays occur in the chain?
3. A fission fragment is born at Z = 38, N = 62 (Sr-100). The stable isobar at A = 100 is Mo-100 (Z = 42) — actually Ru-100 (Z = 44) is also stable; take the valley floor near Z = 42–44. How many beta-minus decays must Sr-100 undergo to reach stability, and why are fission fragments neutron-rich?
4. Identify the element and A for the nuclide at N = 82, Z = 50, and state two reasons it is especially stable. Its stable neighbor in the same row with N = 70 is a common isotope; name it.
5. Roughly how many bound nuclides remain undiscovered, given about 3,300 known and 6,000–7,000 predicted? Where on the chart are most of them?
6. An alpha-decay chain is observed starting from an unknown superheavy nucleus: four alpha decays lead to a known nucleus at Z = 104, N = 157. What were Z, N, and A of the original nucleus?

### Solutions

1. Beta-minus: (ΔN, ΔZ) = (−1, +1). Electron capture: (+1, −1). Alpha: (−2, −2). Neutron emission: (−1, 0). Proton emission: (0, −1).
2. ΔA = 232 − 208 = 24, so 6 alpha decays, reducing Z by 12: 90 − 12 = 78. Reaching Z = 82 needs 4 beta-minus decays. Total: 6 alpha, 4 beta.
3. From Z = 38 to Z = 42 is four beta-minus decays (to Ru-100, six; the chain effectively stops at the first stable isobar reached, Mo-100, which is stable for practical purposes with an extremely long double-beta half-life). Fragments inherit the neutron-rich composition of the fissioning nucleus (U-235 has N/Z = 1.55) while stability at A ≈ 100 needs N/Z ≈ 1.4, so fragments are born neutron-rich and beta-decay back.
4. Z = 50 is tin; A = 132: Sn-132. Doubly magic (Z = 50, N = 82) and even–even (pairing). Same row, N = 70: Sn-120, the most abundant tin isotope (about 33 percent).
5. About 2,700–3,700 remain. Most lie on the neutron-rich side between the known region and the neutron drip line, especially at medium and heavy masses, where production rates are low.
6. Each alpha decay subtracts (2, 2) from (N, Z) — careful with order: ΔZ = −2, ΔN = −2 per decay. Four decays: ΔZ = −8, ΔN = −8. Original Z = 104 + 8 = 112, N = 157 + 8 = 165, A = 277. (This is copernicium-277, a real superheavy nuclide.)

## Essay prompts

1. The chart of nuclides encodes the whole of nuclear structure in one picture. Explain how the valley, magic stripes, and decay diagonals each reflect physics from earlier topics, and how a reader can predict a nuclide's behavior from its position alone.
2. More than half of all bound nuclides remain undiscovered. Discuss where they lie, why they are hard to make, and why their properties matter for astrophysics even before they are measured.
