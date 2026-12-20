# Appendix — Magnetism and Superconductivity in Engineering

Curiosity reading, not evaluated. One subsection per topic.

## A.1 Moments and susceptibility as diagnostics

Measuring susceptibility versus temperature is a standard fingerprint of electronic structure: a Curie law reveals localized moments and counts them, a temperature-independent term suggests Pauli paramagnetism of conduction electrons, and a diamagnetic background must be subtracted before either is trusted. Magnetometers based on SQUIDs resolve moments far below one Bohr magneton per sample, so susceptibility measurements track phase transitions, impurity levels, and oxidation states in materials that will never be magnets.

## A.2 Curie temperature as a design limit

Every ferromagnetic device has a thermal ceiling. Motors with NdFeB magnets, whose Curie temperature is about 585 K, must keep magnets well below that, typically under 420 K even in high-temperature grades, or coercivity collapses and demagnetization under load follows. Gadolinium, with T_c = 294 K near room temperature, is exploited in magnetic refrigeration, where cycling a field near T_c produces a magnetocaloric temperature change of a few kelvin per tesla, the basis of prototype solid-state refrigerators with no compressor or refrigerant gas.

## A.3 Domains in sensors and memory

Domain-wall motion is both signal and noise. Barkhausen noise limits some magnetic sensors, while controlled wall motion in a nanowire is the basis of racetrack memory proposals, where bits are domain walls shifted along a track by current pulses. Magnetic tunnel junctions, two ferromagnetic layers separated by an insulator about a nanometre thick, switch resistance by over 100 percent depending on relative domain alignment and serve as read heads, magnetic RAM cells, and field sensors.

## A.4 The materials supply chain

High-performance magnets concentrate supply risk: neodymium and dysprosium come from a small number of mines and processors, so motor designers work to reduce heavy-rare-earth content, substitute ferrite where size allows, or design machines that need no permanent magnets at all. Grain-boundary diffusion, which places dysprosium only where coercivity is decided, cuts its use severalfold. Recycling of end-of-life magnets is an active engineering problem because the material is valuable, brittle, and corrosion-prone.

## A.5 Critical surface in magnet design

Magnet engineers plot load lines on the critical surface: the operating point must stay inside it with margin against temperature rise, field error, and mechanical disturbance. NbTi magnets for MRI run at about 4 K and 3 T with large margin, prioritizing stability over record field. Accelerator dipoles at 8 T and fusion magnets at 12 T and above run closer to the surface, where a quench is a managed event rather than a catastrophe, with protection systems that detect millivolt resistive signals and dump megajoules into external resistors within seconds.

## A.6 Levitation bearings and shielding

Flux-pinned bulk superconductors make contactless bearings with no control electronics, proposed for flywheels storing energy as rotation and for cryogenic machinery where lubricants freeze. Superconducting shields, closed cylinders that expel field, protect SQUID systems and qubit circuits from environmental field fluctuations far more effectively than soft-iron shields of the same size, at the price of cryogenic operation and careful cooldown in near-zero field to avoid trapping flux.

## A.7 Detectors from the gap

The superconducting gap makes exquisitely sensitive detectors. Transition-edge sensors, biased at the steep resistance rise near T_c, measure single photons by the tiny temperature rise when pair-breaking absorbs their energy. Kinetic-inductance detectors read out arrays of resonators whose frequency shifts when photons break pairs and change λ. Both operate below 1 K and are used in astronomy and quantum optics, turning the BCS gap into a measurement tool.

## A.8 Quantum hardware and power systems

Superconducting qubits, Josephson voltage standards, and SQUID magnetometers share one foundation: phase coherence of the pair condensate. The same materials base supports power engineering — superconducting cables carrying thousands of amperes through city grids, fault-current limiters that quench to block surges within a cycle, and high-field magnets for fusion and particle physics. The frontier is materials: cuprate tapes with higher engineering current density, cheaper cryogenics, and magnets that reach 20 T and beyond for compact fusion.

## Closing note

Magnetism began as a curiosity of lodestone and compass; superconductivity as a laboratory anomaly at 4 K. Together they now carry images of the brain, trains, quantum information, and the strongest steady fields humans can make — all from the alignment, or pairing, of electrons.
