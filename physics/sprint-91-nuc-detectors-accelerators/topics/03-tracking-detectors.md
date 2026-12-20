# Topic 3 — Tracking Detectors

A tracking detector records the path of a charged particle through a known magnetic field. From the curvature of that path one obtains the particle's momentum and charge sign; from the extrapolated origin, the point where it was created; from the pattern of hits, whether it decayed or interacted on the way. Tracking is the innermost layer of a modern collider detector, closest to the collision, because the vertex structure — distinguishing the primary collision from pileup vertices and from displaced decays of short-lived particles — is decided by the first few centimetres of measurement.

## Ionisation: the basic signal

Charged particles are detected because they ionise matter. A fast charged particle passing through a material loses energy at a rate described by the Bethe formula; near minimum ionisation the loss is about 2 MeV per gram per square centimetre of material traversed, rising at low velocity roughly as 1/β^2 and slowly at high energy. In a silicon sensor 300 μm thick, density 2.33 g/cm^3, a minimum-ionising particle deposits about 2 × 2.33 × 0.030 ≈ 0.14 MeV. Silicon creates one electron-hole pair per 3.6 eV deposited, so the signal is roughly 0.14 × 10^6/3.6 ≈ 39,000 electrons — small, but easily measured by low-noise electronics bonded directly to the sensor. In a gas detector the same physics gives far fewer primary electrons, so the charge is amplified: electrons drift toward a thin anode wire, accelerate in the intense field near it, and avalanche, multiplying the charge by factors of 10^4 to 10^5. Gas detectors are cheap per unit area and add little material, but their spatial resolution and rate capability are generally worse than silicon.

Neutral particles leave no track. Photons and neutrons are invisible to the tracker and must be caught later, in calorimeters. That blindness is itself information: an energy deposit in a calorimeter with no matching track is a photon or neutral-hadron candidate.

## Measuring momentum from curvature

In a solenoidal magnetic field aligned with the beam, a charged particle follows a helix. The radius of curvature ρ in the plane transverse to the beam gives the transverse momentum through the rigidity relation p_T = 0.300 B ρ, with p_T in GeV/c, B in tesla, ρ in metres. In practice one measures the sagitta: the deviation of the track's midpoint from the straight line joining its ends. For a track measured over lever arm L, the sagitta is approximately:

$$ s ≈ L^2/(8ρ) $$

With L = 1 m and B = 2 T, a 10 GeV/c track has ρ ≈ 16.7 m and sagitta about 7.5 mm, trivially measurable. A 100 GeV/c track has sagitta 0.75 mm, and a 1 TeV/c track only 75 μm. Momentum resolution therefore degrades linearly with momentum: σ(p_T)/p_T ∝ p_T σ_s/(B L^2), where σ_s is the sagitta measurement error. This is why trackers are large, fields are strong, and hit resolution is measured in tens of micrometres. At low momentum a different limit dominates: multiple Coulomb scattering, the accumulation of many small deflections in detector material, with typical angle θ_0 ≈ (13.6 MeV/(β p c)) √(x/X_0), where x/X_0 is the material thickness in radiation lengths. A 1 GeV/c particle crossing 1 percent of a radiation length scatters by about 1.4 mrad, which can exceed the curvature signal. Minimising material — thin sensors, light supports, services routed out of the acceptance — is a constant design battle, because material also causes photon conversions and hadronic interactions that fake or destroy tracks.

## Pixel and strip detectors

The innermost layers are pixel detectors: two-dimensional arrays of tiny sensor elements, typically tens of micrometres across, each read out individually. Pixels resolve the dense hit environment near the beam, where tracks from fifty pileup vertices overlap, and they measure the impact parameter — the distance of closest approach of a track to the primary vertex — with precision of tens of micrometres. That precision identifies heavy-flavour decays: a B hadron with cτ ≈ 450 μm, boosted by γ = 10, flies about 4.5 mm before decaying, so its daughter tracks miss the primary vertex by a clearly measurable amount. Tagging such displaced vertices is how bottom quarks are identified, central to Higgs and top-quark physics. Further out, where hit density falls, strip detectors — long thin electrodes giving one coordinate per layer, with stereo layers for the second — cover large areas with fewer channels. Modern trackers contain of order 10^8 readout channels, mostly pixels, and must survive radiation doses that would destroy ordinary electronics; sensors are cooled, often below 0 °C, to control leakage current after irradiation.

Older technologies still matter. Drift chambers measure the arrival time of ionisation electrons drifting in gas to infer distance from a wire, achieving about 100 μm resolution over cubic metres of volume at modest cost. Time projection chambers record full three-dimensional tracks in a gas volume with an electric drift field, and also measure ionisation density dE/dx for particle identification. The choice among technologies is a trade among resolution, material, rate capability, radiation hardness, and cost per area.

## Track reconstruction

Turning hits into tracks is a pattern-recognition problem. Algorithms seed candidate tracks from combinations of hits in the inner layers, then extend them outward with a Kalman filter, which propagates the track state and its uncertainties through the magnetic field and material, updating the estimate at each new hit. Hits inconsistent with the prediction are rejected; competing candidates sharing hits are resolved by quality criteria. The output is a set of fitted helices with momentum, direction, vertex association, and uncertainties. Efficiency exceeds 95 percent for isolated high-momentum tracks in clean conditions, but falls in dense jets, where many tracks overlap, and for low-momentum tracks that curl up in the field. Fake tracks, assembled from unrelated hits, must be kept rare because they pollute every downstream measurement.

