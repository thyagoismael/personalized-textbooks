# Topic 3 — Carrier Transport, Generation, and Recombination

Knowing how many carriers a semiconductor contains is only half of device physics. The other half is how they move, and how long they survive. Carriers move by two mechanisms: **drift**, pushed by an electric field, and **diffusion**, spreading from regions of high concentration to low, exactly as a gas expands into a vacuum. They are created by thermal energy, light, or injection from a contact, and destroyed by recombination. Every device in this sprint is a choreography of these four processes. A diode is drift and diffusion falling out of balance; a transistor is injection controlled so that most carriers cross a thin region before recombining; a solar cell is generation by light followed by collection before recombination wins.

## Drift and diffusion currents

Drift current density follows from conductivity: J_drift = σE, with electron and hole contributions e n μ_n E and e p μ_p E respectively, both flowing in the field direction as conventional current. Diffusion current is driven by concentration gradients. For electrons,

$$ J_n = e n μ_n E + e D_n dn/dx $$

and for holes,

$$ J_p = e p μ_p E − e D_p dp/dx $$

where D_n and D_p are diffusion coefficients and x is position. The signs repay attention. Electrons diffuse from high n to low n; if n decreases with x, the electron particle flux is in the +x direction, but electron charge is negative, so the conventional current is in the −x direction — hence the plus sign in front of e D_n dn/dx when dn/dx is negative. Holes carry positive charge, so their diffusion current follows their particle flux, giving the minus sign.

Drift and diffusion are not independent. In equilibrium they must cancel exactly wherever a concentration gradient exists, which forces a relation between D and μ, the **Einstein relation**:

$$ D_n/μ_n = D_p/μ_p = kT/e = V_T $$

where V_T = 25.85 mV at 300 K is the **thermal voltage**, a number that recurs throughout device physics. For lightly doped silicon, D_n = 1350 × 0.02585 ≈ 34.9 cm²/s and D_p = 480 × 0.02585 ≈ 12.4 cm²/s. Diffusion is fast: a carrier random-walks a characteristic distance √(Dt), so in 1 μs an electron diffuses about √(34.9 × 10^{-6}) ≈ 5.9 × 10^{-3} cm, roughly 59 μm. Device dimensions are usually far smaller, which is why diffusion, not drift, carries minority carriers across transistor bases and diode neutral regions.

At high fields, drift velocity saturates near 10^{7} cm/s in silicon (Topic 1), so J = σE with constant μ fails; carriers are "hot", with an effective temperature above the lattice. Modern short-channel transistors operate deep in this regime, and velocity saturation, not mobility, often sets their speed.

## Generation, recombination, and lifetime

Excess carriers — densities above equilibrium — decay by recombination. Three mechanisms matter. In **band-to-band (radiative)** recombination an electron falls directly into a hole emitting a photon; this dominates in direct-gap materials such as GaAs and is the working principle of LEDs, but is very weak in indirect-gap silicon. In **Shockley–Read–Hall (SRH)** recombination, carriers recombine via defect or impurity states inside the gap; this dominates in silicon and is controlled by crystal quality and contamination, especially fast-diffusing metals such as gold or iron. In **Auger** recombination, the energy goes to a third carrier; it matters at high carrier densities, above roughly 10^{18} cm^{-3}, and limits heavily doped emitters and high-injection devices.

For low-level injection — excess minority density small compared with majority density — recombination is linear: excess minority carriers Δp decay with a characteristic **lifetime** τ,

$$ d(Δp)/dt = −Δp/τ,   Δp(t) = Δp(0) exp(−t/τ) $$

Lifetimes in good silicon range from microseconds to milliseconds; in deliberately damaged or gold-doped material, nanoseconds. Combined with diffusion, lifetime defines the **diffusion length**, the average distance a minority carrier travels before recombining:

$$ L = √(Dτ) $$

With D_n = 34.9 cm²/s and τ = 1 μs, L_n ≈ 59 μm; with τ = 10 ns, L_n ≈ 5.9 μm. Solar cells need diffusion lengths exceeding the wafer thickness (typically 150–180 μm) so photogenerated carriers reach the junction; fast switching diodes want the opposite, short lifetimes so stored charge clears quickly. Lifetime is thus an engineered parameter, traded against other requirements.

