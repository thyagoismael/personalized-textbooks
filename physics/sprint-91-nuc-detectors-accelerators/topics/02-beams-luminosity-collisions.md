# Topic 2 — Beams, Luminosity, and Collisions

Building a beam of very energetic particles is only half the task. An experiment also needs collisions, and enough of them that rare processes actually occur. The two numbers that govern a collider's physics output are the centre-of-mass energy, which decides what can be created, and the luminosity, which decides how often anything happens. This topic develops both, contrasts colliders with fixed-target experiments, and explains the bunch structure that links accelerator physics to detector design.

## Centre-of-mass energy: collider versus fixed target

When particles collide, only the energy available in the centre-of-mass frame can be converted into new mass; the rest is locked into the motion of the centre of mass itself and must remain as kinetic energy of the products. For two beams of equal energy E colliding head-on, the centre of mass is at rest in the laboratory and the full 2E is available: the centre-of-mass energy is √s = 2E, where s is the square of the total four-momentum. For a beam of total energy E_lab striking a stationary proton target, relativity gives:

$$ s = 2 m_p^2 c^4 + 2 m_p c^2 E_lab $$

The square root grows only as the square root of the beam energy. A 400 GeV proton beam on a fixed proton target gives √s = √(2 × 0.938^2 + 2 × 0.938 × 400.9) ≈ √754 ≈ 27.5 GeV. Two 400 GeV beams colliding head-on give √s = 800 GeV, nearly thirty times more, from the same beam energy. This square-root penalty is why frontier energy machines are colliders, while fixed-target experiments survive where intensity matters more than energy: neutrino beams, rare-decay searches, and measurements where a dense target and a huge number of incoming particles beat a higher √s.

Energy reach is about thresholds. To create a particle of mass M, the collision must supply at least M c^2 of available energy, and in practice considerably more, because the incoming particles are composite or because other particles must be produced alongside to conserve charge, flavour, and momentum. In proton-proton collisions the colliding objects are quarks and gluons carrying fractions x_1 and x_2 of the proton momenta, so the partonic centre-of-mass energy is √(x_1 x_2 s), typically far below √s. Producing a 125 GeV Higgs boson at a 13 TeV collider typically uses partons with x around 125/13,000 ≈ 0.01. The remaining energy goes into debris, which the detector must also record and understand.

## Luminosity and event rates

The rate of a process with cross section σ is:

$$ R = L σ $$

where L is the luminosity, with units of inverse area per time, conventionally cm^-2 s^-1. Cross sections are quoted in barns: 1 barn = 10^-24 cm^2, with millibarns, microbarns, nanobarns, picobarns, and femtobarns below it. The total proton-proton cross section at LHC energies is about 110 mb, of which roughly 80 mb is inelastic — collisions that produce new particles. A rare process such as Higgs production by gluon fusion has a cross section near 49 pb at 13 TeV, more than a billion times smaller. Luminosity is the machine's answer to that disparity: at L = 2 × 10^34 cm^-2 s^-1, the inelastic rate is 2 × 10^34 × 80 × 10^-27 ≈ 1.6 × 10^9 collisions per second, while Higgs bosons are produced at 2 × 10^34 × 49 × 10^-36 ≈ 0.98 per second, about one per second before any selection. Integrated luminosity, ∫L dt, quoted in inverse femtobarns, measures total data: 140 fb^-1 corresponds to 140 × 49 × 1000 ≈ 6.9 million Higgs bosons produced, since 1 fb^-1 × 1 pb = 1000 events. Only a small fraction decay into channels clean enough to analyse.

For colliding bunches, luminosity scales as L ∝ f N_1 N_2/(4π σ_x σ_y), where f is the collision frequency, N_1 and N_2 are the bunch populations, and σ_x, σ_y are the transverse beam sizes at the interaction point. Every factor is fought over: more protons per bunch, more bunches, tighter focusing. But each has a cost. Denser bunches repel each other electromagnetically when they cross (the beam-beam effect), intense beams damage components if lost, and tight focusing requires large-aperture final-focus magnets close to the detector. Luminosity is therefore an optimisation under constraints, not a free parameter.

## Bunch structure and pileup

Beams are not continuous. RF acceleration bunches them, and at the LHC bunches are spaced by 25 ns, about 7.5 m apart, crossing at each interaction point up to 40 million times per second. With about 2808 bunches per beam and a revolution frequency near 11.2 kHz, the actual crossing rate at one experiment is about 31.6 MHz. Dividing the inelastic rate by the crossing rate gives the mean number of inelastic collisions per crossing, called pileup, denoted μ. At L = 2 × 10^34 cm^-2 s^-1, μ ≈ 1.6 × 10^9/3.16 × 10^7 ≈ 51. So a typical recorded event is not one proton-proton collision but about fifty overlapping ones, only one of which — if any — contains the rare process of interest. Detectors must assign each track and energy deposit to its vertex of origin, spread along the beam line over several centimetres, and analyses must subtract or ignore the pileup contribution. Future high-luminosity running aims at μ of 140 or more, which drives much of current detector upgrade design: finer granularity, precise timing to separate vertices in time as well as space, and radiation-hard electronics.

Pileup also illustrates a general tension. Raising luminosity increases the rate of rare signal linearly, but it also increases backgrounds, detector occupancy, and radiation damage. There is an optimum beyond which more luminosity makes measurements worse, not better, unless detectors improve in step.

## Beam lifetime, backgrounds, and machine protection

