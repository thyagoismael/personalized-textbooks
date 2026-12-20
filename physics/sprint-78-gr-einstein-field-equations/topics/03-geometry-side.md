# Topic 3 — The Geometry Side: Einstein Tensor and Cosmological Constant

The right-hand side of the field equations, the stress-energy tensor, describes matter. The left-hand side describes geometry, and it took Einstein years to find the correct object to put there. The difficulty was not writing down something involving curvature; it was finding the particular combination of curvature that is automatically conserved, matching the conservation of stress-energy, and that reduces to Newtonian gravity in the weak-field limit. This topic explains, at an introductory level, what the Einstein tensor is, why its conservation identity matters, and where the cosmological constant Λ fits — including the famous story of Einstein introducing it, regretting it, and being partly vindicated by the discovery that the universe's expansion is accelerating.

## Curvature, briefly

The previous sprint introduced the metric g_{μν} and the idea that curvature is measured by tidal effects: nearby freely falling particles accelerate relative to each other, and that relative acceleration cannot be transformed away. The complete local description of curvature is the Riemann tensor, with twenty independent components in four dimensions. It answers the question: if two test particles start at rest relative to each other, separated by a small vector, how does their separation accelerate? Contracting (summing over) one pair of indices of the Riemann tensor gives the Ricci tensor R_{μν}, with ten components, which captures how volumes are distorted: a small ball of freely falling test particles initially at rest will change its volume at a rate set by the Ricci curvature. Contracting again gives the Ricci scalar R, a single number.

The Einstein tensor is the specific combination

$$ G_{μν} = R_{μν} − (1/2) R g_{μν} $$

The subtraction of half the scalar term looks like a fudge, but it is forced. The plain Ricci tensor does not obey a conservation identity; its divergence is not zero. The Einstein combination does: ∇^{μ}G_{μν} = 0 identically, for every metric, as a consequence of the Bianchi identities, the symmetry relations curvature must satisfy. Since the matter side obeys ∇^{μ}T_{μν} = 0, only a divergence-free geometric object can be equated to it consistently. Einstein's near-misses in 1913–1915 included equations that failed exactly this test. The factor of one half is the unique choice that makes the identity work in four dimensions.

Physically, the Einstein tensor measures the part of curvature directly tied to matter at that event: roughly, how the volume of a small ball of test particles begins to shrink or grow. The remaining curvature — the Weyl part, ten of the twenty components — describes tidal distortion that preserves volume, the part that exists in vacuum, propagates as gravitational waves, and reaches across empty space from distant masses. The field equations constrain the Ricci part directly; the Weyl part is then determined by boundary conditions and propagation, much as the electric field in a charge-free region is determined by charges elsewhere.

## Fixing the coupling constant

With the form G_{μν} = κT_{μν} established, one number remains: κ. It is fixed by the Newtonian limit. For slow motion in a weak static field, the metric component g_{00} is related to the Newtonian potential by g_{00} ≈ −(1 + 2Φ/c^{2}) (with the sign convention used here), and the time-time component of the field equations becomes ∇^{2}Φ = (κc^{4}/2)ρ. Demanding this equal Poisson's equation, ∇^{2}Φ = 4πGρ, gives κ = 8πG/c^{4}. Every factor is thereby accounted for: the 8π is not decoration but the price of agreeing with Newton. Once κ is fixed this way, the theory has no adjustable parameters at all — no dial to turn if a prediction fails. That austerity is a large part of general relativity's scientific force: Mercury's perihelion, light bending, and gravitational redshift all came out of the same equations with the same constant measured in tabletop experiments.

## The cosmological constant

One addition is permitted by the mathematics: a term Λg_{μν}, where Λ is a constant. It is allowed because the metric itself is divergence-free, ∇^{μ}g_{μν} = 0, so adding it does not spoil conservation. Einstein added it in 1917 to permit a static universe, the then-universal assumption: without Λ, his equations predicted that a universe filled with matter must expand or contract. When Hubble's observations in 1929 showed expansion, Einstein dropped the term, reportedly calling it his greatest blunder. The story did not end there. In 1998, observations of distant supernovae showed the expansion is accelerating, exactly the behaviour a small positive Λ produces. The modern value is about Λ ≈ 1.1×10^{−52} m^{−2}.

Moved to the matter side, Λ behaves as a uniform energy density u = Λc^{4}/(8πG) ≈ 5.3×10^{−10} J/m^{3}, equivalent to a mass density of about 5.9×10^{−27} kg/m^{3} — a few hydrogen atoms per cubic metre, comparable to the mean density of matter in the universe. That is why Λ matters cosmologically but nowhere else: inside the Solar System its effect is fantastically small. The curvature scale it implies, 1/√Λ ≈ 10^{26} m, is the size of the observable universe. Why Λ has this tiny nonzero value, rather than zero or the enormous value naive quantum-field estimates suggest, is one of the deepest open problems in physics — the cosmological constant problem. For this sprint, Λ is a footnote with a large moral: the equations permitted a term that experiment first seemed to exclude and then required.

## What solving the equations means

To solve the field equations is to find a metric g_{μν} — ten functions of space and time — such that the Einstein tensor computed from it matches the stress-energy of the matter present, with suitable conditions at boundaries or at an initial moment. Symmetries are the solver's best friend. Assume the spacetime is static and spherically symmetric and the ten functions collapse to one or two functions of radius alone; that is how Schwarzschild found the first exact solution within months of publication, the subject of Topic 4. Assume instead that the universe is homogeneous and isotropic on large scales and the metric collapses to a single scale factor a(t); that is cosmology, a later sprint. Without symmetry, one turns to approximation — weak-field expansions for the Solar System — or to numerical relativity on supercomputers.

