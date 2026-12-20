# Topic 8 — Dislocations, Boundaries, and Strength

Point defects are zero-dimensional. This final topic treats defects of higher dimension: **dislocations** (line defects), **grain boundaries and stacking faults** (planar defects), and their control of mechanical strength. The stakes are large. A perfect crystal should be enormously strong — shearing one atomic plane over another wholesale requires stresses of order a tenth of the shear modulus, gigapascals upon gigapascals. Real metals yield at a hundredth of that, because dislocations let slip proceed one atomic step at a time, like moving a rug by pushing a wrinkle across it instead of dragging the whole rug. Understanding dislocations is understanding why materials bend instead of shattering, and how to make them stronger.

## Edge and screw dislocations

An **edge dislocation** is the termination of an extra half-plane of atoms inside the crystal. Around its line, the lattice is compressed on the side of the extra plane and stretched on the other. A **screw dislocation** is a helical ramp: circling the line advances you by one lattice spacing along it, like a spiral staircase. Both are characterised by the **Burgers vector** **b**: make a closed circuit around the dislocation line, counting lattice steps; the failure of the circuit to close in the real crystal, compared with a perfect reference, is **b**. For edge dislocations **b** is perpendicular to the line; for screw, parallel; general dislocations are mixed, with **b** constant along the line even as its character changes.

The Burgers vector is a lattice translation vector — the slip step the dislocation carries. As computed in Topic 4, fcc metals have **b** = (a/2)⟨110⟩ with |b| ≈ 0.25–0.29 nm; bcc metals have **b** = (a/2)⟨111⟩. A dislocation cannot end inside a crystal: its line must form a closed loop, exit at a surface, or meet other dislocations at a node, with Burgers vectors conserved (the sum entering a node is zero). When a dislocation sweeps across a slip plane and exits, the crystal has sheared by exactly **b** — one atomic step — at a stress far below the theoretical shear strength.

## Energy, stress fields, and motion

A dislocation stores elastic energy per unit length of order

$$ E/L ≈ (1/2) G b^{2} $$

where G is the shear modulus. For G = 50 GPa and b = 0.25 nm: E/L = 0.5 × 5.0 × 10^{10} × (2.5 × 10^{−10})^{2} = 1.6 × 10^{−9} J/m. Per atomic spacing along the line (0.25 nm), that is 3.9 × 10^{−19} J ≈ 2.4 eV — comparable to a chemical bond per atom, which is why dislocation densities in annealed metals are low (10^{10}–10^{12} m of line per m^{3}) and rise to 10^{15}–10^{16} m/m^{3} only under heavy cold work, storing measurable energy.

Dislocations move by **glide** in their slip plane under resolved shear stress, and edge dislocations can also **climb** out of the plane by absorbing or emitting vacancies — the coupling between line defects and point defects that enables high-temperature creep. Screw dislocations can cross-slip onto intersecting planes, since their line direction does not define a unique plane. Multiplication occurs by the Frank–Read mechanism: a dislocation segment pinned at both ends bows out under stress, loops around, and regenerates itself, emitting loop after loop. The stress to operate a source of length L is about τ ≈ Gb/L; for G = 50 GPa, b = 0.25 nm, L = 1 μm, τ = 5.0 × 10^{10} × 2.5 × 10^{−10}/10^{−6} = 12.5 MPa — the right scale for the yield stress of a pure, soft metal. Shorten the source to 0.1 μm, as alloying and cold work do, and the stress rises tenfold.

## Planar defects: faults, twins, grain boundaries

A **stacking fault** is a local error in the layer sequence of a close-packed crystal (Topic 2): …ABCABABC… instead of …ABCABC…. Its energy per unit area, the stacking-fault energy, determines whether dislocations stay compact or split into partial dislocations bounding a fault ribbon — wide splitting in silver (about 20 mJ/m^{2}) impedes cross-slip and promotes planar slip and twinning; narrow splitting in aluminium (about 160 mJ/m^{2}) allows easy cross-slip and wavy slip. A **twin boundary** is a mirror plane across which the lattice is reflected; deformation twinning is an alternative to slip, important in hcp metals and in high-strength steels.

