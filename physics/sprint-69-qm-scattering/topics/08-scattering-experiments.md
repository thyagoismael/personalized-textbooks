# Topic 8 — Scattering Experiments: From Gold Foil to Colliders

In 1909, in Manchester, Hans Geiger and Ernest Marsden fired alpha particles from a radioactive source at a gold foil a few hundred atoms thick and watched flashes on a zinc sulfide screen. Almost every alpha passed through with a small deflection. About one in eight thousand bounced back, toward the source. Rutherford later said it was like firing a shell at tissue paper and having it rebound. That single number — a rare, large-angle rate — destroyed the plum-pudding atom and established that nearly all atomic mass and all positive charge sit in a nucleus about 10^{-14}\ \text{m} across, ten thousand times smaller than the atom.

Every scattering experiment since is the same machine scaled up: a beam of known energy, a target or opposing beam, counts versus angle and energy, and an inference about what was hit. This topic covers how counts become cross sections and what limits that inference.

## The basic quantities

A **cross section** \sigma is an effective area: if a beam of flux \Phi (particles per unit area per unit time) strikes a thin target containing N_t target particles per unit area, the rate of a particular reaction is

$$ R = \Phi N_t \sigma. $$

The **differential cross section** d\sigma/d\Omega gives the rate per unit solid angle into direction (\theta,\phi), so the counts recorded by a detector subtending solid angle \Delta\Omega at angle \theta, in time t, with detection efficiency \varepsilon, are

$$ N_{\text{det}} = \Phi N_t \frac{d\sigma}{d\Omega} \Delta\Omega \varepsilon t. $$

For colliding beams there is no fixed target; instead one defines **luminosity** \mathcal{L}, which packages beam intensities and overlap geometry into a single number with units of area^{-1} time^{-1} (typically \text{cm}^{-2}\text{s}^{-1}). The event rate for any process is then simply

$$ N = \mathcal{L} \sigma, \qquad N_{\text{total}} = \sigma \int \mathcal{L} dt, $$

where \int \mathcal{L} dt is the **integrated luminosity**, quoted in inverse femtobarns (\text{fb}^{-1}; 1\ \text{barn} = 10^{-24}\ \text{cm}^2, 1\ \text{fb} = 10^{-15} barn). This one equation governs collider design: to see a rare process with \sigma = 10\ \text{fb} you need \mathcal{L} high and running time long, because at \mathcal{L} = 10^{34}\ \text{cm}^{-2}\text{s}^{-1} the rate is N = 10^{34} \times 10\times10^{-39}\ \text{cm}^2 = 10^{-4}\ \text{s}^{-1}, about nine events per day before efficiencies. Rare physics is a statistics problem before it is anything else.

Rutherford's own formula shows how structure enters. For alpha particles of charge ze and kinetic energy E scattering from a nucleus of charge Ze by Coulomb repulsion alone,

$$ \frac{d\sigma}{d\Omega} = \left(\frac{zZe^2}{16\pi\varepsilon_0 E}\right)^2 \frac{1}{\sin^4(\theta/2)}. $$

The \sin^{-4}(\theta/2) dependence predicts many small deflections and a specific, small but nonzero rate at 180^\circ — exactly what Geiger and Marsden saw, and what a diffuse plum-pudding charge could never produce, since its maximum field is far too weak to reverse an alpha. Deviations from this formula at large angle or high energy signal that the projectile has reached the finite size of the charge distribution or that another force has taken over.

> **Misconception:** A detector "sees" the target, the way a camera sees an object. It does not. Detectors record only outgoing particles — their directions, energies, charges, and arrival times. The target's structure is inferred by comparing measured cross sections with calculations from candidate models. Scattering is an inverse problem, and like all inverse problems it can have ambiguities that only additional observables (different energies, polarisations, projectiles) can break.

## Detectors and acceptance

A modern detector is layered, because no single device measures everything. Closest to the collision point, a **tracker** in a magnetic field records charged-particle trajectories; curvature gives momentum, p = 0.3 B R$ in practical units (p in GeV/c, B in tesla, R$ the radius of curvature in metres). Around it, an **electromagnetic calorimeter** stops electrons and photons and measures their energy by the shower they produce. A **hadronic calorimeter** does the same, less precisely, for pions and other strongly interacting particles. Outermost, **muon chambers** catch muons, the only charged particles that penetrate everything else. Neutrinos escape entirely and are inferred from momentum imbalance transverse to the beam.