> **Misconception:** The tracker photographs particles, so momentum is read off directly. In fact it records a handful of discrete ionisation deposits, each with finite resolution, in the presence of noise, dead channels, pileup hits, and scattering. Momentum is inferred from a fitted curvature whose precision worsens linearly with momentum, which is why a TeV muon momentum may be uncertain by tens of percent while a 10 GeV track is measured to better than a percent. A related error is assuming neutral particles are simply missed: their absence of a track, combined with calorimeter signals, is an active identification tool.

## Worked examples

**Example 1 — Sagitta and resolution.** A tracker with B = 3.8 T measures tracks over L = 1.1 m with sagitta resolution σ_s = 20 μm. Estimate σ(p_T)/p_T at p_T = 100 GeV/c. The radius is ρ = 100/(0.300 × 3.8) ≈ 87.7 m. Sagitta s = L^2/(8ρ) = 1.21/(702) ≈ 1.72 mm. Since p_T ∝ 1/s, σ(p_T)/p_T = σ_s/s = 20/1720 ≈ 1.2 percent. At 1 TeV/c the same calculation gives about 12 percent, illustrating the linear degradation.

**Example 2 — Signal in silicon.** A minimum-ionising particle crosses 200 μm of silicon. Mass thickness is 2.33 g/cm^3 × 0.020 cm = 0.0466 g/cm^2. Energy deposited ≈ 2 MeV cm^2/g × 0.0466 g/cm^2 ≈ 0.093 MeV. Electron-hole pairs ≈ 93,000 eV/3.6 eV ≈ 26,000. If the electronics noise is 1000 electrons, the signal-to-noise ratio is about 26, comfortable for efficient hit detection with a threshold set well above noise.

**Example 3 — Displaced vertex.** A D meson has cτ = 312 μm. It is produced with momentum 30 GeV/c; its mass is 1.86 GeV/c^2. Estimate its mean flight distance. γ ≈ E/(m c^2) ≈ √(30^2 + 1.86^2)/1.86 ≈ 30.06/1.86 ≈ 16.2. Mean flight = γ cτ ≈ 16.2 × 312 μm ≈ 5.1 mm. Pixel layers at radii of a few centimetres see daughter tracks that clearly do not point back to the primary vertex.

## Exercises

1. A track in a 2 T field has radius of curvature 5.0 m in the transverse plane. What is p_T, and what is the charge sign information contained in the curvature direction?
2. Over a lever arm of 0.80 m, a 50 GeV/c track in a 2 T field has what sagitta? If hit resolution limits sagitta error to 15 μm, estimate the momentum resolution.
3. Estimate the multiple-scattering angle for a 0.5 GeV/c pion crossing material totalling 5 percent of a radiation length. Compare with the bending angle over 0.5 m in a 2 T field.
4. A silicon layer is 150 μm thick. Estimate the most probable signal in electrons for a minimum-ionising particle, using the numbers of this topic. Why is the most probable value below the mean energy loss?
5. A B hadron flies 3.0 mm in the laboratory. Its cτ is 450 μm and its mass 5.28 GeV/c^2. Estimate γ and its momentum.
6. Explain why pixel detectors are placed closest to the beam and strip detectors further out, in terms of hit density, channel count, and cost.

### Solutions

1. p_T = 0.300 × 2 × 5.0 = 3.0 GeV/c. The sense of curvature relative to the field direction gives the charge sign: positive and negative particles curve in opposite directions.
2. ρ = 50/(0.300 × 2) ≈ 83 m. s = 0.64/(8 × 83) ≈ 0.64/667 ≈ 0.96 mm. σ(p)/p = 15/960 ≈ 1.6 percent.
3. θ_0 ≈ (13.6 MeV/500 MeV) × √0.05 ≈ 0.0272 × 0.224 ≈ 6.1 mrad. Bending: ρ = 0.5/(0.6) ≈ 0.83 m, angle over 0.5 m ≈ 0.5/0.83 ≈ 0.60 rad. Bending dominates here; scattering matters most at higher momentum or in more material, where it sets the low-momentum resolution floor in relative terms.
4. Mass thickness = 2.33 × 0.015 = 0.035 g/cm^2; mean deposit ≈ 0.070 MeV, about 19,000 pairs. The energy-loss distribution (Landau) has a long high-energy tail from rare hard collisions, so the mean exceeds the most probable value; detectors are calibrated on the most probable signal.
5. γ = 3.0 mm/0.45 mm ≈ 6.7. Momentum p ≈ γ m β c ≈ 6.7 × 5.28 ≈ 35 GeV/c, taking β ≈ 1. (More precisely β = √(1 − 1/γ^2) ≈ 0.989, giving about 35 GeV/c still.)
6. Hit density falls roughly as 1/r^2 from the interaction point, and unambiguous two-dimensional hits are essential where tracks are densest and vertexing precision is set. Pixels give that at high channel count and cost per area, affordable only for small inner layers. Further out, occupancy is low enough that strips, with far fewer channels per area, suffice.

## Essay prompts

1. Momentum resolution from tracking worsens with momentum, while calorimeter energy resolution improves with energy. Explain both scalings from first principles and discuss how a detector designer exploits their complementarity.
2. Material in a tracker is both the sensing medium and a source of error. Describe the competing effects — signal size, multiple scattering, photon conversion, hadronic interaction — and how modern designs balance them.
