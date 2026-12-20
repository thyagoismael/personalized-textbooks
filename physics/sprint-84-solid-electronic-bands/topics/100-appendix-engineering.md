# Appendix — Electronic Bands in Engineering

Curiosity reading, not evaluated. One subsection per topic.

## A.1 Free electrons in conductors

Copper wiring is free-electron physics at scale: n ≈ 8.47 × 10²⁸ m⁻³, σ ≈ 5.96 × 10⁷ S/m, mean free path about 39 nm at room temperature. Aluminium, with σ ≈ 3.5 × 10⁷ S/m but a third of copper's density, wins where mass matters, as in overhead power lines. Skin depth, set by σ, is about 9.2 mm in copper at 50 Hz and about 2.1 μm at 1 GHz, dictating conductor geometry from busbars to radio-frequency traces.

## A.2 Bloch states and crystal quality

Because a perfect lattice does not scatter Bloch waves, conductivity is a defect budget. High-purity copper at low temperature reaches residual resistivity ratios of thousands; semiconductor crystals are grown with dislocation densities low enough that wafers 300 mm across behave as single crystals. Every purification and annealing step in metallurgy and crystal growth is, microscopically, an attempt to approach the Bloch ideal.

## A.3 Gaps as design parameters

The gap is the most quoted number in optoelectronics. Silicon 1.12 eV for electronics and solar cells, GaAs 1.42 eV for lasers, InGaN alloys tunable through the visible for lighting, silicon carbide about 3.26 eV and gallium nitride 3.4 eV for high-voltage power switches that block kilovolts with lower losses than silicon. Choosing a material usually starts with choosing E_g.

## A.4 Density of states and heat

The electronic heat capacity γT is small at room temperature but dominates cryogenic calorimetry and matters in superconducting magnets, where quench behaviour depends on how much heat the electron system absorbs. Densities of states also set thermoelectric performance: good thermoelectrics engineer sharp features in g(E) near E_F, balancing Seebeck coefficient against conductivity in waste-heat recovery devices.

## A.5 Fermi surfaces in magnets and sensors

Fermi surface geometry underlies magnetoresistance sensors, Hall probes, and the design of high-field magnets, where conductor magnetoresistance raises resistance in the very fields the magnet creates. Bismuth's tiny pockets give large magnetoresistance once used in field probes; modern sensors more often use semiconductor Hall elements or magnetic tunnel junctions, but the carrier-density logic is the same.

## A.6 Filling, doping, and the transistor

A transistor is controlled band filling: a gate voltage moves the chemical potential in a channel, changing carrier density by orders of magnitude with negligible static power. Doping levels from 10¹⁵ to 10²⁰ cm⁻³ in silicon set threshold voltages, junction depths, and contact resistance. The entire semiconductor industry is, at root, precise placement of E_F relative to band edges.

## A.7 Effective mass and mobility engineering

Light effective mass means high mobility and fast devices: GaAs (m* = 0.067m) for high-frequency amplifiers, indium antimonide (m* ≈ 0.014m) for infrared detectors. Strain engineering in silicon splits valleys to lower the conductivity effective mass in the channel, raising drive current at fixed voltage — a band-curvature improvement shipped in billions of transistors.

## A.8 Band engineering in production

Alloy composition, quantum wells a few nanometres thick, and strained layers are routine manufacturing variables. A laser diode's wavelength is set by well width and alloy fraction to nanometre accuracy; a solar cell's efficiency by gap grading through its thickness; a power device's breakdown by gap and doping profile. Band diagrams are drawn in design reviews alongside circuit schematics, because in modern electronics the material is part of the circuit.

## Closing note

Band structure began as an explanation of why some solids conduct and others do not. It became the specification language of the electronic age: gap, mass, mobility, Fermi level. The abstractions of this sprint — k-space, zones, surfaces, curvature — are the quantities engineers tune, measure, and manufacture to.
