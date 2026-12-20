# Topic 5 — Particle Identification and Muon Chambers

Momentum and energy alone do not say what a particle is. A track of 5 GeV/c could be a pion, kaon, proton, electron, or muon, and the physics interpretation differs completely in each case. Particle identification (PID) combines every measurable property — velocity, ionisation density, shower shape, penetration, decay pattern — to assign the most probable identity. Muons occupy a special place: they are the only charged particles that routinely penetrate the calorimeters, so a dedicated muon system forms the outermost layer of a collider detector.

## Velocity measurement: time of flight and Cherenkov light

If momentum p is known from tracking and velocity β = v/c is measured independently, mass follows from p = γ m β c. At low momentum, mass differences produce large velocity differences. Time-of-flight detectors measure arrival time over a known path with resolution of tens of picoseconds. Over a 2 m flight path, a 2 GeV/c pion (β ≈ 0.9976) takes 6.69 ns, a kaon of the same momentum (β ≈ 0.9709) takes 6.87 ns, and a proton (β ≈ 0.9053) takes 7.37 ns. Pion-kaon separation at this momentum therefore needs timing precision well below the 0.18 ns difference — achievable with modern scintillator or resistive-plate detectors at the 50 ps level, but increasingly hard at higher momentum where all velocities approach c and differences shrink as 1/p^2.

Cherenkov radiation gives a sharper velocity handle. A charged particle moving faster than light in a medium, β > 1/n, emits a cone of light at angle cos θ_c = 1/(nβ). Below threshold it emits nothing. The threshold momentum depends on mass: for refractive index n = 1.05, the threshold γ is 1/√(1 − 1/n^2) ≈ 3.28, giving threshold momenta of about 0.44 GeV/c for pions and 1.54 GeV/c for kaons. A radiator chosen so pions radiate and kaons do not, or measuring the cone angle precisely in a ring-imaging Cherenkov (RICH) detector, separates species over a wide momentum range. Gas radiators with n barely above 1 extend identification to tens of GeV/c, where the cone angle for β ≈ 1 in a medium with n = 1.001 is only about 2.6 degrees and must be measured to milliradian precision. Transition radiation, emitted when a relativistic particle crosses many boundaries between media, depends on γ and helps separate electrons from pions, since at fixed momentum the electron's γ is hundreds of times larger.

## Ionisation density and shower shape

The same dE/dx that makes tracking possible also identifies particles: at fixed momentum, heavier particles are slower and ionise more, following the 1/β^2 rise of the Bethe formula at low β, while at high βγ the relativistic rise and its saturation give weaker separation. Gas trackers with many samples measure dE/dx to a few percent, enough to separate pions from kaons over useful momentum ranges. Electrons are identified by combining a track with an electromagnetic shower of matching energy, E/p ≈ 1, narrow shower shape, and little hadronic leakage; pions fake electrons when they shower early or when a π^0 overlaps the track, so rejection factors of 10^4 or more require every handle at once. Photons are electromagnetic showers with no track and shower shapes consistent with a single photon rather than two merged photons from a π^0. Tau leptons, which decay within a fraction of a millimetre, are identified by narrow jets with one or three charged tracks and significant missing energy from neutrinos.

No single method covers all momenta. A well-designed detector layers them: time of flight at low momentum, dE/dx and Cherenkov in the middle, shower shape and penetration at high momentum. Identification is ultimately probabilistic — likelihood ratios comparing hypotheses — and analyses quote efficiency and misidentification rates measured in data with clean control samples, such as Z boson decays to lepton pairs.

## Why muons penetrate

The muon is a heavy electron: mass 105.66 MeV/c^2, about 207 times the electron mass, with no strong interaction. Two consequences follow. First, bremsstrahlung, which scales inversely with mass squared, is suppressed by a factor near 40,000 relative to electrons, so muons do not shower electromagnetically at collider energies. Second, they do not interact hadronically. A muon therefore loses energy almost purely by ionisation, about 2 MeV per gram per square centimetre, and can cross metres of iron — the calorimeters, magnet yoke, and shielding — emerging on the other side. A 10 GeV muon crosses roughly 10,000 MeV/(2 MeV cm^2/g × 7.87 g/cm^3) ≈ 635 cm of iron before stopping, in this crude estimate. Hadrons, by contrast, are absorbed within about ten interaction lengths. Anything charged that reaches the outer chambers is, with high probability, a muon — or a hadron that punched through or decayed in flight, backgrounds that matching to an inner track suppresses.

Muons are also long-lived: cτ = 659 m. A 100 GeV muon has γ ≈ 946 and mean decay length near 623 km, so decay inside a detector is negligible. Pions decay far sooner (cτ = 7.8 m); a 10 GeV/c pion has mean decay length about 559 m, so a small fraction decay to muons inside or just beyond the detector, a background to prompt-muon selection that vertex pointing helps reject.

## Muon chambers and momentum measurement

Muon systems use large-area gas detectors — drift tubes, cathode strip chambers, resistive plate chambers, thin-gap chambers — arranged in stations separated by magnetised iron or in an air-core toroid field. Precise chambers measure position to tens of micrometres over lever arms of metres; fast chambers with nanosecond timing provide the trigger signal that a muon candidate exists. Measuring curvature in the muon system alone gives an independent momentum estimate, crucial at high momentum where the inner tracker's sagitta becomes tiny: a combined fit uses the inner track at low momentum and the muon stations increasingly at high momentum. Alignment of chambers over a structure tens of metres across, to tens of micrometres, under gravity, temperature change, and magnetic forces, requires optical monitoring systems and track-based alignment using the muons themselves. Cosmic-ray muons, arriving from above at roughly one per square centimetre per minute at sea level, provide a free test beam for commissioning, though their spectrum and angles differ from collision muons.

