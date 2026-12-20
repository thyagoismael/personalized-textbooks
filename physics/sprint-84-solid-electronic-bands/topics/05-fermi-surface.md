# Topic 5 — The Fermi Surface

At zero temperature, occupied states in k-space are separated from empty states by the **Fermi surface**, E_n(**k**) = E_F. Free electrons give a sphere; the periodic potential distorts it into necks, pockets, sheets, and open orbits. The states on it conduct, scatter, and respond to fields, so most low-energy properties of a metal are properties of its Fermi surface.

## From sphere to distorted surface

Start with the free-electron sphere and switch on a weak periodic potential. Near Brillouin zone faces, gaps open and the constant-energy surfaces bend to meet the faces at right angles, because the group velocity — the gradient of E — must be perpendicular to the zone face there (the band is flat in the normal direction at the boundary). The sphere is pulled and dented. If E_F lies below the gap at a zone face, the surface stays inside the zone, distorted but closed. If E_F cuts through the gap region, pieces of the surface are removed near the faces and the remaining parts reconnect in the repeated-zone picture.

Copper is the classic example. Its Fermi surface is mostly spherical but bulges out to touch the hexagonal faces of the face-centred cubic Brillouin zone, forming narrow **necks**. In the repeated zone scheme the surface is a connected network: spheres joined by necks. The necks occupy a small fraction of the area yet dominate some measurements, because orbits through necks have different topology from orbits around the belly of the sphere. Silver and gold have similar surfaces with smaller necks; the alkali metals have nearly perfect spheres that do not touch the zone faces at all.

Several bands crossing E_F give several Fermi surface sheets, as in transition metals. Semimetals such as bismuth and graphite have tiny electron and hole pockets from slight band overlap, with carrier densities around 10²⁴–10²⁵ m⁻³, four orders below a normal metal, and correspondingly dramatic magnetotransport.

## Electron-like, hole-like, open and closed

A Fermi surface sheet encloses either occupied states (electron-like) or empty states (hole-like), depending on whether E increases or decreases as one moves outward through the surface. A nearly full band has a small hole pocket around its maximum: the empty states near the top behave as positively charged carriers, the holes of Topic 7. Hall effect signs, thermopower signs, and magnetoresistance all depend on the balance of electron-like and hole-like sheets. This resolves the free-electron failure noted in Topic 1: metals with positive Hall coefficients simply have dominant hole-like Fermi surfaces.

In a magnetic field, an electron's k-space motion follows the intersection of the Fermi surface with a plane perpendicular to the field, because energy and the component of crystal momentum along the field are conserved in the semiclassical picture. If that intersection is a closed loop, the orbit is **closed** and the motion in real space is a closed cyclotron-like orbit. If the surface is connected across zone boundaries so the intersection runs indefinitely through repeated zones, the orbit is **open**. Open orbits produce strongly anisotropic, non-saturating magnetoresistance: for certain field directions the resistance grows quadratically with field without limit, for others it saturates. Mapping which directions give open orbits is a direct probe of Fermi surface connectivity.

## Measuring the Fermi surface

The Fermi surface is measurable with remarkable precision, historically by quantum oscillations and now also by spectroscopy. In a strong magnetic field, allowed k-space orbits are quantised into Landau tubes; as the field varies, tubes sweep through the Fermi surface and properties such as magnetisation oscillate periodically in 1/B. This is the **de Haas–van Alphen effect**. The period measures an extremal cross-sectional area A_ext of the Fermi surface perpendicular to the field:

$$ Δ(1/B) = 2πe / (ħA_ext), \quad F = ħA_ext / (2πe) $$

where F, the oscillation frequency in tesla, is the quantity usually quoted. For a spherical surface with k_F = 1.36 × 10¹⁰ m⁻¹ (copper), A_ext = πk_F² ≈ 5.81 × 10²⁰ m⁻² and F ≈ 61,000 T. Real copper shows a belly frequency near that value and a much smaller neck frequency, confirming the necked shape. Rotating the field maps areas in all directions and reconstructs the surface.

