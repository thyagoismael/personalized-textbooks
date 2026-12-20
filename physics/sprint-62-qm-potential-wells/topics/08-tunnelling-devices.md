# Topic 8 — Tunnelling Devices: Diodes, Flash Memory, and Josephson Junctions

Your phone stores photographs as electric charge trapped behind an insulating barrier about 8 nm thick. The charge stays for years because tunnelling through that barrier is negligible, yet a voltage pulse thins the barrier enough to push charge through in microseconds. Same physics, opposite exponents, one product. This topic surveys devices built on controlled tunnelling: tunnel diodes, flash memory, Josephson junctions, resonant tunnelling structures, and the leakage floor tunnelling imposes on all scaled electronics. The pattern to learn: every device is barrier engineering, width and height chosen so e^(−2κa) lands in a useful window.

## Tunnel diodes and band-to-band tunnelling

In a heavily doped p-n junction, depletion width shrinks to about 10 nm and bands bend steeply. Electrons tunnel directly from valence band on the p-side to conduction band on the n-side when energies align: **band-to-band tunnelling**. Esaki's tunnel diode (1957) shows **negative differential resistance**: current rises, then falls as bias misaligns the bands, then rises again by normal diode conduction. Negative resistance enables oscillators and fast switches; tunnel diodes switched in picoseconds decades before transistors matched them. Modern descendants matter more: tunnel field-effect transistors (TFETs) use band-to-band tunnelling as the switching mechanism, aiming for steeper turn-on than thermal MOSFET limits, potentially lower supply voltage. Zener breakdown in ordinary diodes is the same tunnelling at higher field, exploited in voltage-reference diodes. One mechanism, three names, distinguished by doping and bias regime.

## Flash memory: tunnelling as storage

A floating-gate flash cell traps electrons on an isolated conductor surrounded by silicon dioxide. Stored charge shifts transistor threshold voltage; that shift is the bit, or several bits at multiple charge levels. Programming and erasing use **Fowler-Nordheim tunnelling**: apply about 15–20 V across roughly 8–10 nm oxide, field near 10⁹ V/m, barrier becomes triangular and thin, electrons tunnel in microseconds to milliseconds. At storage fields near zero, barrier is full rectangular width: V₀ − E ≈ 3 eV, κ ≈ 8.9 nm⁻¹, a = 8 nm gives exponent 2κa ≈ 142, T ~ 10⁻⁶² per attempt. Retention of ten years follows. The design tension is obvious: thinner oxide programs faster at lower voltage but leaks retention and wears out; repeated tunnelling damages oxide, trapping charge, until cells fail after 10³–10⁵ cycles depending on type. Wear-levelling controllers spread writes across cells because the physics guarantees eventual failure. Charge-trap flash and 3D NAND stacking are manufacturing answers to the same exponent.

Estimate the retention requirement from Topic 6: lifetime years with attempt frequency 10¹⁵ s⁻¹ needs T below about 10⁻²³, exponent above 53. The 8 nm oxide exponent 142 has huge margin; real retention limits come from defect-assisted leakage paths, not ideal tunnelling. Ideal physics sets the ceiling; defects set the product specification. That ordering recurs everywhere in this topic.

## Josephson junctions: tunnelling of pairs

Two superconductors separated by an insulator about 1–2 nm thick form a **Josephson junction**. Cooper pairs, bound electron pairs in the superconductor, tunnel coherently, carrying supercurrent with no voltage, up to a critical current. Apply voltage V and the current oscillates at frequency f = 2eV/h: 0.484 GHz per microvolt, 484 GHz per millivolt. The relation is exact, depending only on fundamental constants, so Josephson arrays define the volt in metrology: microwave frequency in, precise voltage out. SQUIDs, superconducting loops with two junctions, measure magnetic flux with sensitivity near 10⁻¹⁵ tesla, used in geophysics and magnetoencephalography. Superconducting qubits, leading quantum-computer hardware, are Josephson junctions engineered so pair tunnelling creates addressable two-level systems. Barrier thickness control at ångström level sets critical current and qubit frequency; fabrication spread is the industry's central headache, exponential sensitivity again.

