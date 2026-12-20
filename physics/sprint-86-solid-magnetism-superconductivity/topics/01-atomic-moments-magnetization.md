# Topic 1 — Atomic Magnetic Moments and Magnetization

Hold a compass near a bar magnet and the needle swings. Hold it near a block of aluminium, copper, or wood and nothing visible happens, yet every one of those materials responds to a magnetic field, some by an amount a sensitive balance can weigh. The difference between a permanent magnet and an ordinary solid is not the presence or absence of magnetism at the atomic scale. It is whether roughly 10^28 atomic magnetic moments per cubic metre point in a common direction, point randomly, or barely exist at all. This sprint is about how those moments arise, how they order, how they can be frozen into useful materials, and what happens when electrons instead pair up and expel magnetic field altogether in a superconductor.

## Where atomic moments come from

An electron carries charge, and charge in motion is a current. An electron orbiting a nucleus is a tiny current loop, and a current loop has a magnetic moment: a vector whose magnitude is current times loop area, directed along the loop axis by the right-hand rule. Quantum mechanics quantizes the orbital angular momentum, so the orbital magnetic moment comes in units of the **Bohr magneton**:

$$ μ_B = eħ/(2m_e) ≈ 9.27×10^-24 J/T $$

The electron also has intrinsic angular momentum, spin, with its own magnetic moment. Because the spin g-factor is very close to 2, a spin-1/2 electron has a moment of almost exactly one Bohr magneton as well, even though its angular momentum is only ħ/2. In most magnetic solids it is spin, not orbital motion, that supplies the moment, because crystal fields often quench the orbital contribution by locking the electron cloud to the lattice geometry. Nuclei have moments too, smaller by roughly the proton-to-electron mass ratio: the nuclear magneton is about 1836 times smaller than μ_B, which is why nuclear magnetism matters for resonance imaging and spectroscopy but not for holding a note on a refrigerator door.

In a filled electron shell, spins pair up and down and orbital moments cancel, so the atom has no permanent moment. In an atom or ion with a partially filled shell, Hund's rules tend to maximize total spin first, so several unpaired electrons align and the ion carries a moment of a few μ_B. Iron, cobalt, and nickel atoms carry moments of about 2.2, 1.7, and 0.6 μ_B respectively in the solid. Those small, non-integer numbers already hint that the magnetism of a metal is a collective property of electrons shared through the crystal, not a property of isolated atoms pasted together.

## Magnetization, H, and B

When many moments occupy a volume, the useful quantity is the **magnetization** M: total magnetic moment per unit volume, measured in A/m. If every moment in iron pointed the same way, with about 8.5×10^28 atoms per cubic metre each contributing 2.2 μ_B, the magnetization would be about 1.7×10^6 A/m. That is the saturation magnetization of iron, and it is reached in practice, which tells you the moments really can be brought into near-perfect alignment.

Two field quantities describe the situation. The field B, in tesla, is what exerts forces on moving charges and on magnetic moments. The field H, in A/m, is the part produced directly by free currents in wires, the part an engineer controls with a power supply. Inside a material they are related by

$$ B = μ_0(H + M) $$

with μ_0 = 4π×10^-7 H/m. For saturated iron, μ_0M ≈ 2.2 T: the material itself contributes a field of over two tesla, far more than the applied H of a typical electromagnet winding could produce in empty space. This is the whole economic point of magnetic materials. Iron concentrates and amplifies field, so a modest coil current can produce the tesla-scale fields that motors, generators, and transformers need.

For weakly magnetic materials the magnetization is proportional to the applied field, M = χH, where the dimensionless **magnetic susceptibility** χ measures the response. Then B = μ_0(1 + χ)H = μH, defining the permeability μ. The sign and size of χ sort materials into families.

## Diamagnetism and paramagnetism

**Diamagnetism** is universal and weak. An applied field induces currents in electron clouds that, by Lenz's law, oppose the field, so χ is negative and tiny, of order −10^-5. Water has χ ≈ −9×10^-6, copper about −9.6×10^-6. The effect is present in everything but is usually masked by stronger responses. It does not depend much on temperature, because it does not involve orienting permanent moments against thermal agitation; it is a distortion of the electron cloud itself.

**Paramagnetism** occurs when atoms carry permanent moments but interact only weakly, so thermal motion randomizes them. An applied field biases the orientations slightly, giving positive χ, typically 10^-5 to 10^-3 at room temperature. The competition is between the alignment energy μB and thermal energy k_BT. For one Bohr magneton in a 1 T field, μ_BB/k_B ≈ 0.67 K, so at 300 K the alignment is a part in several hundred at best. Quantitatively, for n moments per unit volume the Curie law gives

$$ χ = μ_0 n μ^2/(3k_BT) $$

so paramagnetic susceptibility falls as 1/T: cool the material and the same field aligns the moments more effectively. Liquid oxygen is visibly paramagnetic, clinging between the poles of a strong magnet, because the O_2 molecule has two unpaired electrons. Aluminium is weakly paramagnetic for a different reason: its conduction electrons give a small, nearly temperature-independent Pauli paramagnetism, because only electrons near the Fermi surface can flip their spins.

The numbers explain everyday experience. Apply H = 1000 A/m to a material with χ = 10^-5 and you get M = 0.01 A/m, contributing μ_0M ≈ 1.3×10^-8 T, utterly negligible beside Earth's field of about 5×10^-5 T. Weak magnetism is real physics and a superb probe of electronic structure, but it does no mechanical work. For that, moments must cooperate.

