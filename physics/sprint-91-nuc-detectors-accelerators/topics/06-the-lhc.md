# Topic 6 — The Large Hadron Collider

The Large Hadron Collider (LHC) is the largest particle accelerator ever built: a 26.66 km ring of superconducting magnets, about 100 m underground, colliding protons at centre-of-mass energies up to 13.6 TeV in its third run, and lead nuclei at correspondingly high energy per nucleon pair. It is best understood not as a single invention but as the integration of everything in this sprint — RF acceleration, magnetic rigidity, luminosity, tracking, calorimetry, muon systems — at a scale where engineering limits become physics limits. This topic tours the machine and its experiments with the numbers that matter.

## The machine

Protons begin as hydrogen gas, are ionised, and pass through a chain of injectors: a linear accelerator to 160 MeV, then successive synchrotrons raising the energy through 2 GeV, 26 GeV, and 450 GeV, before injection into the LHC ring. Each stage exists because a single ring cannot efficiently capture, bunch, and accelerate from rest to full energy; the injector complex also serves other experiments. In the LHC, two counter-rotating beams circulate in separate vacuum pipes within common dipole magnets. The main dipoles, 1232 in number, each 15 m long, produce up to 8.33 T at operating temperature 1.9 K, bending 7 TeV design-energy protons with radius about 2.8 km; the rest of the circumference is straight sections for RF cavities, injection, extraction, collimation, and the experiments. Quadrupoles focus the beams, with final-focus triplets squeezing the beam to tens of micrometres at the collision points.

Superconducting radio-frequency cavities, operating at 400 MHz, provide the acceleration and maintain bunch structure. Bunches are spaced by 25 ns; each contains about 1.15 × 10^11 protons; a beam holds up to 2808 bunches and stores roughly 350 MJ. The revolution frequency is about 11.2 kHz, so each proton makes more than eleven thousand turns per second, and a fill lasts many hours, during which luminosity gradually decays as protons are consumed in collisions and lost to other processes. Beam current is about 0.58 A per beam. Synchrotron radiation, negligible for energy loss, still deposits heat in the cold vacuum chamber and must be intercepted by a beam screen held at higher temperature than the magnets.

Cryogenics is a machine in itself: tens of thousands of tonnes of cold mass, the largest helium refrigeration system in the world, maintaining 1.9 K with superfluid helium. A quench in any magnet triggers protection systems that spread the quench deliberately, extract the beam, and dump magnet energy into resistors, because an uncontrolled quench can damage coils with the energy stored in the magnetic field.

## The experiments

Four large experiments sit at collision points. Two general-purpose detectors, ATLAS and CMS, were designed independently with different magnet philosophies to cross-check discoveries. ATLAS uses a 2 T solenoid around its tracker and a huge air-core toroid system for standalone muon momentum measurement, in a detector about 46 m long and 25 m in diameter. CMS uses a single 3.8 T solenoid, 6 m in internal diameter, containing tracker and calorimeters, with muon chambers interleaved in the iron return yoke; it is about 29 m long and 15 m in diameter but far heavier per volume. Both layer pixel and strip tracking, electromagnetic and hadronic calorimetry, and muon systems as described in earlier topics, covering nearly the full solid angle around the collision. Both discovered the Higgs boson in 2012, announced jointly, with mass near 125 GeV/c^2, seen in decay channels including two photons and four leptons — channels chosen for clean mass peaks over large backgrounds.

Two specialised experiments complete the programme. LHCb studies hadrons containing bottom and charm quarks, with a forward spectrometer geometry optimised for the angles where such hadrons are produced, precision vertexing, and RICH particle identification; it tests matter-antimatter asymmetry and rare decays. ALICE studies collisions of lead nuclei, where the energy density creates a quark-gluon plasma, a deconfined state of quarks and gluons resembling the early universe; its large time projection chamber tracks thousands of particles per event. Smaller detectors study forward protons, neutrinos produced in collisions, and searches for long-lived particles in shielded locations. Lead-ion running gives centre-of-mass energy per nucleon pair of about 5.36 TeV in recent runs, lower than proton-proton because each lead nucleus carries 82 protons' worth of charge but 208 nucleons of mass, so rigidity limits momentum per nucleon.

## Performance and limits

Peak luminosity in the third run reached about 2 × 10^34 cm^-2 s^-1, twice the original design value, with pileup around 50 interactions per crossing. Integrated luminosities of roughly 140 fb^-1 per general-purpose experiment from the first two runs enabled the Higgs discovery and the start of precision Higgs measurements; the high-luminosity upgrade aims for ten times the design integrated luminosity, with peak luminosity several times higher and pileup up to about 140, requiring new trackers, calorimeters, timing detectors, and final-focus magnets using niobium-tin superconductor for higher field. The upgrade is a detector and accelerator rebuild in all but tunnel.

The limits are instructive. Energy is capped by dipole field and tunnel radius through p = 0.300 B ρ: with ρ ≈ 2.8 km and B = 8.33 T, p ≈ 7.0 TeV per beam. Raising energy substantially needs stronger magnets in the same tunnel or a larger tunnel. Luminosity is capped by beam-beam effects, injector brightness, collimation, detector pileup tolerance, and radiation damage. Every proposed future collider — a 100 km proton ring, a linear electron-positron collider, a muon collider — is an attempt to move one or more of these limits at acceptable cost and power consumption, which for the LHC complex is of order a hundred megawatts.