> **Misconception:** The Einstein tensor is just "the curvature", so G_{μν} = 0 means spacetime is flat. The Einstein tensor is a specific combination of Ricci curvature, chosen for its conservation identity; the full curvature also includes the Weyl part, which survives in vacuum. Outside a star G_{μν} = 0 exactly, yet tides, orbits, and light bending all reveal curvature. A second error: Λ was Einstein's blunder and is now known to be zero. Current observations require a small positive value; the blunder, if any, was assuming a static universe.

## Worked examples

**Example 1 — Curvature scale inside Earth.** Inside matter of density ρ, the Einstein tensor is of order κρc^{2} = 8πGρ/c^{2}. For Earth's mean density 5514 kg/m^{3}, this is 8π × 6.674×10^{−11} × 5514/9×10^{16} ≈ 1.0×10^{−22} m^{−2}. The associated curvature radius, 1/√(10^{−22}) = 10^{11} m, is about 15,000 Earth radii — roughly the Earth–Sun distance. Even inside a planet, spacetime is curved only on astronomical scales; that is why flat-space physics works so well locally.

**Example 2 — Why Λ is invisible locally.** The acceleration produced by Λ at distance r from a mass is of order Λc^{2}r/3. At r = 1 astronomical unit (1.5×10^{11} m), this is 1.1×10^{−52} × 9×10^{16} × 1.5×10^{11}/3 ≈ 5×10^{−25} m/s^{2}, compared with the Sun's gravitational acceleration at Earth of about 6×10^{−3} m/s^{2}. The ratio is below 10^{−22}: no Solar System measurement will ever see it. At r = 10^{26} m the same formula gives about 3×10^{−10} m/s^{2}, comparable to the gravitational pull of cosmic matter densities — hence its cosmological importance.

**Example 3 — Checking the coupling by dimensions.** Curvature has units m^{−2}. Energy density has units J/m^{3} = kg/(m·s^{2}). The coupling must therefore have units m^{−2} divided by kg/(m·s^{2}), that is s^{2}/(kg·m). Now G has units m^{3}/(kg·s^{2}) and c^{4} has m^{4}/s^{4}, so G/c^{4} has units s^{2}/(kg·m), as required. Dimensional analysis alone says the coupling is built from G and c; the Newtonian limit fixes the 8π.

## Exercises

1. The Riemann tensor has 20 independent components in four dimensions, the Ricci tensor 10. How many components does the Weyl tensor have, and what physical effects does it describe?
2. Estimate the curvature radius 1/√(8πGρ/c^{2}) inside a neutron star of density 10^{18} kg/m^{3}. Compare with the star's radius, 12 km.
3. Compute the energy density equivalent of Λ = 1.1×10^{−52} m^{−2} and its equivalent mass density. Compare with the density of water.
4. Why can a term Λg_{μν} be added to the field equations without violating conservation, while a term proportional to R_{μν} alone (without the −(1/2)Rg_{μν} subtraction) cannot serve as the left-hand side?
5. If κ were fixed by demanding agreement with Newton, what freedom remains to adjust the theory's predictions for light bending or Mercury? What does this imply if a prediction had failed?
6. Estimate Λc^{2}r/3 at the distance of the Moon, 3.84×10^{8} m, and compare with Earth's gravitational acceleration there, about 2.7×10^{−3} m/s^{2}.

### Solutions

1. 20 − 10 = 10 components. The Weyl tensor describes volume-preserving tidal distortion, the curvature present in vacuum, and gravitational waves.
2. 8πGρ/c^{2} ≈ 1.87×10^{−26} × 10^{18} = 1.87×10^{−8} m^{−2} (using 8πG/c^{2} ≈ 1.87×10^{−26} SI). Curvature radius ≈ 1/√(1.87×10^{−8}) ≈ 7300 m, comparable to the 12 km radius: spacetime inside a neutron star is curved on the scale of the star itself.
3. u = Λc^{4}/(8πG) ≈ 1.1×10^{−52} × 8.1×10^{33}/1.68×10^{−9} ≈ 5.3×10^{−10} J/m^{3}. Mass equivalent u/c^{2} ≈ 5.9×10^{−27} kg/m^{3}, about 10^{−29} of water's density.
4. ∇^{μ}g_{μν} = 0 identically, so the Λ term is automatically divergence-free, matching ∇^{μ}T_{μν} = 0. The Ricci tensor alone has nonzero divergence in general; only the Einstein combination R_{μν} − (1/2)Rg_{μν} is identically divergence-free, by the Bianchi identities.
5. None. With κ fixed by the Newtonian limit, the theory has no free parameters; light bending and Mercury's perihelion are forced predictions. Had they failed, the theory would have been falsified, not adjusted.
6. Λc^{2}r/3 ≈ 1.1×10^{−52} × 9×10^{16} × 3.84×10^{8}/3 ≈ 1.3×10^{−27} m/s^{2}, about 5×10^{−25} of Earth's pull there. Utterly negligible.

## Essay prompts

1. Einstein spent years finding the left-hand side of his equations. Explain the two requirements — conservation and the Newtonian limit — that singled out the Einstein tensor and fixed the coupling, and why meeting them left the theory with no adjustable parameters.
2. Tell the story of the cosmological constant from 1917 to the accelerating universe, quantitatively: what value is observed, what energy density it corresponds to, and why it matters only on the largest scales.
