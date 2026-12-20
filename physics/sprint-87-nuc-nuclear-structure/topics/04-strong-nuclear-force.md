# Topic 4 — The Strong Nuclear Force

Protons repel each other electrically. Two protons 2 fm apart repel with a Coulomb potential energy of about 0.72 MeV, and in a uranium nucleus the total electrostatic repulsion amounts to roughly 960 MeV — more than half the total binding energy. Yet nuclei exist. Something must attract nucleons to one another strongly enough to overcome this repulsion, act between neutrons as well as protons (neutrons have no charge, yet they bind), and yet not crush nuclei to ever-higher density as they grow. That something is the **strong nuclear force**, the residual effect of the fundamental strong interaction between quarks. This topic characterizes it: its strength, range, saturation, and symmetries.

## Strength and range

At separations of about 1–2 fm, the nuclear attraction between two nucleons corresponds to a potential well tens of MeV deep — far stronger than the Coulomb repulsion at the same distance (about 1.44 MeV at 1 fm, from ke²/r with ke² = 1.44 MeV·fm). But the attraction fades rapidly: beyond about 2.5–3 fm it is negligible. Compare gravity and electromagnetism, whose 1/r² forces reach across the universe. The nuclear force is a short-range force, felt only between near neighbors.

Short range suggests a massive exchange particle, by the uncertainty principle. In Yukawa's 1935 theory, nucleons exchange **pions** (mass about 140 MeV/c²), and the range is set by the pion's Compton wavelength:

$$ range ≈ ħc/(m_π c²) = 197.3 \text{ MeV·fm} / 140 \text{ MeV} ≈ 1.4 \text{ fm} $$

matching observation. The corresponding potential has the Yukawa form V(r) ∝ −(e^(−r/R))/r with R ≈ 1.4 fm: exponentially cut off beyond a few femtometres. Pions were discovered in 1947, a triumph of the theory. The modern picture goes deeper: pions are themselves quark–antiquark bound states, and the nucleon–nucleon force is the residual interaction between color-neutral nucleons, analogous to the van der Waals force between electrically neutral atoms. The fundamental strong interaction, mediated by gluons between quarks, does not fade with distance in the same way — it confines quarks permanently — but its leftover between nucleons is short-ranged because nucleons carry no net color charge.

At very short range, below about 0.5 fm, the nucleon–nucleon force turns strongly repulsive: nucleons have a hard core and resist being pushed into each other. This repulsion, together with the Pauli principle, keeps nuclear density finite. A schematic potential — repulsive core, attractive well of depth roughly 40–50 MeV around 1 fm, tail dying by 3 fm — captures the essentials, though the real force also depends on the relative spin and orientation of the two nucleons (a tensor component), which is why the deuteron has the particular spin-1 state it does and no bound spin-0 state.

## Saturation

Because the force is short-ranged, a nucleon interacts appreciably only with its nearest neighbors, roughly 6–12 of them in the nuclear interior, no matter how large the nucleus grows. Adding more nucleons far away does not deepen the binding of those already present. This is **saturation**, and it explains two facts from earlier topics at once: constant density (Topic 2) and binding energy roughly proportional to A (Topic 3). If the force were long-ranged like gravity, binding would scale as A² and density would grow with A. Instead B ≈ (8 MeV) × A for medium nuclei, the signature of neighbor-only binding, exactly as in a liquid where each molecule binds to its immediate surroundings.

Saturation also explains why the deuteron is so weakly bound (2.22 MeV) while helium-4 is tight (28.3 MeV). In the deuteron each nucleon has one neighbor; in helium-4 each nucleon neighbors the other three. And it explains why there is no bound dineutron or diproton: the proton–neutron attraction in the spin-1 channel is just strong enough to bind, while the neutron–neutron and proton–proton attractions in the available (spin-0) channel fall just short — the diproton additionally fights Coulomb repulsion. The universe is delicately balanced here: a slightly stronger force would bind diprotons and change stellar burning completely.

## Charge independence and isospin

To a good approximation, the nuclear force does not care whether a nucleon is a proton or a neutron. The proton–proton, neutron–neutron, and proton–neutron attractions are nearly equal once electromagnetic effects are subtracted. This **charge independence** suggests treating proton and neutron as two states of one particle, the nucleon, distinguished by a quantum number called **isospin**: proton is isospin-up, neutron is isospin-down, in analogy with spin. The strong force is (approximately) invariant under rotations in isospin space.

Isospin explains mirror nuclei: pairs such as H-3 (1 proton, 2 neutrons) and He-3 (2 protons, 1 neutron) have nearly identical nuclear structure and binding, differing mainly by the extra Coulomb repulsion in He-3 (binding energies 8.48 vs 7.72 MeV; the 0.76 MeV difference is mostly electrostatic). It also underlies the symmetry energy of Topic 5: because protons and neutrons fill separate Pauli ladders, a large imbalance N ≠ Z forces some nucleons into higher states, costing energy — one reason stable nuclei keep N and Z within a factor of about 1.5 of each other.

## Competing with Coulomb repulsion

The fate of heavy nuclei is a contest between saturating attraction (∝ A) and non-saturating Coulomb repulsion (∝ Z²/A^(1/3)). The Coulomb energy of a uniformly charged sphere is (3/5)(Z²e²/(4πε₀R)), which with R = 1.2A^(1/3) fm becomes about 0.72 Z²/A^(1/3) MeV. For uranium-238: 0.72 × 92²/6.20 ≈ 980 MeV (using Z(Z−1) instead of Z² gives about 965 MeV). Every additional proton added to a heavy nucleus repels all 92 already present, while gaining attraction only from its few neighbors. This is why stable nuclei become increasingly neutron-rich (neutrons add attraction without repulsion), why B/A declines beyond iron, and why no stable nuclei exist beyond lead: past Z = 82 the Coulomb term makes alpha decay energetically profitable, and past about Z = 92 fission barriers shrink toward instability. The strong force wins locally; electrostatics wins globally, given enough protons.

