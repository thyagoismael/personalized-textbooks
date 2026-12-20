# Topic 4 — Friedmann Equations and the Contents of the Universe

The FLRW metric says how expansion is described; the Friedmann equations say how it evolves, given what the universe contains. They are Einstein's field equations specialized to a homogeneous, isotropic universe, and they reduce general relativity's tensor machinery to two ordinary differential equations for the scale factor. With them, cosmology becomes accounting: list the components — radiation, matter, dark energy, curvature — state how each dilutes as space expands, and the expansion history follows.

## The first Friedmann equation

The central equation relates the expansion rate to the total energy density ρ (mass-equivalent density, energy density divided by c²) and spatial curvature:

$$ H² = (8πG/3) ρ − k c² / a² $$

For a flat universe (k = 0), H² is simply proportional to density. This defines the **critical density**, the density that makes space flat for a given H:

$$ ρ_c = 3H₀² / (8πG) $$

For H₀ = 70 km/s/Mpc, ρ_c ≈ 9.2 × 10⁻²⁷ kg/m³ — about 5.5 protons per cubic metre. That a universe averaging a few protons per cubic metre is "critically dense" shows how dilute the cosmos is; a cubic metre of air is some 10²⁶ times denser. Densities are quoted as fractions of critical: Ω_i = ρ_i/ρ_c for each component. Flatness means the Ω's sum to 1.

## How components dilute

Each component is characterized by its **equation of state**, pressure p = w ρc², and dilutes as a⁻³⁽¹⁺ʷ⁾:

- **Matter** (w = 0): ordinary and dark matter, pressure negligible. Density falls as volume grows: ρ ∝ a⁻³. Today Ω_m ≈ 0.315, split into baryons Ω_b ≈ 0.049 and dark matter Ω_DM ≈ 0.265 (Topics 6–7).
- **Radiation** (w = 1/3): photons and (early on) neutrinos. Density falls as a⁻⁴: volume dilution a⁻³ plus each photon's energy redshifting as a⁻¹. Today Ω_r ≈ 9 × 10⁻⁵, utterly negligible — but because it dilutes fastest, it dominated the early universe.
- **Cosmological constant / dark energy** (w = −1): density constant as space expands, ρ ∝ a⁰. Today Ω_Λ ≈ 0.685 (Topic 8).
- **Curvature** behaves formally like a component with ρ ∝ a⁻². Observations give |Ω_k| < about 0.005.

Because of the different dilution rates, the universe passes through eras: radiation-dominated until matter–radiation equality at z ≈ 3,400 (age ≈ 50,000 years), matter-dominated until z ≈ 0.3 (about 5 billion years ago), and dark-energy-dominated since. We live near the transition between the last two, a coincidence that puzzles theorists: why should Ω_m and Ω_Λ be comparable just now, when their ratio changes by orders of magnitude over cosmic time? This is the **coincidence problem**.

## The second Friedmann equation and acceleration

The acceleration of expansion obeys

$$ (d²a/dt²) / a = −(4πG/3) (ρ + 3p/c²) $$

Gravity in general relativity responds not only to density but to pressure. For matter and radiation, ρ + 3p/c² is positive, so expansion decelerates. For a cosmological constant, p = −ρc², so ρ + 3p/c² = −2ρ: negative, and expansion accelerates. The **deceleration parameter** q = −(d²a/dt²)a/(da/dt)² summarizes this; today q₀ = Ω_m/2 − Ω_Λ ≈ 0.16 − 0.69 ≈ −0.53, negative meaning acceleration. Any component with w < −1/3 accelerates the expansion; measuring w for dark energy is a central goal of observational cosmology.

## Energy conservation in an expanding universe

A subtlety: as space expands, radiation energy is not conserved — photons redshift and total radiation energy in a comoving volume falls as a⁻¹. Conversely, dark energy with constant density gains total energy as volume grows. General relativity conserves energy locally (the covariant conservation law behind the dilution rules above), but a global conserved energy for an expanding universe generally does not exist, because the spacetime lacks time-translation symmetry. This is not a violation of physics; it is a reminder that energy conservation is tied to symmetry, as Noether's theorem teaches.