A **grain boundary** separates two crystals of different orientation. Low-angle boundaries (misorientation under about 15°) are arrays of dislocations; high-angle boundaries are disordered layers a few atoms thick. Boundaries block dislocation motion — slip systems do not align across them — so finer grains mean higher strength, quantified by the **Hall–Petch relation**:

$$ σ_{y} = σ_{0} + k d^{−1/2} $$

with grain size d and k ≈ 0.6 MPa·m^{1/2} for many steels. At d = 10 μm, k/√d = 0.6/√(10^{−5}) = 0.6/0.00316 = 190 MPa; at d = 1 μm, 600 MPa. Grain refinement is the one strengthening mechanism that raises strength and toughness together, which is why modern steels are processed for micrometre and sub-micrometre grains. (At grain sizes below a few tens of nanometres the relation breaks down and softening can occur — boundaries themselves begin to slide.)

## Strengthening and failure

Every strengthening strategy is dislocation obstruction. **Solid-solution strengthening**: solute atoms strain the lattice and pin dislocations (carbon in iron, zinc in copper making brass). **Precipitation hardening**: fine particles force dislocations to cut through or bow between them; the Orowan stress Gb/λ, with particle spacing λ = 50 nm, G = 26 GPa (aluminium), b = 0.286 nm, gives 26 × 10^{9} × 2.86 × 10^{−10}/5.0 × 10^{−8} = 149 MPa — the scale of age-hardening in aircraft alloys. **Work hardening**: dislocations obstruct each other; flow stress scales as Gb√ρ with dislocation density ρ. **Grain refinement**: Hall–Petch, above. Conversely, anything that removes obstacles — annealing, recovery, recrystallisation — softens.

The same defects govern failure. Dislocation pile-ups at boundaries concentrate stress and nucleate cracks; creep at high temperature proceeds by dislocation climb and grain-boundary sliding, limiting turbine-blade life; fatigue cracks initiate where cyclic slip localises. Characterisation matches the defect: transmission electron microscopy images dislocations directly, etch pits mark where they exit surfaces, and X-ray peak broadening (Topic 6) measures the strain fields of dense dislocation tangles. The perfect lattice of Topic 1 is the reference; real materials live in their deviations from it.

> **Misconception:** Dislocations are a kind of damage that makes crystals weak, so removing them all would give the strongest material. Partly true and practically false: dislocation-free whiskers do approach theoretical strength, but any bulk crystal with mobile dislocations yields easily, and the engineering response is not to eliminate dislocations but to obstruct them — with solutes, precipitates, boundaries, and other dislocations. Strength comes from controlled imperfection. A related error: a dislocation line can end at a point defect inside the crystal. It cannot; lines form loops, exit at surfaces, or meet at nodes with Burgers vector conservation.

## Worked examples

**Example 1 — Theoretical versus actual shear strength.** For a shear modulus G = 50 GPa, the ideal shear strength of a perfect crystal is of order G/10 = 5 GPa. A pure annealed metal yields in shear at perhaps 10–30 MPa — a factor of about 200 lower. The discrepancy, noted in the 1930s, was the puzzle dislocations solved: slip propagates by line motion, breaking one row of bonds at a time rather than a whole plane at once. The rug-and-wrinkle analogy is quantitatively the difference between Gb/L source operation (megapascals) and wholesale plane shear (gigapascals).

**Example 2 — Hall–Petch in steel.** Take σ_{0} = 70 MPa, k = 0.6 MPa·m^{1/2}. Grain size 100 μm: σ_{y} = 70 + 0.6/√(10^{−4}) = 70 + 60 = 130 MPa. At 10 μm: 70 + 190 = 260 MPa. At 1 μm: 70 + 600 = 670 MPa. Refining grains from 100 μm to 1 μm multiplies yield strength fivefold with no change in composition — the basis of thermomechanical processing of structural steels.

