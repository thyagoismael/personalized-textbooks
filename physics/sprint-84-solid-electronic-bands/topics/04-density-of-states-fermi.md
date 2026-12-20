# Topic 4 — Density of States and the Fermi Level

Band diagrams show E(**k**) along chosen paths, but thermodynamics and transport need a census: how many states exist per unit energy interval? That census is the **density of states**, g(E). Combined with the **Fermi–Dirac distribution**, which says how states are occupied at temperature T, it determines heat capacities, carrier densities in semiconductors, magnetic susceptibilities, and much else. This topic builds both tools and the habit of estimating with them.

## The density of states in three dimensions

For free electrons, count states with energy below E. They fill a sphere in k-space of radius k = √(2mE)/ħ. Including spin, the number per unit volume is n(E) = k³/3π², using the counting of Topic 1. Differentiating with respect to E gives the density of states per unit volume per unit energy:

$$ g(E) = (1/2π²) (2m/ħ²)^(3/2) √E $$

The √E shape is characteristic of three dimensions: more states at higher energy because the k-space sphere's surface grows. At the Fermi energy there is a compact form, g(E_F) = 3n/(2E_F), obtained by differentiating n = k_F³/3π² with E_F ∝ k_F². For copper, n = 8.47 × 10²⁸ m⁻³ and E_F = 7.0 eV give g(E_F) ≈ 1.81 × 10²⁸ states per cubic metre per eV, or about 0.21 states per atom per eV. That last number is worth remembering: typical metallic densities of states at E_F are a few tenths of a state per atom per eV, rising to order 1–3 for transition metals with narrow d bands at the Fermi level.

In a real band, g(E) sums over bands and constant-energy surfaces in the zone. It vanishes in a true gap, peaks where bands are flat, and has square-root onsets at three-dimensional band edges, g(E) ∝ √(E − E_c) with m* in place of m, summed over equivalent valleys.

Dimensionality changes the shape: in two dimensions a parabolic band has constant g(E) = m*/(πħ²) per unit area including spin, while in one dimension g(E) diverges as 1/√(E − E_c) at the edge. Quantum wells, wires, and layered materials engineer optical and electronic properties by reshaping g(E) in exactly this way.

## The Fermi–Dirac distribution

At temperature T, the probability that a state of energy E is occupied is

$$ f(E) = 1 / (exp((E − μ)/k_B T) + 1) $$

where μ is the **chemical potential**, often loosely called the Fermi level at finite temperature. At T = 0, f is a step: 1 below E_F, 0 above, and μ = E_F. At finite T the step smears over an energy width of a few k_BT. At 300 K, k_BT ≈ 25.9 meV, so f falls from 0.9 to 0.1 over roughly 4.4k_BT ≈ 114 meV. Compared with E_F ≈ 7 eV in copper, the smearing is a thin skin on the Fermi sphere, which is why metals barely notice room temperature in their electron distribution.

The chemical potential itself shifts slightly with temperature to keep the total electron number fixed. For a free-electron metal the Sommerfeld expansion gives

$$ μ(T) ≈ E_F [1 − (π²/12)(k_B T/E_F)²] $$

For copper at 300 K the correction factor is (π²/12)(0.0259/7.0)² ≈ 1.1 × 10⁻⁵: utterly negligible. In semiconductors the story is opposite: μ sits in the gap, moves substantially with temperature and doping, and its position controls carrier densities exponentially. Topic 6 develops that case. The same function f(E) governs both; the difference is where μ sits relative to the bands.

A useful mental image: f(E) is a smeared step, and its derivative −df/dE is a peak of width ~k_BT centred at μ. Many response functions — heat capacity, conductivity, thermopower — involve integrals of g(E) times −df/dE, so only states within ~k_BT of the Fermi level participate. This single fact, the **Fermi surface restriction**, is the most used idea in the physics of metals.

## Electronic heat capacity: the Sommerfeld result

Heat the electron gas slightly. Only electrons within ~k_BT of E_F can absorb energy, a fraction ~k_BT/E_F of the total, and each gains energy of order k_BT. The extra internal energy therefore scales as N(k_BT)²/E_F, and the heat capacity is linear in T. The exact Sommerfeld result per unit volume is

