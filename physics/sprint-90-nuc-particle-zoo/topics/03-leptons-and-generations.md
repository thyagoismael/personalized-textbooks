# Topic 3 — Leptons and Generations

Leptons are the other half of matter. Where quarks are confined and never seen alone, leptons travel freely, leave tracks, and include the electron, the particle that makes chemistry. There are six: three charged leptons — electron, muon, tau — and three neutrinos, one partnered with each. Together with the six quarks they form three generations, each generation a heavier copy of the pattern of the first. Why three generations exist, why their masses span six orders of magnitude, and why neutrinos have mass at all are among the deepest open questions in the Standard Model. This topic lays out the family and the evidence for its structure.

## The charged leptons

| Lepton | Symbol | Charge (e) | Mass (MeV/c^2) | Lifetime |
|---|---|---|---|---|
| electron | e | −1 | 0.511 | stable |
| muon | μ | −1 | 105.66 | 2.197 × 10^(−6) s |
| tau | τ | −1 | 1776.86 | 2.90 × 10^(−13) s |

All three have spin 1/2, no color, and identical interactions except for mass. The muon is a heavy electron: it forms atoms, ionizes matter, and decays as μ^(−) → e^(−) + anti-neutrino_e + neutrino_μ. Its discovery in cosmic rays in 1936 provoked the remark "Who ordered that?" — the first generation seemed complete without it. The tau, found in 1975, is heavy enough to decay into hadrons as well as leptons. The electron is stable because it is the lightest charged particle: charge conservation leaves it nothing lighter to decay into. Lifetime experiments bound its decay time above 10^(28) years.

Mass controls lifetime. Weak decay rates grow roughly as the fifth power of the decaying particle's mass, a scaling visible in the table: the muon is 207 times heavier than the electron and decays in microseconds; the tau is 17 times heavier than the muon and decays about ten million times faster still, though hadronic channels complicate the exact comparison. A particle's mass is, among other things, a clock setting.

## Neutrinos: nearly nothing, in enormous numbers

Each charged lepton has a neutrino partner: ν_e, ν_μ, ν_τ, electrically neutral, interacting only through the weak force (and gravity). A neutrino can cross the Earth with a small probability of interacting; detectors therefore need kilotons of target material and count rare flashes. Yet neutrinos are among the most abundant particles in the universe: the cosmic neutrino background holds about 336 per cubic centimetre, a relic of the early universe, and the Sun pours roughly 6 × 10^(10) solar neutrinos through every square centimetre of Earth each second. You are transparent to almost all of them.

Neutrinos were invented to save energy conservation. In beta decay the emitted electron has a continuous energy spectrum, not the fixed energy a two-body decay requires; Wolfgang Pauli proposed in 1930 that an invisible neutral particle carries the balance. It took until 1956 to detect the antineutrino directly, beside a nuclear reactor, through anti-ν_e + p → n + e^(+). The delay measures the weakness of the weak force.

## Lepton flavour and its violation

Decays respect separate lepton numbers to excellent precision at ordinary energies: electron lepton number, muon lepton number, and tau lepton number are each conserved in every observed decay. The muon decays to an electron plus one neutrino of each relevant type, never to e + γ, which would violate muon and electron flavour separately; searches bound that branching ratio below about 10^(−13). But flavour is not perfectly conserved. Neutrinos **oscillate**: a ν_μ produced in the atmosphere or an accelerator arrives partly as ν_τ or ν_e, with a probability that oscillates with distance over energy, L/E. Oscillation requires the flavour states to be mixtures of mass states with different masses, so neutrinos have mass — tiny mass, with the heaviest at least about 0.05 eV/c^2 from the atmospheric oscillation scale Δm^2 ≈ 2.5 × 10^(−3) eV^2/c^4, and the sum of all three below about 0.12 eV/c^2 from cosmology. The original Standard Model assumed massless neutrinos; oscillation, established in 1998–2002 and honoured by the 2015 Nobel Prize, is confirmed physics beyond that original model, accommodated by adding small mass terms whose origin is unknown.

The oscillation probability in a two-flavour approximation is:

$$ P = sin^2(2θ) sin^2(1.27 Δm^2 L / E) $$

with Δm^2 in eV^2/c^4, L in km, and E in GeV. The mixing angles θ are large for neutrinos — near maximal for the atmospheric sector — in striking contrast to the small quark mixing angles of Topic 5.

## Generations: the pattern and the puzzle

Matter repeats in three generations:

| Generation | Quarks | Leptons |
|---|---|---|
| 1 | up, down | electron, ν_e |
| 2 | charm, strange | muon, ν_μ |
| 3 | top, bottom | tau, ν_τ |

Ordinary matter uses only generation 1. Generations 2 and 3 are unstable and appear in cosmic rays, accelerators, and the early universe. Why three? The number is measured, not explained: the Z boson decay width counts light neutrino species, giving 2.984 ± 0.008, so exactly three neutrinos light enough to appear in Z decay exist. A fourth generation with a light neutrino is excluded; a fourth with a very heavy neutrino is squeezed by Higgs and precision data to near impossibility. The Standard Model takes the number three as an input. So is the mass pattern: charged-lepton masses 0.511, 105.66, 1776.86 MeV/c^2 follow no known formula, and neither do the quark masses. The model describes the generations beautifully and explains none of their replication. That gap — flavour physics — is a prime hunting ground for deeper theory.

