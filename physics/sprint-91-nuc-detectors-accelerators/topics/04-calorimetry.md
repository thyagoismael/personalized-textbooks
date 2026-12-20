# Topic 4 — Calorimetry

A calorimeter measures energy by stopping particles and converting their energy into a measurable signal: light, charge, or heat. Where a tracker samples a particle gently and lets it continue, a calorimeter is destructive and total. It is the only subsystem that sees photons and neutral hadrons, and it provides the energy measurement for electrons and jets. Its design follows from the physics of showers: cascades in which one energetic particle multiplies into many low-energy ones, whose total ionisation or scintillation is proportional to the original energy.

## Electromagnetic showers

Electrons, positrons, and photons interact with matter electromagnetically. A high-energy electron radiates photons by bremsstrahlung in the field of nuclei; a high-energy photon converts into an electron-positron pair in the same field. The two processes alternate, doubling the number of particles at each step while halving the average energy, until particle energies fall below the critical energy E_c, where ionisation losses take over and the cascade dies. The natural length scale is the radiation length X_0, the distance over which an electron loses all but 1/e of its energy by bremsstrahlung, and 7/9 of the mean free path for photon pair production. Lead has X_0 = 0.56 cm; liquid argon, about 14 cm; iron, 1.76 cm. A calorimeter 25 X_0 deep — 14 cm of lead equivalent — contains essentially the whole shower for energies up to hundreds of GeV. Shower depth grows only logarithmically with energy, because each doubling of energy adds roughly one radiation length of development. The transverse size is set by the Molière radius, a few centimetres in dense materials, which determines how finely the calorimeter must be segmented to separate nearby photons, for example the two photons from a Higgs boson decay.

The number of particles in the shower at maximum is proportional to E/E_c, so the total signal — ionisation charge collected, or scintillation light — is proportional to E, with fluctuations governed by counting statistics. Hence the characteristic resolution scaling:

$$ σ_E/E = a/√E ⊕ b $$

where E is in GeV, a is the stochastic term, b the constant term, and ⊕ means addition in quadrature. A good electromagnetic calorimeter might achieve a ≈ 10 percent and b ≈ 0.7 percent, giving at 100 GeV a resolution of √(1.0^2 + 0.7^2) percent ≈ 1.2 percent. The constant term, from non-uniformity, calibration drift, and material in front of the calorimeter, dominates at high energy and is fought with precise intercalibration, temperature stabilisation, and monitoring systems. The stochastic term is fought with better sampling: the more of the shower energy is actually measured, the smaller a.

## Sampling versus homogeneous calorimeters

A **homogeneous** calorimeter is made entirely of active material — lead tungstate crystals that scintillate, for example — so nearly all shower energy contributes to signal and resolution is excellent. It is also expensive per unit volume. A **sampling** calorimeter alternates absorber plates (lead, iron, tungsten) with active layers (scintillator, liquid argon, silicon). Only the fraction of energy deposited in active layers is measured, typically a few percent, so sampling fluctuations worsen the stochastic term. In return, sampling designs are cheaper, can be finely segmented in depth and angle, and can use the absorber structure mechanically. Liquid-argon calorimeters, with accordion-shaped lead absorbers and argon gaps, offer stability and fine segmentation; scintillator-tile designs offer speed and cost-effectiveness. There is no universally best choice, only the best match to resolution, rate, radiation, and budget constraints.

## Hadronic showers and jets

Hadrons — pions, kaons, protons, neutrons — interact through the strong force, with a nuclear interaction length λ_I much longer than X_0: about 17 cm in iron, 10 cm in copper. A hadronic calorimeter must be many interaction lengths deep, of order ten λ_I, roughly 1.7 m of iron equivalent, to contain showers from TeV jets. Hadronic showers are messier than electromagnetic ones. Part of the energy goes into nuclear breakup, slow neutrons, and neutrinos from pion decays, none of which produce proportional signal; part goes into π^0 mesons, which decay instantly to photons and make an electromagnetic sub-shower with different response. The result is worse resolution, a stochastic term near 50 percent for a typical sampling hadron calorimeter, and a response that depends on the fluctuating electromagnetic fraction. Compensation — designing absorber and active materials so electromagnetic and hadronic responses equalise — and software weighting of dense shower cores partially recover performance.

In practice, quarks and gluons are never seen directly: they hadronise into jets, collimated sprays of hadrons carrying the parent parton's energy and direction. Jet energy measurement combines tracker momenta for charged hadrons (about 65 percent of jet energy), electromagnetic calorimeter for photons from π^0 decay (about 25 percent), and hadronic calorimeter for neutral hadrons (about 10 percent). This particle-flow approach uses each subsystem where it is most precise and has substantially improved jet resolution over calorimeters alone.

## Missing transverse energy and neutrinos

Calorimeters surround the collision point as hermetically as possible, covering nearly the full solid angle. The vector sum of transverse energy deposits should then balance to zero, since the incoming beams have essentially no transverse momentum. A significant imbalance — missing transverse energy — signals particles that escaped undetected: neutrinos, or possibly new weakly interacting particles. This inference is powerful and fragile. Cracks between detector modules, dead cells, mismeasured jets, and pileup all create fake missing energy, so hermeticity, calibration, and cleaning cuts are as important as the calorimeter physics itself. Note that longitudinal balance cannot be used: the colliding partons carry unknown fractions of the proton momenta, so the initial longitudinal momentum is unknown event by event.