Observing oscillations needs clean samples and low temperature: ω_cτ much greater than 1 so orbits complete before scattering, and k_BT much less than ħω_c so thermal smearing does not wash out Landau spacing. At B = 10 T with m* = m, ħω_c ≈ 1.16 meV, about 13 K, so experiments run at a few kelvin in metals pure enough for millimetre mean free paths. The reward is areas measured to parts in 10⁴.

**Angle-resolved photoemission spectroscopy** (ARPES) maps the surface directly: photons eject electrons whose energy and angle reconstruct E(**k**) for occupied states, resolving a few meV. It is surface-sensitive, probing the top nanometre, whereas quantum oscillations probe the bulk; the two complement each other.

## Fermi surface instabilities

A Fermi surface can be unstable. If large portions of the surface are parallel and separated by a single wavevector **Q** — **nesting** — then the electronic susceptibility at **Q** is enhanced, and the system may lower its energy by developing a periodic modulation with wavevector **Q**: a charge density wave, a spin density wave, or a structural distortion. The one-dimensional case is extreme: the Fermi surface is two points at ±k_F, perfectly nested by Q = 2k_F, and a one-dimensional metal distorts (the Peierls instability), opening a gap at E_F and becoming an insulator. Quasi-one-dimensional and layered materials show partial versions of this. Chromium's spin density wave and the charge density waves in layered dichalcogenides are Fermi-surface-driven orders.

Superconductivity is also a Fermi surface instability: a weak attraction near E_F pairs electrons into Cooper pairs and opens a gap, with g(E_F), Fermi velocity, and surface geometry setting the transition temperature and gap structure. If a gap opens over only part of the surface, the rest keeps conducting.

## The Luttinger theorem and counting

The **Luttinger theorem** states that the volume enclosed by the Fermi surface, counting electron-like sheets positively and hole-like negatively modulo filled bands, is fixed by electron density even with interactions, provided the system is a Fermi liquid. Interactions distort the surface and renormalise masses but cannot change its volume without a phase transition — why mean-field Fermi surfaces match experiment so well. Apparent failure signals physics beyond the Fermi liquid.

> **Misconception:** The Fermi surface is the sample's outer skin. It is a surface in momentum space, sized by electron density, not sample dimensions. Nor do electrons deep inside the Fermi sea conduct: neighbouring states are occupied, so only the thin shell at the surface responds. The interior matters by fixing where the surface sits.

## Worked examples

**Example 1 — Oscillation frequency of a spherical surface.** A metal has k_F = 9.22 × 10⁹ m⁻¹ (sodium). The extremal area is A = πk_F² ≈ 2.67 × 10²⁰ m⁻². The de Haas–van Alphen frequency is F = ħA/(2πe) = (1.055 × 10⁻³⁴ × 2.67 × 10²⁰)/(2π × 1.602 × 10⁻¹⁹) ≈ 28,000 T. The period in inverse field is Δ(1/B) = 1/F ≈ 3.6 × 10⁻⁵ T⁻¹, so between 10 T and 11 T (Δ(1/B) ≈ 0.0091 T⁻¹) there are roughly 250 oscillations.

**Example 2 — Pocket carrier density.** A semimetal has a spherical electron pocket with k_F = 1.0 × 10⁸ m⁻¹. The carrier density is n = k_F³/3π² ≈ 3.4 × 10²² m⁻³, about a million times smaller than copper's. The Fermi energy, if m* = 0.1m, is E_F = ħ²k_F²/(2m*) = 3.81 × (0.010)²/0.1 eV with k_F = 0.010 Å⁻¹, giving about 3.8 meV. Such small Fermi energies mean temperature and magnetic field are large perturbations, explaining semimetals' dramatic magnetotransport.

**Example 3 — Conditions for quantum oscillations.** A metal has m* = 0.50m and relaxation time τ = 1.0 × 10⁻¹¹ s at low temperature. The cyclotron frequency at B = 5 T is ω_c = eB/m* = 1.602 × 10⁻¹⁹ × 5/(0.50 × 9.11 × 10⁻³¹) ≈ 1.76 × 10¹² rad/s, so ω_cτ ≈ 17.6, much greater than 1: orbits complete many times before scattering. The Landau spacing ħω_c ≈ 1.16 meV corresponds to 13 K, so measurements below about 2 K keep thermal smearing small compared with the spacing.