$$ C_el = (π²/3) g(E_F) k_B² T = γT $$

For copper, g(E_F) ≈ 1.81 × 10²⁸ m⁻³ eV⁻¹ converts to γ ≈ 0.51 mJ per mole per K² in the free-electron estimate; the measured value is about 0.695 mJ/mol·K². The ratio, about 1.37, reflects band-structure enhancement of g(E_F) and electron–phonon interactions. Agreement within 40 percent from a model with no adjustable parameters is a genuine success, and deviations of γ from the free-electron value are routinely used to measure the true density of states, including many-body enhancements.

At 300 K, C_el = γT ≈ 0.21 J/mol·K for copper, against a lattice value near 3R ≈ 24.9 J/mol·K: under 1 percent. At low temperature the lattice part falls as T³ and the electronic part as T, so below a few kelvin the electronic term dominates and γ is measured by extrapolating C/T against T² to zero.

## Pauli paramagnetism and other Fermi-surface responses

A magnetic field splits spin-up and spin-down states by the Zeeman energy. Only electrons near E_F can flip spin into empty states, so the resulting **Pauli susceptibility** is temperature-independent and proportional to g(E_F): χ_P ∝ μ_B²g(E_F), with μ_B the Bohr magneton. Classically one would expect a Curie-like 1/T susceptibility from free spins; the observed weak, constant susceptibility of simple metals is direct evidence of degeneracy. The same g(E_F) thus appears in heat capacity, susceptibility, and (through scattering) conductivity and thermopower. Measuring several of these and checking consistency is how band structures were validated before direct spectroscopy.

The density of states also controls **screening**. A charge placed in a metal is screened over the Thomas–Fermi length, which shortens as g(E_F) grows: more states at the Fermi level means charge rearranges more easily. In good metals the screening length is of order 0.05–0.1 nm, smaller than an atomic spacing, which is why electric fields do not penetrate metals and why impurity potentials are short-ranged. In semiconductors, with μ in the gap and g(μ) = 0, screening is far weaker and depletion regions extend over micrometres — the basis of every junction device.

> **Misconception:** At room temperature, electrons in a metal have thermal energies of about k_BT and speeds given by equipartition. In reality the distribution is set by the Pauli principle up to E_F ≈ 7 eV; temperature only smears the edge by ~26 meV. The typical electron speed is v_F ≈ 10⁶ m/s at all ordinary temperatures, and the heat capacity is small precisely because so few electrons can respond. A second error is to treat the Fermi level as a band or a special state. It is a chemical potential: an energy threshold for occupation, which in a semiconductor lies in the gap where no states exist at all.

## Worked examples

**Example 1 — Density of states of aluminium.** Aluminium contributes three valence electrons per atom, giving n ≈ 1.81 × 10²⁹ m⁻³ and, in the free-electron model, E_F ≈ 11.7 eV. Then g(E_F) = 3n/(2E_F) = 3 × 1.81 × 10²⁹ / (2 × 11.7) ≈ 2.32 × 10²⁸ m⁻³ eV⁻¹. Per atom, with atomic density n/3 ≈ 6.03 × 10²⁸ m⁻³, this is about 0.38 states per atom per eV. The predicted γ scales with g(E_F); measured γ for aluminium is about 1.35 mJ/mol·K², larger than copper's, consistent with the higher density of states per atom.

**Example 2 — Occupation probabilities.** At T = 300 K, k_BT = 25.9 meV. A state 0.10 eV above μ has f = 1/(exp(0.10/0.0259) + 1) = 1/(exp(3.86) + 1) ≈ 0.021. A state 0.10 eV below μ has f ≈ 0.979. A state exactly at μ has f = 1/2 at any temperature. The transition from nearly full to nearly empty spans a few times k_BT, not the whole band width.