> **Misconception:** The strong force is simply "the strongest force, so it should dominate everything," or that neutrons are the "glue" holding protons together. Neutrons are not glue; protons attract each other through the same nuclear force as neutrons do, and a hypothetical nucleus of protons alone fails because of Coulomb repulsion plus the weakness of the spin-0 channel, not because glue is missing. And strength at 1 fm is irrelevant at 1 m: the force's short range confines its kingdom to the nucleus, leaving gravity and electromagnetism to rule large scales.

## Worked examples

**Example 1.** Estimate the Coulomb potential energy of two protons whose centers are 1.5 fm apart, and compare with a typical nuclear well depth of 40 MeV.
U = ke²/r = 1.44 MeV·fm/1.5 fm = 0.96 MeV. The nuclear attraction at this separation is tens of times larger, so proton pairs inside nuclei are bound despite repelling electrically.

**Example 2.** Yukawa estimated the exchange-particle mass from the force range R ≈ 1.5 fm before pions were known. Reproduce his estimate.
m c² ≈ ħc/R = 197.3 MeV·fm/1.5 fm ≈ 132 MeV, so m ≈ 132 MeV/c², about 260 electron masses. The actual pion masses are 135 MeV/c² (neutral) and 140 MeV/c² (charged) — a prediction accurate to a few percent from one length scale.

**Example 3.** Estimate the Coulomb energy of a lead-208 nucleus (Z = 82) treated as a uniform sphere, using 0.72 Z(Z−1)/A^(1/3) MeV.
A^(1/3) = 5.93. Energy = 0.72 × 82 × 81/5.93 = 0.72 × 1120 = 806 MeV. Total binding is 1636 MeV, so without Coulomb repulsion lead would be bound by roughly 2440 MeV, or 11.7 MeV per nucleon.

## Exercises

1. Two protons are 3.0 fm apart. Compute their Coulomb potential energy. At this separation the nuclear force is already weak; what does that imply for how nuclei hold together?
2. If the pion mass were twice as large, what would the range of the nuclear force be? Qualitatively, how would nuclei change?
3. Estimate the Coulomb energy of iron-56 (Z = 26) with the formula of Example 3, and express it as a fraction of the total binding energy, 492 MeV. Compare with lead's fraction.
4. Mirror nuclei H-3 and He-3 differ in binding by 0.76 MeV. Estimate the Coulomb energy of the two protons in He-3 if their mean separation is about 1.9 fm, and comment.
5. Suppose the nuclear force were long-ranged, with every nucleon attracting every other with pair energy −1 MeV. Compute the total binding for A = 10, 50, and 200, and the B/A in each case. Contrast with reality.
6. The deuteron binding is 2.22 MeV, yet the potential well is tens of MeV deep. Explain how a deep well can produce a weakly bound state. (Hint: zero-point kinetic energy in a narrow well.)

### Solutions

1. U = 1.44/3.0 = 0.48 MeV. Nucleons more than about 2.5 fm apart barely attract; binding comes from each nucleon sitting within range of several neighbors at once, not from long-range pull across the nucleus. This is saturation in action.
2. Range halves to about 0.7 fm. Nucleons would need to be closer to bind; nuclei would be smaller and denser or, if the repulsive core stayed, might bind far more weakly or not at all beyond the lightest systems. Detailed outcomes need calculation, but chemistry and stars would be unrecognizable.
3. A^(1/3) = 3.83. Coulomb energy = 0.72 × 26 × 25/3.83 = 0.72 × 169.7 = 122 MeV, which is 122/492 = 25 percent of binding. For lead, 806/1636 = 49 percent. The Coulomb share doubles from iron to lead — the trend that ends stability.
4. U = 1.44/1.9 = 0.76 MeV. It matches the binding difference exactly at this crude level, supporting charge independence: the nuclear parts of the two mirror nuclei are essentially identical, and electrostatics accounts for the difference.
5. Number of pairs = A(A−1)/2. A = 10: 45 pairs, B = 45 MeV, B/A = 4.5 MeV. A = 50: 1225 pairs, B/A = 24.5 MeV. A = 200: 19,900 pairs, B/A = 99.5 MeV. Real B/A stays near 8 MeV. Long-range attraction would make heavy nuclei enormously bound and dense; saturation prevents this.
6. Confining a nucleon to a well about 2 fm wide gives zero-point kinetic energy of order ħ²/(2m(Δx)²): with ħc = 197 MeV·fm, mc² = 939 MeV, Δx ≈ 1 fm, this is (197)²/(2 × 939 × 1) ≈ 21 MeV. Most of the well depth is spent on kinetic energy of confinement, leaving only 2.22 MeV of net binding. Shallow net binding from a deep, narrow well is normal quantum mechanics.

## Essay prompts

1. Saturation is the organizing principle of nuclear structure. Trace its consequences for density, binding energy scaling, the liquid-drop model, and the non-existence of arbitrarily large stable nuclei, contrasting each with a gravitationally bound system.
2. Charge independence and isospin treat proton and neutron as one particle in two states. Explain the evidence from mirror nuclei, where the symmetry is broken, and why an approximate symmetry can still be scientifically valuable.