> **Misconception:** A calorimeter measures energy the way a thermometer measures temperature, by equilibrating with the particle. In fact the particle is destroyed in a shower, and the measured signal is a sampled, calibrated proxy whose proportionality must be established with test beams and known resonances. A related error is expecting resolution to worsen at high energy as in tracking; for calorimeters the opposite holds, because a more energetic shower contains more particles and better counting statistics, until the constant term takes over.

## Worked examples

**Example 1 — Depth and containment.** How deep, in centimetres of lead, is a 25 X_0 electromagnetic calorimeter? With X_0 = 0.56 cm, depth = 25 × 0.56 = 14 cm. The same depth in liquid argon (X_0 ≈ 14 cm) would be 3.5 m, which is why dense absorbers are used where space is limited, and why sampling calorimeters mix dense absorber with a thin active medium.

**Example 2 — Resolution at two energies.** A calorimeter has σ_E/E = 10 percent/√E ⊕ 0.7 percent, E in GeV. At E = 25 GeV: stochastic term 10/5 = 2.0 percent; total √(2.0^2 + 0.7^2) ≈ 2.1 percent, so σ_E ≈ 0.53 GeV. At E = 400 GeV: stochastic 10/20 = 0.5 percent; total √(0.5^2 + 0.7^2) ≈ 0.86 percent, σ_E ≈ 3.4 GeV. Relative resolution improves while absolute resolution worsens — the standard calorimetric bargain.

**Example 3 — Diphoton mass.** Two photons of energies 60 GeV and 65 GeV have opening angle 120 degrees. Their invariant mass is m = √(2 E_1 E_2 (1 − cos θ)) = √(2 × 60 × 65 × (1 − (−0.5))) = √(7800 × 1.5) = √11,700 ≈ 108 GeV/c^2. Energy resolution near 1 percent and angular resolution from shower positions and the vertex give a mass peak a few GeV wide, which is how a narrow resonance is found above a smooth background.

## Exercises

1. A photon converts after travelling on average 9/7 X_0. In a tracker with material budget 0.1 X_0 before the calorimeter, estimate the conversion probability using 1 − exp(−(7/9)(x/X_0)).
2. Compare σ_E/E at 50 GeV for an electromagnetic calorimeter (10 percent/√E ⊕ 0.7 percent) and a hadron calorimeter (50 percent/√E ⊕ 3 percent).
3. A jet of 200 GeV has composition 65 percent charged hadrons, 25 percent photons, 10 percent neutral hadrons. If tracker, electromagnetic, and hadronic resolutions for those components are 1, 1.5, and 8 percent respectively, estimate the particle-flow jet resolution, adding component errors in quadrature weighted by energy fraction.
4. How many interaction lengths is 1.0 m of iron (λ_I ≈ 17 cm)? What fraction of hadrons pass through without interacting, approximately, using exp(−x/λ_I)?
5. An event has measured transverse energy deposits summing to a vector of magnitude 80 GeV pointing east. What is the missing transverse energy, and give three mundane explanations to exclude before claiming neutrinos.
6. Why does shower depth grow logarithmically with energy? Estimate the extra depth, in X_0, needed when energy increases from 10 GeV to 1 TeV.

### Solutions

1. Exponent = (7/9) × 0.1 ≈ 0.0778. Probability = 1 − e^-0.0778 ≈ 0.075, about 7.5 percent. Converted photons produce electron tracks and must be recovered or rejected in photon analyses.
2. Electromagnetic: 10/√50 ≈ 1.41 percent; total √(1.41^2 + 0.7^2) ≈ 1.6 percent. Hadronic: 50/√50 ≈ 7.07 percent; total √(7.07^2 + 3^2) ≈ 7.7 percent. The hadron calorimeter is about five times worse, reflecting invisible energy fluctuations.
3. Component absolute errors: charged 130 GeV × 1 percent = 1.3 GeV; photons 50 × 1.5 percent = 0.75 GeV; neutral 20 × 8 percent = 1.6 GeV. Total σ = √(1.3^2 + 0.75^2 + 1.6^2) ≈ √(1.69 + 0.56 + 2.56) ≈ √4.81 ≈ 2.2 GeV, about 1.1 percent of 200 GeV. The smallest component dominates the error, which is the point of particle flow.
4. 100/17 ≈ 5.9 interaction lengths. Non-interacting fraction e^-5.9 ≈ 0.0027, about 0.3 percent. Containment of the shower, not just first interaction, requires the full depth of order ten λ_I including leakage allowance.
5. Missing transverse energy is 80 GeV pointing west, balancing the visible sum. Mundane causes: a jet lost in a crack or dead region; a badly mismeasured jet energy; pileup or noise deposits; also muons, which deposit little in calorimeters and must be added from the muon system.
6. Each radiation length roughly doubles particle multiplicity and halves mean energy; reaching critical energy from E takes about log_2(E/E_c) steps, hence logarithmic depth. From 10 GeV to 1 TeV is a factor 100, log_2 100 ≈ 6.6, so roughly 6–7 extra X_0 of shower development, plus containment margin.

## Essay prompts

1. Explain why electromagnetic calorimetry can reach percent-level resolution while hadronic calorimetry cannot, tracing the difference to shower physics and invisible energy. How does particle flow circumvent the hadronic limitation?
2. Missing transverse energy is an inference from absence. Discuss what must be true of a detector for that inference to be trustworthy, and how fake missing energy is controlled in practice.