**Acceptance** A is the fraction of events inside the instrumented region and above thresholds; **efficiency** \varepsilon is the fraction of those recorded. Since N_{\text{obs}} = \mathcal{L}\sigma A\varepsilon, extracting \sigma needs A and \varepsilon from simulation calibrated on data. The beam-pipe region is uninstrumented, so forward scattering must be extrapolated or specially measured. Every cross section is part measurement, part controlled correction.

## Extracting structure: the inverse problem

The cleanest case is elastic electron scattering: the electromagnetic interaction is calculable, so deviations from point-charge (Mott) scattering measure the charge distribution through a **form factor** F(q), where \hbar q is the momentum transfer:

$$ \left(\frac{d\sigma}{d\Omega}\right) = \left(\frac{d\sigma}{d\Omega}\right)_{\text{point}} |F(q)|^2, \qquad F(q) = \int \rho(\mathbf{r}) e^{i\mathbf{q}\cdot\mathbf{r}/\hbar} d^3r, $$

with \rho normalised to unity. F(q) is the Fourier transform of \rho: large q probes small distances, resolution \sim\hbar/q. Hofstadter's 1950s experiments used this to show nuclei have a uniform interior and diffuse surface about 2\ \text{fm} thick. Inverting,

$$ \rho(r) = \frac{1}{2\pi^2} \int_0^{\infty} F(q) \frac{\sin(qr/\hbar)}{qr/\hbar} q^2 dq, $$

requires F(q) at all q; data are finite and noisy, so one fits parametrised densities instead. That is the inverse problem: model assumptions fill the gaps. The same logic, with parton distributions replacing \rho, underlies SLAC's 1968 deep inelastic scattering, which revealed point-like quarks in the proton.

## Neutron, X-ray, and electron scattering

Different projectiles answer different questions, because they couple to different properties and penetrate differently.

**X-rays** scatter from electrons, so X-ray diffraction maps electron density and hence crystal structure — the method behind the DNA double helix and most of solid-state crystallography. Wavelengths near 0.1\ \text{nm} match atomic spacings, giving Bragg peaks when 2d\sin\theta = n\lambda.

**Neutrons** have no charge, penetrate deeply, and scatter from nuclei with strengths that vary irregularly between isotopes; they also carry a magnetic moment and scatter from magnetic moments. Neutron scattering therefore locates light atoms such as hydrogen next to heavy ones (where X-rays are blind), distinguishes isotopes, and maps magnetic order — none of which X-rays do well. Inelastic neutron scattering measures phonons and magnons, the collective excitations of a material, through energy loss.

**Electrons** scatter strongly and can be focused into a fine probe, giving electron microscopy and diffraction from tiny samples; at high energy they become the precision structure tool described above. Their strong interaction is also the limitation: they rarely penetrate bulk material, so they report on surfaces and thin foils.

Choosing a projectile is choosing a coupling and a penetration depth. The physics question decides.

## Backgrounds and systematics

**Backgrounds** — other processes with similar final states, misidentified particles, noise — mimic the signal. They are estimated from **control regions** enriched in background and from simulation normalised to data, then subtracted. The 2012 Higgs discovery was a small excess over a large, carefully modelled background; it rested as much on background control as on signal.

Errors divide into **statistical**, shrinking as 1/\sqrt{N}, and **systematic**, which do not: luminosity uncertainty (typically 1–2% at the LHC), efficiency calibration, energy scale, and theoretical uncertainties in the corrections. A measurement with a million events and a 5% luminosity uncertainty is a 5% measurement, however impressive the statistics. Designing an experiment means deciding in advance which uncertainty will dominate and spending effort there — often on calibration and control samples rather than on raw event count.

## Worked examples

**Example 1 — Event rate.** A process has \sigma = 50\ \text{pb} (1\ \text{pb} = 10^{-36}\ \text{cm}^2). At \mathcal{L} = 2\times10^{34}\ \text{cm}^{-2}\text{s}^{-1}, N = \mathcal{L}\sigma = 2\times10^{34} \times 50\times10^{-36} = 1.0\ \text{s}^{-1}. Over a 10^7\ \text{s} run (about four months of live time), that is 10^7 produced events; with A\varepsilon = 0.1, 10^6 recorded.