A stored beam decays: particles scatter off residual gas, off each other, and are slowly lost to apertures and collimators. Beam-gas interactions also create background hits in detectors far from the interaction point. Vacuum in a collider ring is therefore extreme, around 10^-10 mbar or better in cold sections, and collimation systems intercept stray particles in shielded locations before they can quench superconducting magnets — a quench being the sudden loss of superconductivity when deposited heat drives a coil normal-conducting, dumping its stored magnetic energy as heat. The beam itself stores hundreds of megajoules: roughly 2808 bunches of 1.15 × 10^11 protons at 6.8 TeV carry about 352 MJ. Controlled extraction onto a beam dump — a long block of graphite and metal that absorbs the energy over metres — must work every time, on demand, within one revolution of about 89 μs. Accelerator physics is thus also the physics of not destroying the machine.

> **Misconception:** Higher beam energy automatically means proportionally more discovery power, and luminosity is a secondary detail. In reality the two are complementary: energy sets the mass reach, but cross sections for interesting processes are often tiny, so without luminosity nothing is produced. A second error is picturing each bunch crossing as one clean collision between two protons. With μ ≈ 50, most crossings contain dozens of inelastic collisions and the interesting one, if present, must be excavated from the pileup.

## Worked examples

**Example 1 — Fixed target versus collider.** A proposed experiment needs √s = 100 GeV in proton-proton collisions. As a collider, each beam needs 50 GeV. As a fixed-target machine, solve s = 2 m_p^2 + 2 m_p E_lab (in units c = 1): 10,000 = 1.76 + 1.876 E_lab, so E_lab ≈ 5330 GeV. The fixed-target beam must be more than a hundred times more energetic than each collider beam. Conversely, fixed-target geometry wins on rate, because a solid or liquid target presents far more target nucleons than a counter-rotating beam.

**Example 2 — Counting events.** An experiment accumulates 300 fb^-1. A process has cross section 10 fb. How many events are produced, and how many remain if the detector acceptance times efficiency is 20 percent? Produced: 300 fb^-1 × 10 fb = 3000 events. Recorded and selected: 0.20 × 3000 = 600. The statistical uncertainty on 600 events is √600 ≈ 24, about 4 percent, before backgrounds and systematic uncertainties are considered.

**Example 3 — Pileup.** A collider runs at L = 1.0 × 10^34 cm^-2 s^-1 with inelastic cross section 80 mb and crossing rate 31.6 MHz. The inelastic rate is 10^34 × 80 × 10^-27 = 8.0 × 10^8 per second. Pileup μ = 8.0 × 10^8/3.16 × 10^7 ≈ 25 collisions per crossing. Halving the bunch spacing to 12.5 ns at the same luminosity would double the crossing rate and halve μ to about 13, at the cost of more bunches and tighter timing requirements.

## Exercises

1. Two electron beams of 104.5 GeV collide head-on. What is √s? What fixed-target electron beam energy on a stationary electron would give the same √s, using m_e c^2 = 0.511 MeV and the approximation s ≈ 2 m_e c^2 E_lab?
2. A process has cross section 1 nb. At luminosity 10^33 cm^-2 s^-1, what is the production rate per second and per day of perfect running?
3. Integrated luminosity is 36 fb^-1. How many Z bosons are produced if the Z production cross section times branching fraction to one charged-lepton species is 2.0 nb?
4. Bunch populations double while beam sizes and crossing frequency stay fixed. By what factor does luminosity change? Name two reasons this cannot be repeated indefinitely.
5. At μ = 60, using Poisson statistics, estimate the probability that a crossing contains zero inelastic collisions. Comment on the usefulness of empty crossings.
6. A beam stores 350 MJ and is dumped over 90 μs. What average power is delivered to the dump during extraction? Why is the dump a long block rather than a thin plate?

### Solutions

1. √s = 209 GeV. Fixed target: E_lab ≈ s/(2 m_e) = 209^2/(2 × 0.000511) GeV ≈ 43,700/0.001022 ≈ 4.3 × 10^7 GeV, utterly impractical. Colliders are not optional at high energy.
2. σ = 1 nb = 10^-33 cm^2. Rate = 10^33 × 10^-33 = 1 per second, or 86,400 per day. Real running includes downtime, so delivered integrated luminosity is the honest measure.
3. 36 fb^-1 × 2.0 nb: 1 fb^-1 × 1 nb = 10^6 events, so 36 × 2.0 × 10^6 = 72 million Z bosons decaying to that lepton species. Such samples calibrate detectors precisely because they are abundant and well understood.
4. Luminosity scales as N_1 N_2, so it quadruples. Limits include the beam-beam tune shift, which destabilises orbits; space-charge and intrabeam scattering, which blow up beam size; injector capacity; and machine protection, since stored energy grows with population.
5. P(0) = e^-60 ≈ 8.8 × 10^-27, effectively never. At high pileup there are no empty crossings to calibrate noise with; dedicated low-intensity runs or unpaired bunches are used instead.
6. Power = 350 × 10^6 J/90 × 10^-6 s ≈ 3.9 × 10^12 W during the dump. The energy must be spread through a large volume so no part melts or fractures: the shower develops over metres of graphite, and the block is engineered to survive repeated dumps.

## Essay prompts

1. Energy and luminosity are the two currencies of a collider. Explain, with numbers, what each buys, why they trade against each other in design, and how you would decide the balance for a search for a heavy new particle versus a precision measurement of a known one.
2. Pileup turns one recorded event into dozens of overlapping collisions. Describe the problems this creates for reconstruction and measurement, and the detector and analysis strategies used to live with it.