## Exercises

1. A spherical Fermi surface has extremal area A_ext = 4.0 × 10²⁰ m⁻². Find k_F, the de Haas–van Alphen frequency F, and n.
2. Explain why the Fermi surface meets a Brillouin zone face at right angles, using the group velocity and the flatness of E(k) normal to the face.
3. A metal shows non-saturating magnetoresistance growing as B² for field along one crystal direction but saturating for another. What does this imply about its Fermi surface, and how would you test the implication further?
4. Bismuth has carrier density around 3 × 10²⁴ m⁻³. Treating a pocket as spherical, estimate k_F and the ratio of its Fermi surface area to copper's.
5. In one dimension, a half-filled tight-binding band has k_F = π/2a. What nesting vector Q connects the Fermi points, and what real-space period does the resulting Peierls distortion have? What happens to the spectrum?
6. A quantum oscillation frequency is F = 500 T. Find the extremal area and, if the orbit is circular, k_F and the carrier density of that pocket.

### Solutions

1. A = πk_F² gives k_F = √(4.0 × 10²⁰/π) ≈ 1.13 × 10¹⁰ m⁻¹. F = ħA/(2πe) ≈ (1.055 × 10⁻³⁴ × 4.0 × 10²⁰)/(1.007 × 10⁻¹⁸) ≈ 41,900 T. n = k_F³/3π² ≈ 4.9 × 10²⁸ m⁻³.
2. The Fermi surface is a constant-energy surface, so its normal is parallel to ∇_kE, hence to the group velocity. At a zone face the band is flat in the direction normal to the face (dE/dk_normal = 0 by the symmetry argument of Topic 2), so the velocity has no normal component and ∇_kE lies in the face plane. The surface normal lying in the face plane means the Fermi surface itself meets the face at right angles.
3. Non-saturating B² magnetoresistance indicates open orbits for that field direction: the Fermi surface is connected across zone boundaries so that orbits in the plane perpendicular to B run indefinitely. Saturating behaviour in another direction means closed orbits there. Test by rotating the field and mapping the angular ranges of non-saturation, and compare with the connectivity predicted by a band calculation; quantum oscillations should show only closed-orbit frequencies.
4. k_F = (3π²n)^(1/3) = (3π² × 3 × 10²⁴)^(1/3) ≈ 4.5 × 10⁸ m⁻¹. The area πk_F² is smaller than copper's by (4.5 × 10⁸/1.36 × 10¹⁰)² ≈ 1.1 × 10⁻³, about a thousandfold. Real bismuth pockets are ellipsoidal and several in number, but the scale is right.
5. Fermi points at ±π/2a are connected by Q = 2k_F = π/a. The distortion has period 2π/Q = 2a: alternating short and long bonds, dimerisation. The new periodicity opens a gap at E_F, the band splits into filled lower and empty upper sub-bands, and the chain becomes an insulator (or semiconductor).
6. A_ext = 2πeF/ħ = 2π × 1.602 × 10⁻¹⁹ × 500/1.055 × 10⁻³⁴ ≈ 4.77 × 10¹⁸ m⁻². For a circular orbit k_F = √(A/π) ≈ 1.23 × 10⁹ m⁻¹, and n = k_F³/3π² ≈ 6.3 × 10²⁵ m⁻³, a small pocket by metallic standards, typical of a semimetal or a doped semiconductor.

## Essay prompts

1. "Almost every low-energy property of a metal is a property of its Fermi surface." Defend this claim with at least three distinct phenomena, explaining in each case why states deep inside the Fermi sea do not participate.
2. Compare quantum oscillations and ARPES as ways of measuring Fermi surfaces: what each measures directly, bulk versus surface sensitivity, sample requirements, and what each can reveal that the other cannot.