Note the pair charge 2e in f = 2eV/h. Measuring that factor of two historically confirmed Cooper pairing. Tunnelling spectroscopy of superconductors, current versus voltage across a junction, directly revealed the superconducting energy gap. Barriers as measurement tools, again.

## Resonant tunnelling and quantum wells in devices

Stack barrier-well-barrier: electrons transmit strongly only when energy matches a quasi-bound level in the well (Topic 5 resonance). A **resonant tunnelling diode** current peaks then falls with bias as the level sweeps through the emitter Fermi sea, giving negative differential resistance at room temperature, oscillation frequencies into terahertz in research devices. Quantum cascade lasers chain many wells and barriers; electrons tunnel between stages, emitting infrared photons at each drop, used in gas sensing. Intersubband detectors absorb infrared by promoting electrons between well levels (Topic 1 ladder), then tunnel or drift out. The well-barrier vocabulary of this sprint is the literal layer diagram of these products: growth by molecular beam epitaxy deposits layers a fraction of a nanometre at a time because the physics demands it.

## The leakage floor

Tunnelling also ends scaling. Transistor gate oxides thinned toward 1 nm leaked gate current exponentially (Topic 5, Example 2), wasting power and heating chips; the industry switched to high-permittivity dielectrics, physically thicker, electrically equivalent. Source-drain direct tunnelling appears when channel lengths approach a few nanometres, setting a floor under transistor size regardless of lithography. Interconnect insulation, DRAM capacitor dielectrics, and sensor membranes all face the same audit: compute 2κa; if it is under about 50, leakage is a design parameter, not an afterthought. Conversely, single-electron transistors exploit the opposite corner: islands so small that one tunnelling electron blocks the next by charging energy, Coulomb blockade, promising ultra-low-power logic still awaiting manufacturable room-temperature versions.

> **Misconception:** "Tunnelling devices are laboratory exotica; mainstream electronics is classical." Flash memory ships in billions of units, gate leakage reshaped the transistor industry, Zener diodes are catalogue parts, and Josephson standards define electrical units. Mainstream electronics is tunnelling management with classical packaging.

## Worked examples

**Example 1 — flash programming field.** 16 V across 8 nm oxide: field = 2 × 10⁹ V/m. Triangular barrier width at electron energy: height 3 eV, width = 3 V/(2 × 10⁹ V/m) = 1.5 nm effective. Average κ about 2/3 × 8.9 = 5.9 nm⁻¹, exponent ≈ 2 × 5.9 × 1.5 = 17.7, T ~ 2 × 10⁻⁸ per attempt. With huge attempt rates, programming in microseconds. Remove voltage: exponent 142, retention years. Voltage switches the exponent by 124; that ratio is the product.

**Example 2 — Josephson frequency.** Junction biased at 10 microvolts: f = 0.484 GHz/µV × 10 = 4.84 GHz, microwave. Voltage standards use arrays of thousands of junctions at tens of gigahertz to produce volts. Frequency measurement accuracy transfers to voltage accuracy through exact constants.

**Example 3 — gate leakage scaling.** Oxide 1.5 nm versus 1.2 nm, κ = 8.9 nm⁻¹. Exponents 26.7 versus 21.4. Leakage ratio e^5.3 ≈ 200. Three ångströms of oxide, two hundred times the leakage current. Process control at atomic scale is not perfectionism; it is power budget.

## Calculation exercises