> **Misconception:** A non-magnetic material contains no magnetic moments, and a magnet's field comes from its atoms being magnetic in a way other atoms are not. In fact diamagnetism is present in all matter, many non-magnets contain large atomic moments that thermal motion randomizes, and even iron above 1043 K is merely paramagnetic. What distinguishes a magnet is cooperative alignment of moments that were there all along. A related error is treating B and H as the same field in different units: H is set by free currents, B includes the material's response M, and inside a permanent magnet B and H can even point in opposite directions.

## Worked examples

**Example 1 — Saturation magnetization of iron.** Iron has density 7870 kg/m^3 and atomic mass about 56 u, giving n ≈ 8.5×10^28 atoms/m^3. With 2.2 μ_B per atom, M_s = n × 2.2 × 9.27×10^-24 ≈ 1.7×10^6 A/m. The corresponding flux density contribution is μ_0M_s = 4π×10^-7 × 1.7×10^6 ≈ 2.2 T, matching the known saturation induction of iron. No arrangement of the same atoms can exceed this by much, because every moment is already aligned.

**Example 2 — Curie-law susceptibility.** A salt contains n = 10^28 ions/m^3, each with moment μ = 5μ_B, at T = 300 K. Then χ = μ_0nμ^2/(3k_BT) = (4π×10^-7)(10^28)(25 × (9.27×10^-24)^2)/(3 × 1.38×10^-23 × 300) ≈ 2.2×10^-3. Cooling to 3 K would raise χ a hundredfold, to about 0.22, provided the moments still do not order or saturate. This strong temperature dependence is the experimental fingerprint of paramagnetism.

**Example 3 — How aligned is aligned?** A paramagnet with μ = μ_B sits in B = 3 T at 300 K. The ratio μ_BB/(k_BT) = 0.67 × 3/300 ≈ 0.0067, so the fractional excess of moments pointing along the field is of order 0.7 percent. Even a laboratory field that feels enormous barely dents thermal disorder at room temperature, which is why permanent alignment must come from interactions between moments, not from an external field.

## Exercises

1. A material has χ = −1.2×10^-5. In an applied H = 8×10^5 A/m, find M and the change in B relative to vacuum. Is the material dia- or paramagnetic?
2. Nickel has n ≈ 9.1×10^28 atoms/m^3 and moment 0.6 μ_B per atom. Estimate its saturation magnetization and μ_0M_s.
3. A paramagnetic salt has χ = 4×10^-3 at 290 K. Assuming the Curie law, what is χ at 77 K? State one reason the real value might fall short.
4. Using χ = μ_0nμ^2/(3k_BT), find n for a material with μ = 3μ_B and χ = 10^-3 at 300 K.
5. A proton has magnetic moment 2.79 nuclear magnetons, with μ_N = 5.05×10^-27 J/T. In a 3 T field at 310 K, estimate the fractional population excess of protons aligned with the field. Why is this tiny number still enough for medical imaging?
6. Explain, using μ_BB/k_B ≈ 0.67 K at 1 T, why a refrigerator magnet cannot be made by simply exposing a paramagnetic powder to a strong field at room temperature and removing the field.

### Solutions

1. M = χH = −1.2×10^-5 × 8×10^5 = −9.6 A/m. The change in B is μ_0M ≈ −1.2×10^-5 T. Negative χ means diamagnetic: the induced magnetization opposes the field.
2. M_s = 9.1×10^28 × 0.6 × 9.27×10^-24 ≈ 5.1×10^5 A/m, and μ_0M_s ≈ 0.64 T. Nickel saturates well below iron, as its smaller atomic moment suggests.
3. χ scales as 1/T, so χ(77 K) = 4×10^-3 × 290/77 ≈ 1.5×10^-2. It may fall short because interactions between moments, crystal-field splitting, or the onset of magnetic ordering invalidate the independent-moment assumption at low temperature.
4. Rearranging, n = 3k_BTχ/(μ_0μ^2) = 3(1.38×10^-23)(300)(10^-3)/[(4π×10^-7)(9 × (9.27×10^-24)^2)] ≈ 1.3×10^28 m^-3, a plausible atomic density.
5. μ = 2.79 × 5.05×10^-27 ≈ 1.41×10^-26 J/T. The fraction is about μB/(k_BT) = 1.41×10^-26 × 3/(1.38×10^-23 × 310) ≈ 9.9×10^-6, roughly ten parts per million. Imaging works because a cubic millimetre of water contains about 6.7×10^19 protons, so even ten parts per million is about 6.7×10^14 net aligned spins, a detectable macroscopic moment.
6. At 300 K the alignment energy of one moment in even a 1 T field is about 0.67 K worth of thermal energy, over 400 times too small to hold alignment. Once the field is removed, thermal agitation randomizes the moments almost immediately. A permanent magnet needs internal interactions that lock moments together, the subject of the next topic.

## Essay prompts

1. Distinguish B, H, and M physically, not just by units. Give one situation where B and H point in opposite directions and explain how that is consistent with B = μ_0(H + M).
2. Diamagnetism is universal yet rarely noticed, while paramagnetism is conditional yet easy to detect in liquid oxygen. Explain both facts from the microscopic mechanisms and the temperature dependence of each.