## The standard model: Lambda-CDM

Assembling the inventory gives the **ΛCDM model**: a flat FLRW universe with a cosmological constant (Λ), cold dark matter (CDM), baryons, photons, and neutrinos, plus small primordial fluctuations. Six or so parameters — H₀, Ω_b, Ω_DM, Ω_Λ (or flatness), fluctuation amplitude and tilt — fit an enormous range of data: microwave background structure, galaxy clustering, supernova distances, element abundances, and structure growth. That a handful of numbers describes 13.8 billion years of cosmic history is the model's triumph. Its open wounds — the Hubble tension, the nature of dark matter and dark energy, the coincidence problem, and the initial conditions — define the research frontier.

## Reading the equations as a budget

A useful habit is to read the first Friedmann equation as a budget constraint that must hold at every instant: the expansion rate squared is paid for by the total density, with curvature as a correction. Given the contents, H follows; given H and the contents, curvature follows. This is why independent measurements overconstrain the model so powerfully. The microwave background fixes flatness and the physical densities of baryons and dark matter; supernovae and baryon acoustic oscillations fix the expansion history; clustering and lensing fix how fast structure grows. In ΛCDM all these ledgers agree with one parameter set. Historically, they did not have to: in the 1990s, matter density from clustering suggested Ω_m ≈ 0.3 while inflationary prejudice favoured total Ω = 1, and the missing 0.7 was an embarrassment until supernovae showed it accelerates expansion. The Friedmann equations turned that embarrassment into a discovery by specifying exactly what properties the missing component needed: smooth, dominant late, negative pressure.

The equations also discipline speculation about early epochs. Extrapolating backward, radiation density grows as a⁻⁴ and must dominate at sufficiently small a, whatever the present fractions, so a hot dense phase is unavoidable in this framework. Conversely, extrapolating forward, any component with w < −1/3 that comes to dominate will accelerate expansion forever unless its equation of state changes. Cosmic history and cosmic fate are both, at root, bookkeeping with dilution exponents — which is why measuring those exponents precisely is the central observational programme.

> **Misconception:** The critical density is a physical density the universe "aims for," and Ω values are fractions of the universe's mass. Critical density is just the flatness benchmark for the measured H₀; Ω's are fractions of total energy density including dark energy, which is not mass in any ordinary sense. A related error: because Ω_r is tiny today, radiation never mattered. Run the dilution laws backward and radiation, falling as a⁻⁴, inevitably dominated early on — at a = 10⁻⁹ it exceeded matter density by a factor of about 10⁵.

## Worked examples

**Example 1 — Critical density.** H₀ = 70 km/s/Mpc = 70,000 m/s per 3.086 × 10²² m = 2.27 × 10⁻¹⁸ s⁻¹. Then ρ_c = 3H₀²/(8πG) = 3(2.27 × 10⁻¹⁸)²/(8π × 6.674 × 10⁻¹¹) = 1.54 × 10⁻³⁵/(1.68 × 10⁻⁹) ≈ 9.2 × 10⁻²⁷ kg/m³. Dividing by the proton mass 1.67 × 10⁻²⁷ kg gives ≈ 5.5 protons per cubic metre. Baryons are Ω_b ≈ 0.049 of this: about 0.27 protons per cubic metre on average — most of the universe is far emptier than interstellar space.

**Example 2 — Matter–radiation equality.** Equality occurs when Ω_m a⁻³ = Ω_r a⁻⁴, i.e. a_eq = Ω_r/Ω_m ≈ (9 × 10⁻⁵)/0.315 ≈ 2.9 × 10⁻⁴, so z_eq ≈ 3,400. Before this, radiation dominated and fluctuations in matter could barely grow; after it, matter domination allowed structure formation to proceed. Recombination (z ≈ 1090) happened well after equality, in the matter era.