**Example 3 — How many electrons are thermally active?** In copper at 300 K, the number of electrons within k_BT of E_F, per unit volume, is roughly g(E_F)k_BT ≈ 1.81 × 10²⁸ × 0.0259 ≈ 4.7 × 10²⁶ m⁻³, about 0.55 percent of n = 8.47 × 10²⁸ m⁻³. These are the electrons that carry heat, respond to fields, and scatter. The other 99.45 percent are inert filler, locked in by the Pauli principle — yet they matter, because they are what forces the active electrons up to E_F in the first place.

## Exercises

1. Compute g(E_F) in states per atom per eV for sodium (n = 2.65 × 10²⁸ m⁻³, E_F = 3.24 eV, one electron per atom). Compare with copper's 0.21.
2. At what temperature does f(E) for a state 0.20 eV above μ reach 0.10? Assume μ is constant.
3. A metal has measured γ = 1.0 mJ/mol·K² and molar volume 10 cm³/mol. Estimate g(E_F) per unit volume per eV from C_el = (π²/3)g(E_F)k_B²T. Watch units.
4. Show that for a two-dimensional parabolic band the density of states per unit area, including spin, is m*/(πħ²), independent of energy. Hint: count k states in a circle.
5. Estimate the electronic heat capacity per mole of copper at 4 K using γ = 0.695 mJ/mol·K², and compare with the lattice term using a Debye temperature of 343 K and C_lattice ≈ (12π⁴/5)R(T/Θ_D)³.
6. The chemical potential of a semiconductor lies 0.30 eV below the conduction band edge at 300 K. By what factor does the conduction electron density change if μ moves 0.060 eV closer to the band edge, other things equal? Use the Boltzmann tail of f(E).

### Solutions

1. g(E_F) = 3n/(2E_F) = 3 × 2.65 × 10²⁸/(2 × 3.24) ≈ 1.23 × 10²⁸ m⁻³ eV⁻¹. Per atom, dividing by the atomic density 2.65 × 10²⁸ m⁻³, gives about 0.46 states per atom per eV — larger than copper's, because E_F is smaller while the electron count per atom is the same.
2. f = 0.10 requires exp((E − μ)/k_BT) = 9, so k_BT = 0.20 eV/ln 9 = 0.20/2.197 ≈ 0.091 eV, giving T ≈ 0.091/8.617 × 10⁻⁵ ≈ 1,060 K.
3. γ per unit volume is 1.0 × 10⁻³ J/mol·K² divided by 10⁻⁵ m³/mol, giving 100 J/m³·K². Then g(E_F) = 3γ/(π²k_B²) = 300/(π² × (1.381 × 10⁻²³)²) ≈ 1.6 × 10⁴⁷ states per m³ per joule. Multiplying by 1.602 × 10⁻¹⁹ J/eV gives about 2.6 × 10²⁸ states per m³ per eV, a typical metallic value.
4. States with wavevector below k fill a circle of area πk². With one orbital per (2π)²/A of k-space and two spins, N/A = 2πk²/(2π)² = k²/(2π). With E = ħ²k²/2m*, k² = 2m*E/ħ², so N/A = m*E/(πħ²) and g = d(N/A)/dE = m*/(πħ²), constant. Each two-dimensional subband contributes a step of this height.
5. C_el = γT = 0.695 × 4 ≈ 2.78 mJ/mol·K. C_lattice ≈ (12π⁴/5) × 8.314 × (4/343)³ ≈ 1,944 × 1.59 × 10⁻⁶ ≈ 3.1 mJ/mol·K. They are comparable at 4 K; below about 3.5 K the electronic term wins, which is why γ is extracted from low-temperature data.
6. In the Boltzmann tail, density ∝ exp(−(E_c − μ)/k_BT). Moving μ up by 0.060 eV multiplies the density by exp(0.060/0.0259) = exp(2.32) ≈ 10.2. Small movements of μ cause order-of-magnitude changes in carrier density: the lever that doping and gate voltages pull.

## Essay prompts

1. One quantity, g(E_F), appears in the electronic heat capacity, Pauli susceptibility, and screening length. Explain physically why the density of states at the Fermi level, rather than the total electron density, controls all three.
2. Compare the density of states of a three-dimensional metal, a two-dimensional electron gas, and a one-dimensional wire, all with parabolic bands. How would each shape show up in an optical absorption measurement, and why do device engineers care?