Generation is recombination's mirror. Thermal generation maintains equilibrium densities; optical generation by photons with energy above E_g creates pairs at a rate set by absorption; impact ionization by hot carriers creates pairs in avalanche breakdown. The **continuity equation** ties everything together, expressing conservation of carriers:

$$ ∂n/∂t = (1/e) dJ_n/dx + G_n − R_n $$

with an analogous equation for holes. Generation G, recombination R, and the divergence of current account for every change in carrier density. Solving the continuity and Poisson equations together, with the current equations above, is the complete classical theory of semiconductor devices — the drift–diffusion model that commercial device simulators implement.

## Quasi-Fermi levels and injection

Out of equilibrium, a single Fermi level no longer describes both carrier types. Instead, electrons and holes each get a **quasi-Fermi level**, E_{Fn} and E_{Fp}, defined by n = n_i exp((E_{Fn} − E_i)/kT) and p = n_i exp((E_i − E_{Fp})/kT). Their product gives np = n_i² exp((E_{Fn} − E_{Fp})/kT): the mass-action law is violated by exactly the splitting of the quasi-Fermi levels. That splitting is the free energy available per pair — in a solar cell under illumination it becomes the output voltage; in an LED driven by a battery it is set by the applied voltage and drives photon emission. **Injection** means raising minority density above equilibrium, typically by forward-biasing a junction; **extraction** means lowering it. Devices live on controlled departures from equilibrium, and quasi-Fermi levels are the language for describing them.

The **Hall effect** deserves mention as the standard measurement of carrier type and density. A current-carrying sample in a perpendicular magnetic field develops a transverse voltage V_H = R_H I B/t, where t is thickness and the Hall coefficient R_H = 1/(ep) for p-type or −1/(en) for n-type (approximately, with a factor of order unity). The sign identifies the carrier type; the magnitude gives density; combined with resistivity it gives mobility. Few measurements extract so much from so simple a geometry.

> **Misconception:** Current in a semiconductor is electrons flowing like water in a pipe, pushed by voltage. In many devices the important current is minority-carrier diffusion with almost no electric field in the region crossed — a transistor base, for instance, is nearly field-free, and carriers cross it by random-walk diffusion down a concentration gradient. A related error is that recombination "uses up" current. In steady state, generation and injection replenish what recombines; what recombination limits is how far carriers get and how much charge is stored, which shows up as leakage, gain loss, and switching delay rather than as current vanishing.

## Worked examples

**Example 1 — Diffusion versus drift.** In n-type silicon, hole density falls from 10^{15} to 10^{13} cm^{-3} over 10 μm (10^{-3} cm), roughly linearly. Then dp/dx ≈ (10^{13} − 10^{15})/10^{-3} ≈ −9.9 × 10^{17} cm^{-4}, and the hole diffusion current is J_p = −e D_p dp/dx = (1.602 × 10^{-19})(12.4)(9.9 × 10^{17}) ≈ 1.97 A/cm². To carry the same hole current by drift at p ≈ 5 × 10^{14} cm^{-3} (mid-range) would need E = J/(e p μ_p) = 1.97/[(1.602 × 10^{-19})(5 × 10^{14})(480)] ≈ 51 V/cm. Modest gradients produce substantial diffusion currents; this is why junction currents are diffusion currents.

**Example 2 — Lifetime and diffusion length in a solar wafer.** A silicon wafer 170 μm thick has minority-carrier lifetime τ = 100 μs and D_n = 30 cm²/s (p-type base). Then L_n = √(30 × 10^{-4}) = √(3 × 10^{-3}) ≈ 0.055 cm = 550 μm, comfortably more than the thickness, so most photogenerated electrons can reach the junction. If contamination cuts τ to 1 μs, L_n falls to 55 μm and most carriers generated deep in the wafer recombine before collection; efficiency collapses. This arithmetic is why solar-grade silicon purity and surface passivation matter so much.