**Example 3 — When did acceleration begin?** Acceleration requires ρ_m < 2ρ_Λ (from ρ + 3p/c² < 0 with matter plus Lambda). With ρ_m ∝ a⁻³ and ρ_Λ constant: Ω_m a⁻³ = 2Ω_Λ gives a³ = 0.315/(2 × 0.685) = 0.230, so a ≈ 0.61, z ≈ 0.63. The universe began accelerating when it was about 61 percent of its present size, roughly 6 billion years ago. Dark energy equalled matter density later, at a³ = 0.315/0.685, a ≈ 0.77, z ≈ 0.3.

## Exercises

1. Compute ρ_c for H₀ = 67.4 km/s/Mpc, in kg/m³ and protons per cubic metre. How does the Hubble tension affect inferred densities?
2. At what scale factor did dark energy density equal radiation density? (Ω_r = 9 × 10⁻⁵, Ω_Λ = 0.685.) Comment on the result.
3. A component has w = −0.5. How does its density scale with a? Does it accelerate expansion if it dominates? Compute q for a flat universe dominated by it.
4. Show that in a flat matter-only universe H² ∝ a⁻³ and derive a ∝ t^(2/3). Repeat the logic for radiation-only to get a ∝ t^(1/2).
5. The ratio Ω_Λ/Ω_m today is about 2.2. What was it at z = 1? At z = 9? Use this to state the coincidence problem quantitatively.
6. Estimate the total mass-energy within the observable universe (radius 46 billion light-years ≈ 4.4 × 10²⁶ m) using ρ_c. Compare with 10⁵³ kg, a commonly quoted figure.

### Solutions

1. ρ_c ∝ H₀²: ρ_c = 9.2 × 10⁻²⁷ × (67.4/70)² ≈ 8.5 × 10⁻²⁷ kg/m³ ≈ 5.1 protons/m³. Densities inferred from Ω's shift by about 7 percent between the two H₀ values — small but larger than some claimed precisions.
2. Ω_r a⁻⁴ = Ω_Λ gives a⁴ = 9 × 10⁻⁵/0.685 = 1.3 × 10⁻⁴, a ≈ 0.107, z ≈ 8.3. Even at z = 8 dark energy was already negligible compared with matter; radiation and Lambda were both irrelevant then. Lambda matters only in the recent universe.
3. ρ ∝ a⁻³⁽¹⁺ʷ⁾ = a⁻¹·⁵. Since w = −0.5 < −1/3, it accelerates. For a single flat component q = (1 + 3w)/2 = (1 − 1.5)/2 = −0.25.
4. H = (da/dt)/a with H² ∝ a⁻³ gives da/dt ∝ a^(-1/2), so a^(1/2) da ∝ dt, a^(3/2) ∝ t, a ∝ t^(2/3). Radiation: H² ∝ a⁻⁴, da/dt ∝ a⁻¹, a da ∝ dt, a² ∝ t, a ∝ t^(1/2).
5. Ratio scales as a³: today 2.2; at z = 1 (a = 0.5) ratio = 2.2/8 ≈ 0.27; at z = 9 (a = 0.1) ratio = 2.2/1000 ≈ 0.0022. The ratio sweeps through unity only in the recent epoch, yet we observe it within a factor of a few of 1 — either coincidence, selection effect, or a sign dark energy is dynamical.
6. Volume = (4/3)π(4.4 × 10²⁶)³ ≈ 3.6 × 10⁸⁰ m³. Times ρ_c ≈ 9.2 × 10⁻²⁷ gives ≈ 3.3 × 10⁵⁴ kg mass-equivalent, within an order of magnitude of 10⁵³ kg (differences from radius convention and H₀). Ordinary matter is only about 5 percent of this.

## Essay prompts

1. Six parameters fit the observable universe's history. Is ΛCDM an explanation or a description? Discuss what would count as explaining dark matter and dark energy rather than parameterizing them.
2. Pressure gravitates in general relativity, which is why dark energy accelerates expansion. Explain this to a reader who knows Newtonian gravity, and identify where the Newtonian intuition breaks.
