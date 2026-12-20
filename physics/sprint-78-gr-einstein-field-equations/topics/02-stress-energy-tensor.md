# Topic 2 — The Stress-Energy Tensor

Newtonian gravity has one source: mass density ρ, a single number at each point. General relativity cannot be so simple, because special relativity already taught us that mass is a form of energy, that energy and momentum form a unified object, and that different observers slice that object differently. A source that all observers can agree on must therefore be a tensor, packaging everything about matter and radiation that can gravitate. That package is the stress-energy tensor T_{μν}, the right-hand side of the field equations. This topic introduces it at the level needed for the rest of the sprint: what its components mean, why pressure gravitates, and how conservation of energy and momentum is written in curved spacetime.

## Reading the components

Choose, at some event, a local observer — an observer in free fall, in whose small laboratory special relativity holds. Relative to that observer's time and space axes, the components of T_{μν} have direct meanings. The time-time component, T_{00}, is the energy density: energy per unit volume, including rest-mass energy ρc^{2}, kinetic energy, internal thermal energy, and radiation energy. The time-space components, T_{0i}, describe momentum density, equivalently energy flux: how much energy crosses a surface per unit area per unit time, divided by c. The space-space components, T_{ij}, are stresses: the diagonal ones, T_{11}, T_{22}, T_{33}, are pressures along each axis (force per unit area), and the off-diagonal ones are shear stresses, sideways forces per unit area. A compact way to remember the layout: T_{μν} is the flux of the μ-component of four-momentum across a surface of constant x^{ν}. Energy and momentum are what flow; the tensor says how they flow in every direction.

Because T_{μν} is a tensor, observers moving relative to each other measure different components, but they are describing the same object, related by Lorentz transformations in the local frame. This is exactly the generalisation Newton needed: in a world where energy and momentum mix under boosts, the gravitational source must be the whole package, not one frame-dependent piece of it. A fast-moving particle gravitates more than the same particle at rest, because its energy is larger; a compressed gas gravitates slightly more than the same gas expanded, because pressure contributes.

## Simple examples: dust, perfect fluid, radiation, vacuum

Four idealisations cover most applications. **Dust** is matter with negligible pressure: a cloud of particles moving together, like stars in a galaxy to a good approximation. In the rest frame of the dust, only T_{00} = ρc^{2} is nonzero. **A perfect fluid** adds isotropic pressure p, the same in all directions, with no viscosity or heat flow: in its rest frame T_{μν} is diagonal with entries (ρc^{2}, p, p, p), where ρ now includes internal energy. This models stellar interiors and cosmology. **Radiation**, such as the photon gas inside a star or the cosmic microwave background, is a perfect fluid with a specific relation between pressure and energy density: p = u/3, where u = ρc^{2} is the energy density. The factor of one third comes from averaging photon momentum flux over directions. **Vacuum energy**, associated with the cosmological constant, is the strangest case: energy density u with pressure p = −u, negative pressure, the same for every observer, which is why it can be moved to the geometry side of the equations as Λg_{μν}.

The relative size of pressure and energy density decides whether pressure matters gravitationally. For ordinary matter it is minuscule: water has ρc^{2} ≈ 9×10^{19} J/m^{3}, while atmospheric pressure is about 10^{5} Pa, a ratio of 10^{−15}. Even at the centre of the Sun, where pressure reaches about 2.5×10^{16} Pa and density about 1.5×10^{5} kg/m^{3}, the ratio p/(ρc^{2}) is only about 2×10^{−6}. Pressure's gravitational effect is therefore negligible in everyday and even stellar contexts — but in neutron stars, where densities approach nuclear density and pressures become a substantial fraction of ρc^{2}, it is decisive: pressure both supports the star and, by gravitating, helps crush it. That double role sets a maximum mass for neutron stars, a theme Topic 8 returns to.

## Conservation in curved spacetime

In flat spacetime, conservation of energy and momentum is the statement that the divergence of T_{μν} vanishes: ∂^{μ}T_{μν} = 0, four equations expressing that energy and each component of momentum are neither created nor destroyed, only moved around. In curved spacetime, ordinary derivatives must be replaced by covariant derivatives, which account for the changing geometry, giving

$$ ∇^{μ} T_{μν} = 0 $$

This is not an extra assumption pasted onto the theory. The geometry side of the field equations obeys an identical identity, ∇^{μ}G_{μν} = 0, true for any metric whatsoever — a consequence of the symmetries of curvature known as the Bianchi identities. Since the field equations equate G_{μν} to a constant times T_{μν}, conservation of stress-energy follows automatically. Einstein regarded this as a strong sign the equations were right: the geometry was telling matter to conserve energy-momentum, and matter had no choice.

One caution: ∇^{μ}T_{μν} = 0 is a local conservation law. It does not always integrate up to a globally conserved total energy, because in a general curved, time-dependent spacetime there may be no symmetry that defines one. In an expanding universe, photons lose energy to redshift and the total radiation energy in a comoving volume genuinely decreases; no local law is violated, because the energy is not destroyed at any event — the geometry changes between events. Global energy in general relativity is a subtle topic; local conservation is exact and non-negotiable.

## Why everything gravitates

The stress-energy tensor embodies the principle that all energy gravitates, in whatever form: rest mass, kinetic energy, heat, light, pressure, stress in a stretched cable, electromagnetic fields. This is forced by the equivalence principle. If some form of energy did not gravitate, one could build a perpetual-motion-style argument: convert gravitating energy into the non-gravitating form at the bottom of a tower, lift it for free, convert back at the top, and extract work from nothing. The universality of T_{μν} as the source closes every such loophole. It also means binding energy gravitates negatively: a bound system weighs less than its parts, by exactly the binding energy divided by c^{2}, as measured in nuclear masses.

