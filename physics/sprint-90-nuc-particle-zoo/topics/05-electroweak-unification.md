# Topic 5 — Electroweak Unification

Electromagnetism and the weak force look nothing alike. One is long-range, parity-conserving, and mediated by a massless photon; the other is short-range, parity-violating, flavour-changing, and mediated by bosons nearly a hundred times heavier than the proton. Yet since the 1960s they have been understood as two faces of one electroweak interaction, split apart at low energy by the Higgs field. The theory predicted the W and Z bosons, weak neutral currents, and precise relations among masses and couplings, all confirmed. It is the template for what unification means in particle physics — not that two forces feel similar, but that one mathematical structure, with one symmetry-breaking mechanism, generates both.

## Beta decay and the Fermi theory

The weak force announced itself through beta decay, n → p + e^(−) + anti-ν_e. At quark level a down quark becomes an up quark: d → u + e^(−) + anti-ν_e. Enrico Fermi's 1934 theory treated this as a point interaction with strength set by the Fermi constant G_F = 1.166 × 10^(−5) GeV^(−2), extracted from decay lifetimes. The theory worked superbly at low energy but failed at high energy, predicting cross sections that grow without bound. The cure is a mediator: exchange of a W^(−) boson, d → u + W^(−), followed by W^(−) → e^(−) + anti-ν_e. At energies far below m_W c^2 the heavy propagator shrinks to a point and Fermi's theory is recovered, with:

$$ G_F/√2 = g^2/(8 m_W^2) $$

in units ħ = c = 1. Insert g ≈ 0.65 and m_W = 80.4 GeV/c^2: the right side is 0.4225/(8 × 6464) ≈ 8.2 × 10^(−6) GeV^(−2), and G_F/√2 = 8.25 × 10^(−6) GeV^(−2). The agreement is the quantitative bridge between 1934 phenomenology and the modern theory.

## Parity violation and handedness

In 1956 Tsung-Dao Lee and Chen-Ning Yang pointed out that parity conservation had never been tested in weak decays; in 1957 Chien-Shiung Wu's experiment on cobalt-60 showed electrons emitted preferentially opposite the nuclear spin — the weak force distinguishes left from right. In modern language, the W couples only to left-handed particles and right-handed antiparticles. Handedness here is chirality: for a massless particle, spin anti-aligned with motion (left-handed) or aligned (right-handed). Neutrinos produced in weak decays are left-handed; antineutrinos right-handed. Electromagnetism and the strong force treat both hands equally. The universe, at the weak scale, is left-handed in a literal, measurable sense.

## Neutral currents, W and Z

If charged W bosons exist, gauge symmetry demands a neutral partner. The electroweak theory of Glashow, Salam, and Weinberg (1961–1968) mixes two neutral fields into the photon and the Z^0 boson, with mixing measured by the weak angle θ_W, sin^2 θ_W ≈ 0.231. It predicts **weak neutral currents** — neutrino scattering without charge exchange, ν_μ + e^(−) → ν_μ + e^(−) — discovered in 1973, and the masses:

$$ m_W = m_Z cos θ_W,   e = g sin θ_W $$

With m_Z = 91.19 GeV/c^2 and cos θ_W = √(1 − 0.231) = 0.877, the predicted m_W ≈ 80.0 GeV/c^2, close to the measured 80.37 GeV/c^2; the small difference is radiative corrections, themselves a triumph when computed precisely. The W^(±) (80.37 GeV/c^2) and Z^0 (91.19 GeV/c^2) were discovered directly in 1983 in proton–antiproton collisions. Their widths, about 2.09 GeV for the W and 2.495 GeV for the Z, correspond to lifetimes near 3 × 10^(−25) s: they decay essentially at the point of production, recognized by their decay products.

## Flavour mixing: the CKM matrix

The W couples up-type quarks to down-type quarks, but not purely within generations. A down quark couples mostly to up, rarely to charm, very rarely to top; the mixing is described by the Cabibbo–Kobayashi–Maskawa matrix, whose elements are measured probabilities' amplitudes. The largest off-diagonal element, |V_us| ≈ 0.225, is the Cabibbo angle: strange decays to up are suppressed by sin^2 θ_C ≈ 0.05 relative to down-to-up, which is part of why strange particles live long. Kobayashi and Maskawa showed in 1973 that with three generations the mixing matrix necessarily contains a complex phase, violating CP symmetry — the combined symmetry of charge conjugation and parity. CP violation, first seen in kaons in 1964, is a necessary ingredient for generating the matter–antimatter asymmetry of the universe, though the Standard Model amount is far too small (Topic 8). Three generations, pointless-looking in Topic 3, are required for this mechanism; Kobayashi and Maskawa predicted the third generation before the tau and bottom were found.

## Unification and its limits

Above energies of order 100 GeV, or equivalently at temperatures above about 10^(15) K, the Higgs field's symmetry breaking becomes negligible and electromagnetism and the weak force merge into a single electroweak interaction with comparable couplings. In the early universe, before about 10^(−12) s, there was no distinction between photon and Z. This is real unification, tested daily at colliders, but it is partial: the theory still has two coupling constants, g and g′ for its two gauge groups, mixed by θ_W. Grand unified theories attempt to merge the strong force as well; the running couplings nearly meet near 10^(16) GeV, and exactly meeting requires new particles such as those of supersymmetry. Gravity remains outside entirely.

