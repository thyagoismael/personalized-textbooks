# Topic 4 — The Four Fundamental Forces

Everything that happens, happens through four interactions: gravity, electromagnetism, the weak force, and the strong force. In quantum language each force is mediated by carrier particles exchanged between the interacting bodies, and the properties of the carrier — its mass, charge, and coupling strength — determine the force's range and power. This topic compares the four quantitatively: who feels them, what carries them, how far they reach, and how strong they are. The comparison explains everyday experience (why gravity rules planets but not atoms, why nuclei hold together, why some decays are slow) and sets up the unification story of Topic 5.

## The four interactions at a glance

| Force | Carrier | Carrier mass | Range | Relative strength |
|---|---|---|---|---|
| Strong | gluon (8 types) | 0 | about 10^(−15) m between hadrons | 1 |
| Electromagnetic | photon | 0 | infinite | about 10^(−2) |
| Weak | W^(+), W^(−), Z^0 | 80.4, 91.2 GeV/c^2 | about 10^(−18) m | about 10^(−6) in decays |
| Gravity | graviton (hypothetical) | 0 | infinite | about 10^(−38) |

Relative strengths depend on the process and energy, so treat the last column as an order-of-magnitude guide at particle scales. The strong force acts only on colored objects, quarks and gluons; electromagnetism on charged objects; the weak force on all quarks and leptons; gravity on everything with energy. That last universality, combined with infinite range and purely attractive character for ordinary matter, is why the weakest force dominates the large-scale universe: charges cancel, masses add.

## Range and carrier mass

A force mediated by a particle of mass m has a characteristic range set by the uncertainty principle. Borrowing energy ΔE ≈ m c^2 for a virtual carrier is allowed for a time Δt ≈ ħ/(m c^2), in which light travels:

$$ R ≈ ħ/(m c) = ħc/(m c^2) $$

For the pion, the effective carrier of the residual strong force between nucleons, R ≈ 197 MeV·fm / 140 MeV ≈ 1.4 fm, matching the size of nuclei and the range of nuclear forces. For the W boson, R ≈ 197 MeV·fm / 80,400 MeV ≈ 0.0025 fm = 2.5 × 10^(−18) m, a thousand times smaller than a proton: the weak force is a contact interaction for almost all purposes. Massless carriers, photon and gluon and hypothetical graviton, give infinite range in principle. The gluon is the exception that tests the rule: its force between colored objects does not fade with distance but grows, confining color, so the strong force between color-neutral hadrons is only a short-range residue, like the van der Waals force between neutral atoms. Topic 6 develops this.

The potential energy of a Yukawa force has the form:

$$ V(r) = −(g^2/(4π r)) e^(−r/R) $$

a Coulomb-like 1/r law cut off exponentially beyond R. Electromagnetism is the R → ∞ limit. Gravity, in Newton's form, is another 1/r potential, with coupling set by mass instead of charge.

## Strengths: couplings

Each force has a dimensionless coupling measuring its strength. Electromagnetism's is the fine-structure constant:

$$ α = e^2/(4π ε_0 ħ c) ≈ 1/137.036 $$

The strong coupling α_s is about 0.118 at the Z mass and grows toward low energies, reaching order 1 at hadronic scales — hence "strong". The weak coupling g ≈ 0.65 corresponds to α_w = g^2/(4π) ≈ 0.034, actually larger than α; the weak force looks weak in decays only because the W and Z masses suppress low-energy processes. Gravity's coupling for two protons, G m_p^2/(ħc) ≈ 5.9 × 10^(−39), is absurdly small. Comparing forces between two protons at short range, gravity to electromagnetism is about 8 × 10^(−37): electromagnetism wins by 36 orders of magnitude, yet a whole planet's gravity holds you down because its charges cancel to better than one part in 10^(18) while its mass adds coherently.

Couplings are not constants of nature in the naive sense: they run with energy, because virtual particle pairs screen or antiscreen charge. The electromagnetic α grows slowly with energy, from 1/137 at low energy to about 1/128 at the Z mass. The strong α_s falls with energy — asymptotic freedom — which is why quarks inside a proton struck hard behave almost freely. Running couplings make unification testable: extrapolate the three gauge couplings to high energy and ask whether they meet.

## What each force does

**Strong:** binds quarks into hadrons and, residually, nucleons into nuclei, overcoming proton–proton Coulomb repulsion. It conserves flavour: it cannot turn a down quark into an up quark, so it cannot cause beta decay.

**Electromagnetic:** binds electrons to nuclei, hence all chemistry, light, and electronics. It conserves flavour and parity. It mediates π^0 → γγ in 8.4 × 10^(−17) s.

**Weak:** the only force that changes flavour — down to up in beta decay, strange to up in kaon decay, muon to electron. It alone violates parity, acting only on left-handed particles (Topic 5). It is responsible for radioactive beta decay, for the Sun's slow proton–proton fusion step, and therefore for the Sun's long lifetime: the weak bottleneck in p + p → d + e^(+) + ν_e throttles stellar burning to billions of years.

**Gravity:** governs orbits, stars, galaxies, and cosmic expansion. In general relativity it is spacetime curvature, not a force in Newton's sense, and its quantum carrier, the graviton, remains hypothetical: no quantum theory of gravity is experimentally confirmed, and gravity is not part of the Standard Model.