**Example 3 — Hall measurement.** An n-type sample, thickness 0.5 mm, carries 1 mA in a 0.5 T field and shows V_H = 0.62 mV. From V_H = IB/(e n t), n = IB/(e t V_H) = (10^{-3})(0.5)/[(1.602 × 10^{-19})(5 × 10^{-4})(6.2 × 10^{-4})] ≈ 1.0 × 10^{22} m^{-3} = 1.0 × 10^{16} cm^{-3}. The sign of V_H relative to current and field directions confirms electrons as majority carriers. If the sample's resistivity is 0.52 Ω·cm, mobility follows from μ = 1/(e n ρ) ≈ 1200 cm²/(V·s), consistent with the doping.

## Exercises

1. Compute D_n and D_p for silicon at 350 K, taking μ_n = 1000 and μ_p = 370 cm²/(V·s) at that temperature. (V_T at 350 K is 30.2 mV.)
2. Excess holes Δp(0) = 10^{14} cm^{-3} are injected into n-type silicon with τ_p = 2 μs. Find Δp after 1 μs, 2 μs, and 10 μs.
3. A minority-carrier diffusion length of 200 μm is required with D = 25 cm²/s. What lifetime is needed?
4. Electron density varies as n(x) = 10^{16} exp(−x/L) cm^{-3} with L = 20 μm. Find the diffusion current density at x = 0, using D_n = 34.9 cm²/s.
5. In a solar cell under illumination, np = 10^{6} n_i². Find the quasi-Fermi-level splitting in eV at 300 K, and state its significance for the open-circuit voltage.
6. A p-type sample with p = 10^{16} cm^{-3}, thickness 1 mm, carries 2 mA in 1 T. Estimate the Hall voltage and its sign relative to an n-type sample of the same density.

### Solutions

1. D_n = μ_n V_T = 1000 × 0.0302 = 30.2 cm²/s; D_p = 370 × 0.0302 ≈ 11.2 cm²/s. Mobility fell with temperature faster than V_T rose, so diffusion coefficients decreased slightly despite the higher temperature.
2. Δp(t) = 10^{14} exp(−t/2 μs). At 1 μs: 10^{14} × 0.607 = 6.1 × 10^{13} cm^{-3}. At 2 μs: 10^{14}/e ≈ 3.7 × 10^{13} cm^{-3}. At 10 μs: 10^{14} × e^{-5} ≈ 6.7 × 10^{11} cm^{-3}.
3. τ = L²/D = (0.02 cm)²/25 = 4 × 10^{-4}/25 = 1.6 × 10^{-5} s = 16 μs.
4. dn/dx at x = 0 is −n(0)/L = −10^{16}/(2 × 10^{-3}) = −5 × 10^{18} cm^{-4}. J_n = e D_n dn/dx = (1.602 × 10^{-19})(34.9)(−5 × 10^{18}) ≈ −28 A/cm². The negative sign means conventional current flows in the −x direction, as electrons diffuse toward +x.
5. Splitting E_{Fn} − E_{Fp} = kT ln(np/n_i²) = 25.85 meV × ln(10^{6}) ≈ 25.85 × 13.8 ≈ 357 meV. The open-circuit voltage cannot exceed this splitting divided by e, about 0.36 V in this case; real cells approach the limit when contacts are selective and recombination is low.
6. V_H = IB/(e p t) = (2 × 10^{-3})(1)/[(1.602 × 10^{-19})(10^{22} m^{-3})(10^{-3} m)] = 2 × 10^{-3}/1.602 ≈ 1.25 × 10^{-3} V, about 1.25 mV, with opposite sign to the n-type case because the carriers have opposite charge.

## Essay prompts

1. Drift and diffusion look like different physics, yet the Einstein relation binds them. Derive the relation from equilibrium cancellation, explain its statistical-mechanical meaning, and discuss where it fails (degenerate material, hot carriers).
2. Lifetime is an engineered parameter. Compare a solar cell, a fast switching diode, and an LED: what lifetime and recombination mechanism does each want, and what trade-offs prevent simply maximizing or minimizing τ everywhere?