The theory also had to survive a quantitative obstacle: quantum corrections. In a merely patched-up weak theory, calculated corrections to processes such as W pair production grow with energy and destroy agreement with experiment. In the gauge theory, contributions from the photon, Z, W, and Higgs cancel precisely, keeping predictions finite and correct up to the highest energies reached. Gerardus 't Hooft and Martinus Veltman proved in 1971 that such gauge theories are renormalizable — their infinities can be absorbed into measured parameters, leaving finite predictions. That proof converted electroweak unification from an elegant proposal into a calculable theory, and every precision measurement since, from the Z lineshape to Higgs couplings, has tested the cancellations. Unification here is not aesthetic preference; it is the structure that makes the mathematics consistent and the numbers come out right. Remove any piece — neutral currents, the Higgs, the third generation — and some measured quantity fails.

> **Misconception:** Electroweak unification means electricity and the weak force are "really the same" in everyday conditions. They are not: symmetry breaking makes the photon massless and the W and Z heavy, so at low energy the forces differ enormously in range and behaviour. Unification is a statement about the underlying equations and about behaviour at high energy, not about beta decay resembling a light bulb. A second error: the W boson in beta decay is a real particle emitted by the neutron. It is virtual, off-shell, existing only as an internal line; a real W needs 80 GeV, which a 0.79 MeV decay cannot supply.

## Worked examples

**Example 1 — Predicting the W mass.** From m_Z = 91.19 GeV/c^2 and sin^2 θ_W = 0.231, predict m_W. cos θ_W = √(0.769) = 0.877. m_W = 91.19 × 0.877 ≈ 80.0 GeV/c^2. The measured value is 80.37 GeV/c^2. The 0.4 GeV/c^2 gap is accounted for by quantum corrections involving the top quark and Higgs masses — so precise W mass measurement indirectly weighed the top quark before its 1995 discovery.

**Example 2 — Fermi constant check.** Given G_F = 1.166 × 10^(−5) GeV^(−2) and m_W = 80.37 GeV/c^2, solve for g. From g^2 = 8 m_W^2 G_F/√2 = 8 × 6459 × 8.25 × 10^(−6) = 0.426, so g ≈ 0.653. Then e = g sin θ_W = 0.653 × 0.481 = 0.314, against e = √(4π α) = √(4π/128) = 0.313 at this scale. The web of relations closes.

**Example 3 — Cabibbo suppression.** Compare decay rates for a strange quark decaying via W to up, versus a down quark to up, all else equal. Amplitudes scale as |V_us| ≈ 0.225 and |V_ud| ≈ 0.974. Rates scale as squares: 0.0506 versus 0.949, a factor of about 19 suppression. Combined with small phase space, this explains kaon lifetimes near 10^(−8) s rather than the 10^(−10) s scale of unsuppressed strange decays like the Λ — orders of magnitude of lifetime from one mixing angle.

## Exercises

1. Using m_W = 80.37 GeV/c^2, find the minimum centre-of-mass energy to produce a W^(+)W^(−) pair and a ZH pair with m_H = 125.2 GeV/c^2. Which machine energies do these suggest?
2. The Z width is 2.495 GeV. Compute its lifetime from τ = ħ/Γ, ħ = 6.58 × 10^(−25) GeV·s, and the distance light travels in that time.
3. A neutrino scatters as ν_μ + e^(−) → ν_μ + e^(−). Which boson mediates this, and why was its observation in 1973 decisive?
4. Check charge conservation at each vertex of d → u + W^(−), W^(−) → e^(−) + anti-ν_e, using quark charges from Topic 2.
5. If sin^2 θ_W were 0.5 instead of 0.231, what would m_W be for the same m_Z, and what would e/g be? Comment on whether electromagnetism would look different.
6. CP violation needs three generations in this framework. Explain in one paragraph why two generations cannot produce a complex mixing phase.

### Solutions

1. W pair: 160.7 GeV. ZH: 91.19 + 125.2 = 216.4 GeV. These thresholds set the scale of electron–positron machines of the 1990s–2000s (about 209 GeV reached) and motivate hadron colliders for Higgs production.
2. τ = 6.58 × 10^(−25)/2.495 ≈ 2.64 × 10^(−25) s. Light travels cτ ≈ 7.9 × 10^(−17) m, far below nuclear size; the Z is reconstructed from decay products, never tracked.
3. The Z^0, through a neutral current: no charge changes hands. Fermi-style charged-current theory had no such process; its observation confirmed the gauge structure with a neutral boson, a decade before direct Z production.
4. d has charge −1/3; u has +2/3 and W^(−) has −1: +2/3 − 1 = −1/3, conserved. W^(−) charge −1 becomes electron −1 plus neutral antineutrino. Conserved at each vertex.
5. cos θ_W = √(0.5) = 0.707, so m_W = 91.19 × 0.707 ≈ 64.5 GeV/c^2. e/g = sin θ_W = 0.707, so e would be larger relative to g; with g fixed, α would roughly double, changing atomic physics noticeably. The measured angle is a real parameter of nature, not a convention.
6. A 2 × 2 unitary mixing matrix has one angle and phases that can all be absorbed into redefinitions of the quark fields, leaving no physical complex phase. A 3 × 3 unitary matrix has three angles and one phase that cannot be removed; that irreducible phase makes matter and antimatter decay rates differ.

## Essay prompts

1. Trace the electroweak theory's predictive successes: neutral currents, W and Z masses, radiative corrections, third generation. What distinguishes a unification from a mere classification?
2. Parity violation means the weak force is left-handed. Explain what was observed in 1957, how chirality formalizes it, and why electromagnetism shows no such preference.