> **Misconception:** Muons are detected because they interact strongly and leave big signals. The opposite is true: they are identified by how little they interact, penetrating material that stops everything else charged, leaving only minimum-ionising tracks. A related error is treating identification as certain. Every PID method has efficiency below 100 percent and a misidentification rate; physics results depend on measuring both, not on assuming purity.

## Worked examples

**Example 1 — Mass from momentum and velocity.** A track has p = 3.0 GeV/c and measured β = 0.985. Find its mass. γ = 1/√(1 − 0.985^2) = 1/√(0.0298) ≈ 5.80. From p = γ m β c, m c^2 = p c/(γβ) = 3.0/(5.80 × 0.985) ≈ 0.525 GeV. This is closest to the kaon mass, 0.494 GeV/c^2, and far from the pion, 0.140 GeV/c^2 — a kaon identification, subject to measurement uncertainties.

**Example 2 — Cherenkov threshold.** A gas radiator has n = 1.001. Above what momentum does a kaon (m c^2 = 0.494 GeV) radiate? Threshold β = 1/n ≈ 0.99900, γ_thr = 1/√(1 − 1/n^2) ≈ 22.4. Threshold momentum p_thr = m c √(γ_thr^2 − 1) ≈ 0.494 × 22.4 ≈ 11.0 GeV/c. Pions radiate above 0.140 × 22.4 ≈ 3.1 GeV/c. Between 3.1 and 11 GeV/c, presence of Cherenkov light tags pions against kaons in a threshold counter.

**Example 3 — Muon range.** Estimate the iron thickness a 50 GeV muon can cross, using ionisation loss 2 MeV cm^2/g and iron density 7.87 g/cm^3. Loss per centimetre ≈ 15.7 MeV/cm. Range ≈ 50,000/15.7 ≈ 3180 cm ≈ 32 m. Real losses grow slowly with energy and radiative losses appear at hundreds of GeV, but the estimate shows why no practical absorber stops collider muons and why they must be measured, not contained.

## Exercises

1. Over a 4 m flight path, compute arrival times for 1 GeV/c pions and kaons, and the timing resolution needed for three-standard-deviation separation.
2. A RICH detector uses aerogel with n = 1.05. Compute the Cherenkov angle for β ≈ 1 particles, and the threshold momentum for protons.
3. A track of momentum 20 GeV/c matches an electromagnetic shower of 19 GeV with narrow shape and no hadronic leakage. What is E/p, and what particle is it most likely to be? What measurement would strengthen the case?
4. Estimate the fraction of 5 GeV/c pions decaying within 10 m of flight, given cτ = 7.8 m.
5. A muon system measures sagitta over L = 5 m in an effective field integral corresponding to B = 0.5 T average. Estimate σ(p)/p at 500 GeV/c if sagitta resolution is 50 μm, using the uniform-field approximation.
6. Why does dE/dx separation between pions and kaons disappear at very high momentum, and which methods take over?

### Solutions

1. Pion: E = √(1 + 0.140^2) ≈ 1.010 GeV, β = 1/1.010 ≈ 0.990, t = 4/(0.990 c) ≈ 13.47 ns. Kaon: E = √(1 + 0.494^2) ≈ 1.115 GeV, β ≈ 0.897, t ≈ 14.87 ns. Difference ≈ 1.40 ns; three-standard-deviation separation needs σ_t below about 0.47 ns, easily met. Separation degrades at higher momentum.
2. cos θ_c = 1/1.05 ≈ 0.952, θ_c ≈ 17.8 degrees. γ_thr ≈ 3.28 as in the text; proton threshold p ≈ 0.938 × √(3.28^2 − 1) ≈ 0.938 × 3.12 ≈ 2.9 GeV/c.
3. E/p = 19/20 = 0.95, consistent with an electron (or positron, by charge sign). Strengthen with transition-radiation response, shower-shape variables, track-cluster matching in angle, and absence of a conversion vertex.
4. γ ≈ √(25 + 0.0195)/0.140 ≈ 35.8; mean decay length = 35.8 × 7.8 ≈ 279 m. Fraction decaying within 10 m ≈ 1 − exp(−10/279) ≈ 0.035, about 3.5 percent. These decay muons are a real background in muon samples.
5. ρ = 500/(0.300 × 0.5) ≈ 3333 m. s = 25/(8 × 3333) ≈ 0.94 mm. σ(p)/p = 50/940 ≈ 5.3 percent from the muon system alone in this approximation; combining with the inner tracker improves it. The long lever arm compensates for the weaker field.
6. At high βγ all particles approach minimum ionisation and the relativistic rise saturates (density effect), so dE/dx curves merge. Cherenkov angle measurement, transition radiation, shower shape, and penetration take over, depending on species.

## Essay prompts

1. Particle identification is layered because no single method spans all momenta. Explain the momentum range and physics of at least three methods, and how their combination is calibrated with data.
2. Muons are identified by penetration. Trace the physics — mass, interactions, lifetime — that makes this possible, and describe the backgrounds that imitate muons and how they are suppressed.
