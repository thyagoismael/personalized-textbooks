# Topic 2 — Ferromagnetism, Exchange, and the Curie Temperature

Heat a magnet strongly enough and it stops being a magnet. For iron the change is abrupt at 1043 K, the **Curie temperature** T_c: below it the material can carry a large spontaneous magnetization with no applied field at all, above it the same material is an ordinary paramagnet whose moments thermal motion keeps random. Cool it back down in zero field and magnetism returns, though not necessarily pointing the way it did before. This is a phase transition, as real as freezing, and explaining it requires confronting a quantitative puzzle: the obvious force between neighbouring atomic magnets is far too weak to hold them in line at room temperature.

## The puzzle: dipole forces are too weak

Two neighbouring moments of size μ_B separated by an atomic spacing of about 2.5×10^-10 m interact through their dipole fields with an energy of order (μ_0/4π)μ_B^2/r^3 ≈ 10^-7 × (9.27×10^-24)^2/(2.5×10^-10)^3 ≈ 5×10^-25 J. Expressed as a temperature, dividing by k_B, that is about 0.04 K. If dipole forces were all that aligned the moments, iron would order only below a twentieth of a kelvin, not at 1043 K. Something roughly ten thousand times stronger must be at work, and it is not magnetic in origin at all.

## Exchange: electrostatics plus the exclusion principle

The aligning interaction is the **exchange interaction**, a quantum-mechanical effect with no classical analogue. Two electrons cannot occupy the same quantum state. If their spins are parallel, the spin part of their joint wavefunction is symmetric, so the spatial part must be antisymmetric, which keeps the electrons apart on average and lowers their electrostatic repulsion energy. If their spins are antiparallel, the spatial wavefunction can be symmetric, the electrons approach more closely, and repulsion costs more. The energy difference between parallel and antiparallel alignment, the exchange energy, is therefore set by electrostatic energies, electron-volts rather than the micro-electron-volts of dipole coupling. Depending on the material, exchange can favour parallel alignment, giving ferromagnetism, or antiparallel alignment, giving antiferromagnetism, in which neighbouring moments cancel and there is no net magnetization despite strong ordering. Manganese oxide and chromium are classic antiferromagnets; their ordering temperatures are called Néel temperatures.

A useful fiction is the Weiss molecular field: pretend each moment feels an effective field proportional to the magnetization of its neighbours, B_eff = λM, with λ a large constant. For iron, matching T_c = 1043 K requires an effective field of order k_BT_c/μ_B ≈ 1550 T. No laboratory magnet approaches that, yet exchange supplies it internally, for free, at every atom. The fiction works because the real interaction, whatever its origin, does act like a field that grows with the alignment of the surroundings, creating positive feedback: alignment produces field, field produces more alignment.

## Spontaneous magnetization and the phase transition

Below T_c the feedback sustains a **spontaneous magnetization** M_s(T) even at zero applied field. At low temperature M_s is nearly the full saturation value from Topic 1; as temperature rises, thermal fluctuations tilt moments away from the common direction and M_s falls, slowly at first, then steeply, vanishing continuously at T_c. Near T_c, mean-field theory predicts M_s proportional to (T_c − T)^(1/2), and experiments give an exponent close to 0.36 rather than 0.5, a reminder that fluctuations near a critical point defeat simple mean-field pictures while the qualitative story survives.

Above T_c the material is paramagnetic, but not with the simple Curie law of independent moments. The susceptibility follows the **Curie–Weiss law**:

$$ χ = C/(T − T_c) $$

The denominator shows the memory of ordering: as T approaches T_c from above, χ grows without bound, because the material is on the verge of aligning spontaneously and a tiny field tips it over. Fitting measured χ above T_c and extrapolating 1/χ to zero is a standard way to measure T_c. For an antiferromagnet the same formula holds with a negative intercept, χ = C/(T + θ), the sign revealing that interactions favour cancellation rather than alignment.

Representative Curie temperatures: gadolinium 294 K, just below room temperature, which is why it is used in magnetic refrigeration prototypes; nickel 627 K; iron 1043 K; cobalt 1388 K, the highest of the common elements. Alloys and compounds extend the list: magnetite, the mineral lodestone known since antiquity, orders at 858 K. A permanent magnet used near its Curie temperature weakens reversibly as M_s(T) falls, and heating past T_c erases its magnetization pattern entirely, a fact exploited when demagnetizing tools and a hazard in motors that overheat.

## Why only a few materials are ferromagnetic

Ferromagnetism needs two conditions at once. Atoms must carry moments, which requires partially filled d or f shells, and exchange between neighbours must favour parallel alignment, which depends sensitively on atomic spacing and band structure. Most elements fail one condition or the other. In metals the fuller picture is band theory: exchange splits the energies of spin-up and spin-down electron bands, so one band fills more than the other and the imbalance is the magnetization. The non-integer moments of iron, cobalt, and nickel (2.2, 1.7, 0.6 μ_B) are natural in this picture, because they count an imbalance of band populations, not whole unpaired electrons on isolated atoms. The same band picture explains why alloying can tune magnetization smoothly, and why some alloys of individually non-ferromagnetic elements can order while some compounds of iron cannot.

> **Misconception:** Ferromagnetism is caused by atomic magnets attracting each other into alignment, like tiny compass needles. The dipole interaction between neighbouring moments corresponds to about 0.04 K, four orders of magnitude too weak to explain ordering at 1043 K. The true cause is exchange, an electrostatic energy difference enforced by the Pauli exclusion principle. A second misconception is that a ferromagnet below T_c is automatically a useful magnet: spontaneous magnetization exists inside regions called domains, and if the domains point in cancelling directions the sample as a whole can be unmagnetized. That is the subject of the next topic.