**Example 3 — Work hardening estimate.** Flow stress τ ≈ αGb√ρ with α ≈ 0.3. For copper, G = 48 GPa, b = 0.256 nm. Annealed, ρ = 10^{12} m^{−2}: τ = 0.3 × 48 × 10^{9} × 2.56 × 10^{−10} × 10^{6} = 3.7 MPa. Heavily cold-worked, ρ = 10^{16} m^{−2}: √ρ = 10^{8}, τ = 370 MPa. The hundredfold stress increase from a ten-thousandfold density increase matches the observed hardening of copper from soft annealed wire to hard-drawn spring temper.

## Exercises

1. Compute the dislocation line energy per unit length and per atomic spacing for aluminium: G = 26 GPa, b = 0.286 nm.
2. A Frank–Read source of length 0.5 μm operates in a metal with G = 80 GPa, b = 0.25 nm. Estimate the required shear stress. What length would be needed for operation at 200 MPa?
3. Using Hall–Petch with σ_{0} = 50 MPa and k = 0.5 MPa·m^{1/2}, find the grain size needed for a yield strength of 400 MPa.
4. Precipitates spaced λ = 30 nm apart obstruct dislocations in a steel with G = 80 GPa, b = 0.25 nm. Estimate the Orowan stress Gb/λ.
5. A crystal contains dislocation density ρ = 10^{14} m^{−2}. What is the average spacing between dislocations, roughly 1/√ρ? Compare with the grain size of 10 μm.
6. Explain why an edge dislocation can climb but a screw dislocation cannot, in terms of vacancy absorption and the extra half-plane.

### Solutions

1. E/L = 0.5 × 26 × 10^{9} × (2.86 × 10^{−10})^{2} = 0.5 × 26 × 10^{9} × 8.18 × 10^{−20} = 1.06 × 10^{−9} J/m. Per spacing b: 1.06 × 10^{−9} × 2.86 × 10^{−10} = 3.0 × 10^{−19} J = 1.9 eV per atom along the line.
2. τ = Gb/L = 80 × 10^{9} × 2.5 × 10^{−10}/5.0 × 10^{−7} = 20/5.0 × 10^{−7} = 4.0 × 10^{7} Pa = 40 MPa. For 200 MPa: L = Gb/τ = 20/(2.0 × 10^{8}) = 1.0 × 10^{−7} m = 0.1 μm.
3. 400 = 50 + 0.5/√d, so 0.5/√d = 350, √d = 0.5/350 = 1.43 × 10^{−3} m^{1/2}, d = 2.04 × 10^{−6} m ≈ 2 μm.
4. τ = 80 × 10^{9} × 2.5 × 10^{−10}/3.0 × 10^{−8} = 20/3.0 × 10^{−8} = 6.7 × 10^{8} Pa = 670 MPa. Fine precipitates are potent obstacles; this is the scale of precipitation-hardened high-strength steels.
5. Spacing ≈ 1/√(10^{14}) = 10^{−7} m = 100 nm, a hundred times smaller than the 10 μm grain: each grain contains a dense forest of dislocations, and their mutual obstruction dominates the flow stress.
6. An edge dislocation terminates an extra half-plane; absorbing vacancies at the line removes atoms from the plane's edge, shrinking the half-plane and moving the line perpendicular to its slip plane — climb. A screw dislocation has no extra half-plane; its core is a helical ramp, and vacancy absorption does not translate the line out of a glide plane in the same way. Hence climb, and the creep it enables, is an edge-dislocation (and mixed-dislocation) phenomenon, coupling line defects to point-defect fluxes.

## Essay prompts

1. Explain the discrepancy between theoretical and observed shear strength of metals, and how the dislocation concept resolves it. Include the energy and stress scales involved.
2. "Strength comes from controlled imperfection." Discuss the four main strengthening mechanisms in terms of dislocation obstruction, with one quantitative estimate for each.