Antimatter completes the picture: positrons, antimuons, antitauons, and antineutrinos exist with opposite charges and lepton numbers. The observable universe, however, contains almost no primordial antimatter, an asymmetry of about one part in a billion that Topic 8 revisits.

> **Misconception:** Neutrinos are massless and barely real, a bookkeeping device for beta decay. They are real particles, detected routinely, with small but nonzero mass proved by oscillation; the bookkeeping device turned out to be a major component of the universe by number. A second error: the muon and tau are excited electrons, the way an excited atom is still the same atom. They are distinct elementary particles with their own neutrinos and conserved flavour numbers; an electron cannot be promoted into a muon by adding energy, although energy can create muon pairs.

## Worked examples

**Example 1 — Muon decay length.** Cosmic-ray muons created 10 km up reach the ground despite a 2.197 μs lifetime. Take a muon of total energy 4 GeV. Its Lorentz factor is γ = E/(m c^2) = 4000/105.66 ≈ 37.9. In the laboratory its mean lifetime stretches to γτ = 37.9 × 2.197 μs ≈ 83 μs, and it travels about c × 83 μs ≈ 25 km. Time dilation, equivalently length contraction in the muon frame, is why muons are a ground-level background at all.

**Example 2 — Neutrino oscillation length.** Atmospheric neutrinos have Δm^2 ≈ 2.5 × 10^(−3) eV^2/c^4. For E = 1 GeV, the first oscillation maximum occurs when 1.27 Δm^2 L/E = π/2, giving L = (π/2) × 1 / (1.27 × 2.5 × 10^(−3)) ≈ 495 km. Neutrinos crossing the Earth, L up to about 12,700 km, oscillate many times; downward neutrinos travelling 20 km barely oscillate. That up–down asymmetry was the discovery signature.

**Example 3 — Counting generations with the Z.** The Z boson (mass 91.19 GeV/c^2) decays to any neutrino pair with mass below half its own. Each species adds about 167 MeV to its total width of 2495 MeV. The invisible width, measured by subtracting visible decays, is about 499 MeV, and 499/167 ≈ 2.99. Three light neutrino species, no more: the generation count is an experimental number.

## Exercises

1. A muon has total energy 1.06 GeV. Find γ, its laboratory mean lifetime, and its mean decay length. Compare with cτ at rest.
2. Using the oscillation formula, estimate L for the first maximum for solar neutrinos, Δm^2 ≈ 7.5 × 10^(−5) eV^2/c^4, at E = 10 MeV. Note the units: E in GeV, L in km.
3. The tau mass is 1776.86 MeV/c^2. Which of these tau decays are kinematically allowed: τ^(−) → e^(−) + neutrinos; τ^(−) → π^(−) + ν_τ (m_π = 139.6 MeV/c^2); τ^(−) → p + neutrinos (m_p = 938.3 MeV/c^2)? Which are allowed by baryon and lepton number?
4. Electron lepton number: check conservation in ν_e + n → p + e^(−) and in μ^(+) → e^(+) + ν_e + anti-ν_μ.
5. If the heaviest neutrino mass is 0.05 eV/c^2 and there are 336 background neutrinos per cm^3 shared among species, estimate the mass density they contribute and compare with the critical density, about 5.2 GeV/c^2 per m^3. (Take roughly 112 per cm^3 in the heavy species.)
6. Why can the electron not decay, while the muon must? Answer using charge conservation, energy, and the existence of neutrinos.

### Solutions

1. γ = 1060/105.66 ≈ 10.0. Laboratory lifetime ≈ 22 μs. Decay length ≈ 3.0 × 10^8 × 22 × 10^(−6) ≈ 6.6 km. At rest cτ = 659 m, so relativity extends the range tenfold.
2. E = 0.010 GeV. L = (π/2) E/(1.27 Δm^2) = 1.571 × 0.010/(1.27 × 7.5 × 10^(−5)) ≈ 165 km. Solar neutrinos travel 1.5 × 10^8 km, so matter effects in the Sun, not vacuum oscillation length alone, shape the observed flavour change.
3. All three are kinematically allowed by mass. The first two conserve baryon number (0 → 0) and tau lepton number via ν_τ where present; the first needs ν_τ and anti-ν_e. The third creates a baryon from a lepton, violating B and L, and is never observed.
4. First: L_e goes 1 → 1, conserved. Second: muon lepton number −1 → −1 (anti-ν_μ), electron lepton number 0 → −1 + 1 = 0. Both conserved.
5. Density ≈ 112 × 10^6 per m^3 × 0.05 eV/c^2 = 5.6 × 10^6 eV/c^2 per m^3 = 5.6 MeV/c^2 per m^3, about one thousandth of the critical density. Neutrinos are a minor mass component today, though they mattered in the early universe.
6. The electron is the lightest charged particle. Any decay would need a lighter charged product to conserve charge, and none exists; decay to neutral products alone would violate charge. The muon has a lighter charged relative, the electron, so μ^(−) → e^(−) plus neutrinos conserves charge, energy, and flavour numbers, and proceeds.

## Essay prompts

1. "Who ordered that?" — discuss what the muon and tau imply about the structure of matter. Why does the Standard Model accommodate three generations without explaining them, and what measurements fix the number at three?
2. Neutrino oscillation is established physics beyond the original Standard Model. Explain the logic from flavour change to nonzero mass, and why such tiny masses are theoretically provocative.