## Worked examples

**Example 1 — Dipole energy versus Curie temperature.** For moments μ_B at spacing 3×10^-10 m, the dipole energy scale is (μ_0/4π)μ_B^2/r^3 = 10^-7 × 8.6×10^-47/2.7×10^-29 ≈ 3.2×10^-25 J, or about 0.023 K after dividing by k_B. Iron orders at 1043 K, roughly 45,000 times higher. Dipole coupling cannot be the mechanism; exchange must supply an energy per atom of order k_BT_c ≈ 1.4×10^-20 J ≈ 0.09 eV.

**Example 2 — Curie–Weiss susceptibility.** A ferromagnet has Curie constant C = 1.2 K (in the dimensionless-χ convention χ = C/(T − T_c)) and T_c = 600 K. At T = 660 K, χ = 1.2/60 = 0.020. At T = 606 K, χ = 1.2/6 = 0.20, ten times larger for a 54 K approach toward T_c. The divergence signals the approaching transition, where the linear relation M = χH itself eventually fails because even a small field produces large magnetization.

**Example 3 — Spontaneous magnetization near T_c.** Using the mean-field scaling M_s(T)/M_s(0) ≈ (1 − T/T_c)^(1/2) as a rough guide, iron at 900 K with T_c = 1043 K has (1 − 900/1043) = 0.137, whose square root is 0.37. So at 900 K iron retains only about 37 percent of its low-temperature spontaneous magnetization in this approximation; the measured fraction is somewhat higher because the true exponent is smaller than 1/2, but the steep collapse near T_c is real and is why high-temperature magnets are a materials challenge.

## Exercises

1. Estimate the dipole interaction temperature for moments of 2μ_B at spacing 2×10^-10 m, and compare with a Curie temperature of 1000 K.
2. A material obeys χ = C/(T − T_c) with C = 0.90 K and T_c = 750 K. Find χ at 800 K and at 760 K. What happens as T approaches 750 K from above, and why can χ not literally become infinite in a measurement?
3. Measured values of 1/χ for a sample are 40 at 700 K and 20 at 650 K (χ dimensionless). Assuming the Curie–Weiss law, find T_c and C.
4. Gadolinium has T_c = 294 K. Explain why a gadolinium sample at 320 K is not ferromagnetic, why it is nevertheless strongly attracted to a magnet, and what changes on cooling to 280 K.
5. The exchange field estimate for iron was about 1550 T. What alignment energy, in electron-volts, does a moment of 2.2 μ_B gain in such a field? Compare with k_BT_c in electron-volts.
6. An antiferromagnet has Néel temperature 300 K and obeys χ = C/(T + θ) with θ = 400 K above the transition. Explain the physical meaning of the positive θ in the denominator and why the net magnetization below 300 K is approximately zero despite strong ordering.

### Solutions

1. Energy scale (μ_0/4π)(2μ_B)^2/r^3 = 10^-7 × 4 × 8.6×10^-47/8×10^-30 ≈ 4.3×10^-24 J, which divided by k_B is about 0.31 K. This is over 3000 times smaller than 1000 K, so dipole forces cannot explain the ordering.
2. At 800 K, χ = 0.90/50 = 0.018. At 760 K, χ = 0.90/10 = 0.090. As T approaches T_c, χ grows rapidly because the material is near spontaneous alignment. In practice M saturates at M_s, so the linear definition χ = M/H stops describing the response; finite field and fluctuations round off the divergence.
3. 1/χ = (T − T_c)/C is linear in T with slope 1/C. Slope = (40 − 20)/(700 − 650) = 0.40 per kelvin, so C = 2.5 K. Then 20 = (650 − T_c)/2.5 gives 650 − T_c = 50, so T_c = 600 K.
4. At 320 K, above T_c, thermal motion defeats exchange alignment and there is no spontaneous magnetization. But χ = C/(T − T_c) is large because T − T_c is only 26 K, so an applied field induces substantial magnetization: strong paramagnetic attraction. Cooling to 280 K, below T_c, spontaneous magnetization appears and the sample becomes ferromagnetic.
5. Energy = μB = 2.2 × 9.27×10^-24 × 1550 ≈ 3.2×10^-20 J. Dividing by e = 1.602×10^-19 gives about 0.20 eV. Meanwhile k_BT_c = 1.38×10^-23 × 1043 ≈ 1.44×10^-20 J ≈ 0.090 eV. They agree to order of magnitude, as they must, since the field estimate was built from k_BT_c/μ_B; factors of order unity depend on the moment size used.
6. The form χ = C/(T + θ) is the Curie–Weiss law with a negative ordering temperature, meaning interactions favour antiparallel neighbours: an applied field must fight the internal preference for cancellation, so χ is reduced. Below the Néel temperature the moments order strongly but in two cancelling sublattices, so the net M is near zero even though each sublattice is fully magnetized.

## Essay prompts

1. Explain why the dipole interaction cannot cause ferromagnetism, and give a qualitative account of exchange that makes clear why it is electrostatic in energy scale but quantum-mechanical in origin.
2. The Curie–Weiss law diverges at T_c. Explain what physical change the divergence announces, how spontaneous magnetization grows below T_c, and why measured critical exponents differ from mean-field predictions.
