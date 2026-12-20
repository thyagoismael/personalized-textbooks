# Topic 4 — Fermi's Golden Rule: When Probability Becomes a Rate

A radioactive nucleus does not decay after a fixed delay. Each nucleus has a constant probability per second of decaying, so a large sample falls exponentially. The same pattern — constant rate, exponential survival — governs atoms emitting light, electrons scattering in a semiconductor, and neutrons being captured. One formula produces all of these rates: Fermi's golden rule. It is arguably the most used equation in applied quantum mechanics.

## From one final state to a continuum

Topic 2 gave the probability of reaching one discrete final state: a sinc-squared peak in energy, height growing as t², width shrinking as h/t, area growing as t. Now let the final states form a **continuum**: a dense band of states, as for a free electron after ionization, a photon of any direction, or decay products flying apart. What matters is the total probability summed over all final states near the resonant energy.

Introduce the **density of final states** ρ(E), the number of final states per unit energy at energy E. Summing the sinc-squared peak over the continuum means integrating it against ρ(E). If ρ(E) and the matrix element vary slowly across the narrow peak, they can be evaluated at E = E_i and taken outside. The remaining integral of the peak over energy equals 2π(h/(2π)) t times |H′_fi|²/(h/(2π))² — linear in t, exactly as the area argument promised. Total probability grows linearly with time, so its derivative is a constant **transition rate** W:

$$ W = (2π/(h/(2π))) |H′_fi|² ρ(E_f) $$

evaluated at E_f = E_i for a constant perturbation. This is **Fermi's golden rule**. Despite the name — Fermi popularized it; Dirac derived it — it is a first-order result, valid in a time window discussed below.

For a sinusoidal perturbation the same derivation gives W with energy conservation shifted by one photon: E_f = E_i ± hω/(2π), and a factor from the cosine's decomposition. Absorption and stimulated-emission rates into continua, photoionization cross-sections, and scattering rates all come from this variant.

## Reading the rule as engineering

The rule factorizes into three factors, each a design lever. The matrix element squared, |H′_fi|², measures coupling strength and overlap: bigger overlap, faster transitions. The density of states ρ(E_f) measures how many final states are available to receive the system: more destinations, faster decay. The prefactor 2π/(h/(2π)) is fixed by quantum mechanics. If you want a fast transition — a bright LED, a quick detector — increase coupling or engineer a larger density of states. If you want a slow one — a metastable clock state, a long-lived memory — suppress either factor. Photonic crystals work by deleting ρ(E) for photons in a frequency band, switching off spontaneous emission inside the material. That is the golden rule used as a design tool.

Units check the formula. H′ has units of energy, ρ has units of inverse energy, and 1/(h/(2π)) has units of inverse energy-times-time. Product: (energy²)(1/energy)(1/(energy·time)) = 1/time. A rate. Run this check every time; it catches most algebra slips.

## The density of states in practice

For a free particle in a large box of volume V, counting momentum states gives ρ(E) proportional to V √(E): more states at higher energy, because momentum-space shells grow. For photons, ρ grows as ω², which is why high-frequency spontaneous emission is so much faster (Topic 5). For electrons in a metal near the Fermi surface, ρ is nearly constant over small energy ranges, simplifying conductivity calculations. In a semiconductor, the joint density of states for electron-hole pairs rises as √(hω/(2π) − E_gap) above the band gap, shaping the absorption edge of every solar cell.

When final states are discrete but broadened — by collisions, finite lifetime, or a distribution of environments — ρ(E) becomes a peaked lineshape function instead of a smooth continuum, and the golden rule still applies with that ρ. Topic 7 develops this.

## Validity window: not too short, not too long

The golden rule needs time long enough that the sinc-squared peak is narrower than the scale over which ρ(E)|H′|² varies, so the integral approximation holds. It needs time short enough that total transition probability W·t stays much less than 1, so first-order theory holds and the initial state is not depleted. Between those bounds, probability grows linearly and the rate is constant. Outside them, use the full expressions: quadratic growth at very short times, exponential depletion at long times when the rate equation dP_i/dt = −W P_i takes over and resums the depletion correctly.

That exponential is worth deriving once. If each surviving system has probability W dt of decaying in the next dt, then dN/dt = −W N and N(t) = N₀ exp(−Wt). The **lifetime** is τ = 1/W, and the **half-life** is τ ln 2 ≈ 0.693τ. Radioactive decay, fluorescence decay, and capacitor discharge share this mathematics because they share this assumption: constant hazard per survivor.

> **Misconception:** Fermi's golden rule is exact and universal. No. It is first-order, needs a continuum or dense set of final states, and holds only in an intermediate time window. A single discrete final state gives oscillation, not a rate.

## Cross-sections: the rule in scattering language

When the perturbation is an incoming beam, rates are quoted as **cross-sections**: rate per target equals incident flux times cross-section, W = Φσ, where Φ is particles or photons per unit area per second. The golden rule then gives σ directly, with the flux normalization absorbed into the matrix element. Photoionization cross-sections near threshold are of order 10⁻¹⁷ cm² for atoms; neutron capture cross-sections range from millibarns to thousands of barns (1 barn = 10⁻²⁴ cm²), the huge values occurring at resonances where the density of compound-nucleus states spikes. Reactor design, radiation shielding, and detector sizing are cross-section arithmetic built on this rule. Quoting σ separates the target's intrinsic response from the beam's intensity, which is why tables list cross-sections rather than rates.