> **Misconception:** Only mass gravitates; pressure and light are weightless and do not curve spacetime. In fact the source is the full stress-energy tensor. Light has energy and momentum flux, so a beam of light both responds to gravity and produces it. Pressure gravitates too, negligibly in ordinary matter because p is tiny compared with ρc^{2}, but crucially in neutron stars and the early universe. A related error is treating T_{μν} = 0 as "nothing there, so flat": the tensor describes matter at an event, while curvature at that event can be produced by matter elsewhere and propagated through vacuum.

## Worked examples

**Example 1 — Pressure versus energy density in steel.** Steel has density about 7800 kg/m^{3}, so ρc^{2} ≈ 7800 × 9×10^{16} ≈ 7.0×10^{20} J/m^{3}. A steel beam under a large stress of 10^{9} Pa (1 GPa, near yielding) has stress-to-energy-density ratio 10^{9}/7.0×10^{20} ≈ 1.4×10^{−12}. The gravitational effect of the stress is twelve orders below that of the mass-energy: utterly negligible for engineering, exactly as everyday experience suggests.

**Example 2 — Radiation pressure in the Sun's core.** At the Sun's centre the temperature is about 1.5×10^{7} K. Radiation energy density is u = aT^{4} with a = 7.57×10^{−16} J/(m^{3}·K^{4}), giving u ≈ 7.57×10^{−16} × (1.5×10^{7})^{4} ≈ 3.8×10^{13} J/m^{3}, and radiation pressure p = u/3 ≈ 1.3×10^{13} Pa. Total central pressure is about 2.5×10^{16} Pa, so radiation supplies only about 0.05 percent of the support in the Sun — gas pressure dominates. In much more massive stars, radiation pressure takes over, which limits how massive a star can be.

**Example 3 — A perfect fluid star's source term.** For a static star, the field equations in the weak-field limit give ∇^{2}Φ = 4πG(ρ + 3p/c^{2}) when all components are accounted for: pressure contributes with a factor of three because it appears in all three spatial diagonal entries. At the Sun's centre, 3p/c^{2} = 3 × 2.5×10^{16}/9×10^{16} ≈ 0.83 kg/m^{3}, against ρ ≈ 1.5×10^{5} kg/m^{3}: a correction of about 6×10^{−6}. In a neutron-star core with p ≈ 0.1ρc^{2}, the same term adds 30 percent to the effective gravitating density.

## Exercises

1. Write down the nonzero components of T_{μν} in the rest frame for (a) dust of density ρ, (b) a perfect fluid with density ρ and pressure p, (c) radiation of energy density u.
2. Compute p/(ρc^{2}) for air at atmospheric pressure (p = 1.01×10^{5} Pa, ρ = 1.2 kg/m^{3}) and for a neutron-star core with ρ = 10^{18} kg/m^{3} and p = 10^{34} Pa.
3. A box contains radiation of total energy E. By how much does the box's mass exceed the mass of the empty box, if E = 9×10^{13} J?
4. Explain, using the tower argument or otherwise, why heat energy must gravitate if rest-mass energy does.
5. The cosmic microwave background has energy density about 4×10^{−14} J/m^{3}. Compute its pressure and its equivalent mass density u/c^{2}. Compare with the mean density of matter in the universe, about 3×10^{−27} kg/m^{3}.
6. Why does ∇^{μ}T_{μν} = 0 not guarantee a conserved total energy for the universe as a whole? Give the photon-redshift example.

### Solutions

1. (a) Only T_{00} = ρc^{2}. (b) Diagonal: (ρc^{2}, p, p, p). (c) Diagonal: (u, u/3, u/3, u/3).
2. Air: ρc^{2} ≈ 1.2 × 9×10^{16} = 1.08×10^{17} J/m^{3}; ratio ≈ 9×10^{−13}. Neutron-star core: ρc^{2} = 10^{18} × 9×10^{16} = 9×10^{34} J/m^{3}; ratio = 10^{34}/9×10^{34} ≈ 0.11. Pressure is negligible in air, an 11-percent effect in the core.
3. Δm = E/c^{2} = 9×10^{13}/9×10^{16} = 10^{−3} kg, one gram. Enormous energy, modest mass: the c^{2} conversion cuts both ways.
4. Suppose heat did not gravitate. Heat a mass at the bottom of a tower, converting gravitating rest energy into non-gravitating heat; lift it, now lighter, doing less work; cool it at the top, recovering the heat; drop it, extracting more work than the lift cost. Repeat for free energy. Equivalence-principle consistency forbids this, so all energy forms gravitate equally.
5. p = u/3 ≈ 1.3×10^{−14} Pa. Equivalent density u/c^{2} ≈ 4×10^{−14}/9×10^{16} ≈ 4.4×10^{−31} kg/m^{3}, about ten thousand times less than the mean matter density today — radiation dominated only in the early universe.
6. The law is local: at each event, energy-momentum flows are balanced. A global total requires a time-translation symmetry of the spacetime, which an expanding universe lacks. Photons redshift as space expands, each losing energy, with no event at which energy is destroyed and no local violation.

## Essay prompts

1. Newton needed one number, ρ, as the source of gravity; Einstein needs ten components. Explain what physical facts force this enlargement, and what each group of components means to a local observer.
2. "Pressure supports a star against gravity, yet in general relativity pressure also causes gravity." Explain both roles, estimate where each matters, and discuss the consequence for the maximum mass of a neutron star.