**Example 2 — Rutherford backscattering.** For 5\ \text{MeV} alphas (z=2) on gold (Z=79), the distance of closest approach in a head-on collision is r_{\min} = zZe^2/(4\pi\varepsilon_0 E). Using e^2/(4\pi\varepsilon_0) = 1.44\ \text{eV·nm}: r_{\min} = 2(79)(1.44\ \text{eV·nm})/(5\times10^6\ \text{eV}) \approx 4.6\times10^{-5}\ \text{nm} = 46\ \text{fm}. The alpha turns around 46\ \text{fm} from the centre, well outside the gold nucleus (radius \approx 7\ \text{fm}), so pure Coulomb scattering holds — consistent with Geiger and Marsden. To touch the nucleus needs roughly 5 \times 46/7 \approx 33\ \text{MeV}.

**Example 3 — Resolution from momentum transfer.** An electron scatters with momentum transfer qc = 500\ \text{MeV}. The spatial resolution is \Delta x \sim \hbar/q = \hbar c/(qc) = 197\ \text{MeV·fm}/500\ \text{MeV} \approx 0.4\ \text{fm}, smaller than a proton radius (0.84\ \text{fm}). Such scattering resolves structure inside the proton; a 50\ \text{MeV} transfer, giving \Delta x \approx 4\ \text{fm}, sees the proton as essentially a point with a form-factor correction.

## Exercises

1. A collider delivers \int\mathcal{L} dt = 150\ \text{fb}^{-1}. How many events of a process with \sigma = 20\ \text{fb} are produced? How many are recorded if A\varepsilon = 0.05?
2. A beam flux \Phi = 10^{10}\ \text{s}^{-1} (total, on target) strikes a target with N_t = 10^{22}\ \text{cm}^{-2}. Find the reaction rate for \sigma = 1\ \text{barn}.
3. Using the Rutherford formula's angular dependence, find the ratio of d\sigma/d\Omega at \theta = 10^\circ to that at \theta = 90^\circ for the same beam and target.
4. A tracker has B = 2\ \text{T}. What radius of curvature does a 10\ \text{GeV}/c muon follow? What about a 100\ \text{GeV}/c muon, and why does momentum resolution worsen at high p?
5. X-rays of wavelength 0.154\ \text{nm} diffract from planes spaced d = 0.30\ \text{nm}. Find the first-order Bragg angle \theta.
6. An experiment records 10{,}000 signal events over a background of 40{,}000 known exactly. Estimate the statistical significance S/\sqrt{S+B}. If the background is instead known to 2% systematic uncertainty, what dominates?

### Solutions

1. N = \sigma \int\mathcal{L}dt = 20\ \text{fb} \times 150\ \text{fb}^{-1} = 3000 produced; recorded = 3000 \times 0.05 = 150.
2. R = \Phi_{\text{per area}} form: with total beam rate \dot N = 10^{10}\ \text{s}^{-1} on a thin target, R = \dot N N_t \sigma = 10^{10} \times 10^{22} \times 10^{-24}\ \text{cm}^2 = 10^8\ \text{s}^{-1}. (Thin-target assumption: N_t\sigma = 0.01 \ll 1, satisfied.)
3. Ratio = \sin^4(45^\circ)/\sin^4(5^\circ) = (0.707)^4/(0.0872)^4 = 0.25/(5.8\times10^{-5}) \approx 4300. Forward scattering dominates by orders of magnitude.
4. R = p/(0.3B) = 10/(0.6) \approx 16.7\ \text{m}; for 100\ \text{GeV}/c, R \approx 167\ \text{m}. The track is nearly straight, so a fixed position-measurement error translates into a growing fractional momentum error, \delta p/p \propto p.
5. \sin\theta = \lambda/(2d) = 0.154/0.60 = 0.257, so \theta \approx 14.9^\circ.
6. Significance = 10{,}000/\sqrt{50{,}000} \approx 10{,}000/224 \approx 45\sigma statistically. A 2% background systematic is 0.02 \times 40{,}000 = 800 events, far larger than the statistical fluctuation of \sqrt{50{,}000} \approx 224; systematics dominate, and more data alone will not help.

## Essay prompts

1. Rutherford inferred a nucleus from a rate of one in eight thousand; the Higgs was inferred from a small excess over background. Compare the logic of the two inferences: what was the null model in each case, what would have falsified the conclusion, and where did systematic uncertainty enter?
2. Scattering measures Fourier transforms of structure, over a finite range, with noise. Discuss the inverse problem this creates, using nuclear charge densities or parton distributions as your example, and explain how using several projectiles (electrons, neutrons, X-rays) mitigates the ambiguity.