A useful discipline is to ask, for any process, which forces are allowed to mediate it. Selection rules do the sorting. A decay that changes flavour must be weak, however slow. A decay that conserves flavour and has enough energy will proceed by the strongest available route, which is why strong decays finish in 10^(−23) s, electromagnetic decays in 10^(−16) s or so, and weak decays anywhere from 10^(−13) s to years. Lifetimes are therefore diagnostics: measure how long a particle lives and you learn which force was permitted to kill it. The same logic governs production. Colliders produce strongly interacting particles copiously, electromagnetic pairs moderately, and weak bosons rarely, in proportions set by the couplings and masses above. Force hierarchy is not an abstract table; it is the reason detectors see jets everywhere, photons often, and W bosons as precious events reconstructed one by one.

> **Misconception:** The weak force is weak because its coupling is tiny. Its coupling is comparable to electromagnetism's; low-energy weakness comes from the enormous W and Z masses, which strangle the propagator at energies far below 80 GeV. At collider energies near 100 GeV, weak and electromagnetic processes occur at similar rates. A companion error: gravity is strong because it holds planets. Per particle it is the feeblest interaction known; it dominates only through coherence, infinite range, and the absence of negative mass to cancel it.

## Worked examples

**Example 1 — Range of the weak force.** Using R ≈ ħc/(m c^2) with m_W c^2 = 80.4 GeV: R = 197 MeV·fm / 80,400 MeV = 2.45 × 10^(−3) fm = 2.45 × 10^(−18) m. A beta-decaying nucleus is about 10^(−14) m across, ten thousand times larger, so the weak interaction is effectively point-like inside it — which is why Fermi's original contact theory of beta decay worked so well.

**Example 2 — Gravity versus electricity.** Compare gravitational and electrostatic forces between two protons. F_g/F_e = G m_p^2 / (k_e e^2), with k_e e^2 = 2.307 × 10^(−28) J·m and G m_p^2 = 6.674 × 10^(−11) × (1.673 × 10^(−27))^2 = 1.868 × 10^(−64) in SI units. The ratio is 8.1 × 10^(−37). To make gravity win, assemble about 10^(36) protons with their electrons nearby but charge-neutral overall: that is roughly a planetary mass, which is the point.

**Example 3 — Why nuclei need the strong force.** Two protons 2 fm apart repel electrically with potential energy k_e e^2/r. Using k_e e^2 = α ħc = 197/137 MeV·fm ≈ 1.44 MeV·fm, the repulsion is 1.44/2 = 0.72 MeV. Nuclear binding is about 8 MeV per nucleon, so the residual strong attraction must supply roughly ten times the Coulomb repulsion at this distance — and it does, but only within its 1–2 fm range, which is why very heavy nuclei, where Coulomb repulsion grows as Z^2 while strong binding grows only with neighbours, eventually fission.

## Exercises

1. Estimate the range of a force mediated by a hypothetical particle of mass 1 GeV/c^2, and of mass 1 eV/c^2. Comment on the second.
2. Compute α_w = g^2/(4π) for g = 0.65 and compare with α = 1/137. Why then is neutron decay slow, with lifetime about 880 s?
3. The π^0 decays electromagnetically in 8.4 × 10^(−17) s; the charged pion decays weakly in 2.6 × 10^(−8) s. Compute the ratio of lifetimes and explain it by force, not mass.
4. Two electrons 1 nm apart: compute electrostatic potential energy in eV using k_e e^2 = 1.44 eV·nm, and the gravitational potential energy, and their ratio.
5. Which forces act on: a neutrino, a neutron, an electron, a gluon? List all that apply to each.
6. α_s falls from about 0.5 at 1 GeV to 0.118 at 91 GeV. A student concludes the strong force is weaker than electromagnetism at high energy. Correct or refute, using α at 91 GeV ≈ 1/128.

### Solutions

1. R = 197 MeV·fm/1000 MeV ≈ 0.20 fm = 2.0 × 10^(−16) m. For 1 eV/c^2: R = 197 × 10^6 eV·fm / 1 eV = 1.97 × 10^8 fm ≈ 0.20 μm. Light mediators mean long-range forces; a 1 eV mediator would produce a force across atomic distances, tightly constrained by experiment.
2. α_w = 0.4225/12.57 ≈ 0.0336, about 4.6 times α. Neutron decay is slow because the available energy is only 0.79 MeV, far below m_W c^2, so the amplitude carries a suppression factor of order (E/m_W c^2)^2, and phase space is tiny.
3. Ratio = 2.6 × 10^(−8)/8.4 × 10^(−17) ≈ 3.1 × 10^8. The masses are nearly equal; the difference is that π^0 → γγ is electromagnetic while π^(+) decay must change flavour through the weak force.
4. Electrostatic: 1.44 eV. Gravitational: −G m_e^2/r = −6.674 × 10^(−11) × (9.11 × 10^(−31))^2/10^(−9) ≈ −5.5 × 10^(−71) J ≈ −3.5 × 10^(−52) eV. Ratio about 4 × 10^(51). Gravity is irrelevant inside atoms.
5. Neutrino: weak and gravity. Neutron: all four (strong via its quarks, electromagnetic via its magnetic moment and charge distribution, weak, gravity). Electron: electromagnetic, weak, gravity. Gluon: strong and gravity; it carries color but no electric charge, and does not couple directly to the weak force.
6. Refute. α_s = 0.118 at 91 GeV still exceeds α ≈ 0.0078 by a factor of about 15. Asymptotic freedom weakens the strong force at high energy but does not make it weaker than electromagnetism at any reached scale; the couplings approach each other only near 10^(16) GeV in extrapolation.

## Essay prompts

1. Explain, quantitatively, how the weakest force comes to govern planets and galaxies while the strongest is invisible beyond a femtometre. Use range, carrier mass, charge cancellation, and confinement.
2. The Sun shines for billions of years because of the weak force. Trace that claim: which reaction is the bottleneck, why only the weak force can do it, and what would change if the W mass were ten times smaller?