Resonances deserve emphasis. When the final-state density or matrix element peaks sharply at some energy — a quasi-bound state in the continuum — the rate peaks with it, producing the Breit–Wigner resonance shape, a Lorentzian in energy. Particle physics discovers new particles as such peaks; nuclear engineering avoids or exploits them by choosing neutron energies. The golden rule plus a structured ρ(E) explains both.

## Check yourself

Why does total probability grow linearly in time for a continuum but quadratically for one resonant discrete state? Name the three factors of the rate and one engineering lever for each. State the validity window in words.

## Worked examples

**Example 1 — Rate from matrix element and density.** |H′_fi| = 1.0×10⁻⁵ eV and ρ = 1.0×10⁶ states per eV. W = (2π/(6.582×10⁻¹⁶ eV·s)) × 10⁻¹⁰ eV² × 10⁶ /eV ≈ 9.55×10¹⁵ × 10⁻⁴ ≈ 9.6×10¹¹ /s. Lifetime about 1.0 ps. Dense final states make even weak coupling fast.

**Example 2 — Half-life.** A state has W = 2.0×10⁸ /s. Lifetime τ = 5.0 ns; half-life = 3.5 ns. After 15 ns, the surviving fraction is exp(−15/5) = exp(−3) ≈ 0.050.

**Example 3 — Suppressing decay.** A photonic structure cuts ρ(E) by a factor 100 at the emission frequency, coupling unchanged. W falls by 100, lifetime rises by 100. Conversely, a resonant cavity that enhances ρ at the line (Purcell effect) speeds emission by the same logic.

## Calculation exercises

1. |H′_fi| = 2.0×10⁻⁶ eV, ρ = 5.0×10⁵ /eV. Compute W and τ.
2. A decay has half-life 10 minutes. Find W and the fraction surviving after 30 minutes.
3. Doubling the coupling matrix element does what to W? Doubling ρ?
4. W = 1.0×10⁹ /s. Over what time does first-order linear growth P = Wt stay below 0.10? What law replaces it after?
5. Check the units of W when H′ is in joules and ρ in states per joule.
6. A solar-cell absorption edge: joint density of states proportional to √(E − E_gap). Sketch in words how absorption rises above the gap and why it is zero below (ignoring tails).
7. A cavity enhances ρ by factor 50. A free-space lifetime of 10 ns becomes what?
8. Estimate ρ needed for W = 1.0×10⁷ /s when |H′_fi| = 1.0×10⁻⁷ eV.

## Essay prompts

1. Derive in words why a continuum converts t² growth into linear growth, using peak height, width, and area.
2. Give one technology that engineers ρ(E) upward and one that engineers it downward, explaining the benefit of each.
3. State the golden rule's validity window and what replaces it at very short and very long times.

## Solutions

1. W = 9.55×10¹⁵ × 4.0×10⁻¹² × 5.0×10⁵ ≈ 1.9×10¹⁰ /s; τ ≈ 52 ps.
2. W = ln2/600 s ≈ 1.16×10⁻³ /s; after 30 min, (1/2)³ = 0.125 survives.
3. W quadruples with doubled matrix element; W doubles with doubled ρ.
4. t below 0.10/W = 0.10 ns. After that, exponential depletion N = N₀ exp(−Wt).
5. (1/(J·s)) × J² × (1/J) = 1/s. Correct.
6. Zero below gap (no final states), then rising as square root above it; absorption follows ρ through the golden rule.
7. Lifetime divides by 50: 0.20 ns.
8. ρ = W(h/(2π))/(2π|H′|²) = 1.0×10⁷/(9.55×10¹⁵ × 10⁻¹⁴) ≈ 1.0×10⁵ states per eV.

Essay guidance: (1) Height t², width 1/t, area t; summing over continuum samples the area. (2) Upward: cavity Purcell enhancement for fast LEDs; downward: photonic bandgap for suppressed emission. (3) Long enough for narrow peak, short enough for small depletion; quadratic before, exponential after.

## Numbers to remember

Allowed optical decay: W near 10⁸ /s. Molecular vibrational decay: 10²–10⁴ /s. Forbidden clock transitions: below 1 /s. The prefactor 2π/(h/(2π)) is about 9.6×10¹⁵ per eV per second, so W in inverse seconds is roughly 10¹⁶ × |H′ in eV|² × ρ in states per eV. That single mental-arithmetic form lets you sanity-check any quoted rate: insert the coupling and density, and if the result misses the quoted lifetime by orders of magnitude, something in the claim is wrong. Estimation discipline of this kind is worth more than any single memorized rate.

## Summary

Summing first-order probabilities over a continuum of final states gives a constant rate, Fermi's golden rule: W = (2π/(h/(2π)))|H′_fi|²ρ(E_f). Coupling and density of states are the two engineering levers. Constant rate per survivor yields exponential decay with lifetime 1/W.

**What you can now do:** estimate transition rates and lifetimes, and reason about speeding or suppressing decay through coupling and density of states. Next, Topic 5 applies the rule to light itself: spontaneous emission and Einstein's A and B coefficients.