1. Flash oxide 7 nm, κ = 8.9 nm⁻¹. Storage exponent and T estimate. Compare 8 nm.
2. Retention target 10 years, attempt frequency 10¹⁴ s⁻¹. Maximum T and minimum exponent.
3. Josephson junction at V = 2.5 mV. Oscillation frequency?
4. Voltage standard: need 1 V from junctions each contributing 150 µV at operating frequency. How many junctions? What frequency per junction?
5. Tunnel barrier a = 1.0 nm, κ = 10 nm⁻¹, fabrication error +0.05 nm. Factor change in junction critical current, assuming proportionality to T.
6. Resonant tunnelling: well width 5 nm, electron effective mass 0.067 free mass. Estimate first level energy above well bottom using Topic 1 scaling, and state why resonance bias is roughly twice that in volts... give the level energy and comment.
7. Zener diode: depletion width 8 nm, field 10⁸ V/m. Voltage across depletion region? Bandgap silicon 1.1 eV; is band-to-band tunnelling plausible?
8. Gate dielectric physically 3 nm, κ = 6 nm⁻¹ (lower barrier high-permittivity material) versus SiO₂ 1.2 nm, κ = 8.9 nm⁻¹. Compare leakage exponents and state the trade.

## Essay prompts

1. Flash memory retention and programming speed pull oxide thickness opposite ways. Quantify both with exponents and explain how Fowler-Nordheim field-thinning resolves the contradiction.
2. Josephson voltage standards replaced chemical cells as the definition of the volt. Explain why a tunnelling frequency relation beats an artefact standard, using f = 2eV/h.
3. "Tunnelling sets the end of Moore's law." Evaluate: which tunnelling paths limit scaling, which devices exploit tunnelling to continue it, and what numbers decide?

## Solutions

1. Exponent = 2 × 8.9 × 7 = 124.6, T ~ e^(−124.6) ≈ 10⁻⁵⁴. At 8 nm exponent 142, T ~ 10⁻⁶². One nanometre, eight orders of magnitude, both utterly negligible for retention; defects dominate reality.
2. λ max = 1/(10 × 3.16 × 10⁷) = 3.2 × 10⁻⁹ s⁻¹. T max = 3.2 × 10⁻²³. Exponent min = ln(1/T) ≈ 51.8.
3. f = 484 GHz/mV × 2.5 = 1210 GHz = 1.21 THz.
4. Junctions = 1 V/150 µV ≈ 6700. Frequency = 0.484 GHz/µV × 150 = 72.6 GHz. Real standards use arrays of this scale.
5. Factor e^(−2 × 10 × 0.05) = e⁻¹ = 0.37. Critical current falls to 37% from half-ångström error. Hence qubit frequency spread.
6. E₁ = 0.376 eV × (1/5)²/0.067 = 0.376/(25 × 0.067) = 0.224 eV. Resonance when emitter Fermi level aligns near this level; applied bias roughly double, about 0.45 V, because voltage divides across two barriers. Order-of-magnitude only; real structures include band offsets and charge buildup.
7. Voltage = field × width = 10⁸ × 8 × 10⁻⁹ = 0.8 V. Comparable to bandgap 1.1 eV per electron charge, bands tilt enough for valence-to-conduction tunnelling over nanometre distances. Plausible; that is Zener breakdown.
8. High-permittivity: exponent 2 × 6 × 3 = 36. SiO₂: 2 × 8.9 × 1.2 = 21.4. Leakage lower by e^14.6 ≈ 2 × 10⁶ despite lower barrier, because physical thickness wins. Trade: interface quality and permittivity, not tunnelling, become the limits.

## Summary

Tunnelling devices engineer e^(−2κa) into useful windows: tunnel diodes and TFETs switch by band-to-band tunnelling, flash memory stores charge behind oxides whose exponent voltage switches between about 18 and 142, Josephson junctions tunnel Cooper pairs with f = 2eV/h defining the volt, resonant structures filter by well levels. The same exponent limits gate oxides and transistor scaling. Barrier width, height, and mass are the design variables; sensitivity to all three is exponential.

**What you can now do:** audit any thin insulator for tunnelling leakage, estimate flash retention and programming exponents, and compute Josephson frequencies.

Forward link: the next sprint takes bound states in three dimensions and angular momentum, building toward atomic structure, where wells become atoms and tunnelling becomes chemistry.