Operating such a machine is a continuous negotiation with failure modes. Beam losses that would be trivial in a small accelerator can quench magnets or damage collimators, so beam-loss monitors around the ring can request a beam dump within a few turns when losses exceed thresholds. Vacuum, cryogenics, power converters, and controls must all stay within tolerance for a fill to survive; when one system trips, the fill ends and the cycle of injection, ramping, squeezing, and colliding begins again. The fraction of scheduled time spent in stable collisions, and the luminosity delivered per fill, are therefore achievements of operations and reliability engineering as much as of design. Detectors face the same reality: dead channels, calibration drifts, and radiation damage accumulate, and each winter shutdown is used to repair, recalibrate, and upgrade what the running period degraded.

> **Misconception:** The LHC collides two protons at a time and photographs the result. In reality each crossing brings bunches of about 10^11 protons, dozens of inelastic collisions overlap, the colliding objects are quarks and gluons with unknown momentum fractions, and detectors record electronic signals from which events are reconstructed algorithmically. A second error is treating the Higgs discovery as the machine's sole purpose: the programme spans precision Standard Model measurements, heavy-ion physics, flavour physics, and searches for new particles, most of which constrain theory by finding nothing unexpected.

## Worked examples

**Example 1 — Dipole field check.** Design beam momentum 7.0 TeV/c, bending radius 2.80 km. Required field B = p/(0.300 ρ) = 7000/(0.300 × 2800) ≈ 8.33 T. This matches the dipole operating field, confirming that the ring geometry and magnet technology together set the energy. Running at 6.8 TeV per beam, as in the third run, needs proportionally less: 8.33 × 6.8/7.0 ≈ 8.09 T.

**Example 2 — Revolution and crossing rates.** Circumference 26,659 m; protons move at essentially c. Revolution frequency f = c/C ≈ 3.00 × 10^8/26,659 ≈ 11,245 Hz. With 2808 bunches, crossings at one experiment occur at 2808 × 11,245 ≈ 31.6 MHz, consistent with 25 ns spacing within bunch trains and gaps for injection and extraction kicks.

**Example 3 — Higgs production.** At 13 TeV, gluon-fusion Higgs cross section ≈ 49 pb. With integrated luminosity 140 fb^-1, produced Higgs bosons ≈ 140 × 49 × 1000 ≈ 6.9 million. The diphoton branching fraction is about 0.23 percent, giving roughly 16,000 diphoton decays produced, before acceptance and efficiency — which is why a rare clean channel still yields a discovery signal, and why most Higgs bosons decay to bottom quarks in backgrounds too large for a simple counting experiment.

## Exercises

1. If dipole field could be raised to 12 T in the same tunnel, what beam energy and proton-proton √s would result, scaling from 7.0 TeV at 8.33 T?
2. A fill delivers peak luminosity 2 × 10^34 cm^-2 s^-1 decaying with lifetime 10 hours. Roughly estimate integrated luminosity in a 10-hour fill, treating decay as exponential and integrating.
3. Lead nuclei (charge 82e, 208 nucleons) circulate at the same rigidity as 6.8 TeV protons. Estimate the energy per nucleon and √s per nucleon pair.
4. Beam current is 0.58 A. How many protons per beam does that imply, given revolution frequency 11,245 Hz? Compare with 2808 bunches of 1.15 × 10^11.
5. Why are there two general-purpose detectors rather than one twice as large? Give physics and sociological reasons.
6. Estimate the stored magnetic energy scale problem qualitatively: why must quench protection act in milliseconds?

### Solutions

1. Energy scales with B: 7.0 × 12/8.33 ≈ 10.1 TeV per beam, √s ≈ 20.2 TeV. Magnet technology, forces, and cryogenics, not tunnel size, become the challenge.
2. ∫L dt over one lifetime τ = 10 h = 36,000 s: L_0 τ (1 − e^-1) ≈ 2 × 10^34 × 36,000 × 0.632 ≈ 4.6 × 10^38 cm^-2 = 0.46 fb^-1 per fill, using 1 fb^-1 = 10^39 cm^-2. Real fills vary; the estimate shows why hundreds of fills make a run.
3. Same rigidity means total momentum per nucleus is 82 × 6.8 TeV/c ≈ 558 TeV/c, per nucleon 558/208 ≈ 2.68 TeV. Two beams give √s per nucleon pair ≈ 5.36 TeV, matching lead-lead running.
4. Charge per turn Q = I/f = 0.58/11,245 ≈ 5.16 × 10^-5 C. Protons = Q/e ≈ 5.16 × 10^-5/1.602 × 10^-19 ≈ 3.22 × 10^14. Bunch count gives 2808 × 1.15 × 10^11 ≈ 3.23 × 10^14, consistent.
5. Independent detectors with different technologies cross-check discoveries and systematics; a single detector's flaw cannot fake or hide a signal in both. Two collaborations also train more scientists, compete productively, and provide redundancy if one is down. The joint Higgs announcement is the model.
6. A dipole stores megajoules of magnetic energy; if a small coil section goes normal, that energy concentrates as heat in a tiny volume, potentially melting conductor, unless heaters spread the quench and extraction resistors remove energy quickly. Protection must detect millivolt-level resistive voltage and act before hot-spot temperature damages insulation.

## Essay prompts

1. The LHC's energy is set by magnet field and tunnel radius; its luminosity by a web of beam and detector limits. Explain both sets of limits quantitatively and assess which upgrade path — energy or luminosity — gives more physics per unit cost for two different goals.
2. ATLAS and CMS embody different magnet philosophies for the same physics. Compare their designs and discuss what the duplication bought scientifically.
