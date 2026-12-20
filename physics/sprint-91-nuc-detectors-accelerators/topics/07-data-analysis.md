# Topic 7 — Data Analysis in Particle Physics

A collider produces far more collisions than anyone can record, and recorded collisions contain far more particles than the process of interest. Data analysis is the chain of decisions — what to keep, how to reconstruct it, how to select signal, how to estimate background, and how to state uncertainty — that turns electronic signals into a physics claim. This topic introduces that chain, ending with the statistical language of significance and discovery.

## Triggering: choosing what to keep

Bunch crossings occur at up to 40 MHz. Recording every crossing, at roughly a megabyte per event, would mean tens of terabytes per second, beyond any storage or network. A trigger system therefore decides in real time which crossings to keep. A first level, implemented in custom electronics and field-programmable gate arrays, uses coarse calorimeter and muon information within microseconds to reduce 40 MHz to about 100 kHz. A second level, running software on computer farms with fuller reconstruction, reduces this to about 1 kHz written to permanent storage. The reduction factor is about 40,000, and it is irreversible: a process the trigger rejects is gone. Trigger menus therefore balance physics priorities — high-momentum leptons, large missing transverse energy, jets, displaced vertices — against rate, with prescales that keep a known fraction of abundant processes for calibration. Trigger efficiency must be measured in data, typically with orthogonal triggers that select the same objects by independent means, because simulation cannot be trusted at the percent level.

At 1 kHz and 1 MB per event, data accumulate at about 1 GB/s, roughly 10 PB per 10^7 seconds of running per experiment. Distributed computing grids replicate and process these data across many countries; analysis datasets are skimmed and slimmed into smaller formats containing reconstructed objects rather than raw signals.

## Reconstruction and simulation

Reconstruction converts hits and calorimeter cells into physics objects: tracks, vertices, electrons, photons, muons, taus, jets, and missing transverse energy, each with calibrations and uncertainties. Particle-flow reconstruction, described earlier, combines subsystems into a single list of particles per event, from which jets and missing energy are built consistently. Calibration uses known resonances as standard candles: the Z boson mass peak fixes lepton energy scale; balanced photon-jet or Z-jet events fix jet response; the Higgs mass itself, once known, calibrates diphoton energy.

Simulation is the other half of analysis. Monte Carlo generators sample hard scattering from theory calculations, parton showers, hadronisation, and decays; detector simulation propagates particles through a geometric model of the apparatus, simulating ionisation, showers, and electronics response. A simulated event is then reconstructed with the same software as data. Comparison of data and simulation in control regions — selections enriched in known processes — validates or corrects the simulation. Where simulation is unreliable, backgrounds are estimated from data itself: for example, measuring a misidentification rate in a sideband and applying it to the signal region, or using the ABCD method, in which two approximately independent selection variables define four regions and the background in the signal region is predicted from the other three.

## Selection, backgrounds, and blind analysis

An analysis defines a signal region with cuts or a multivariate discriminant — boosted decision trees and neural networks are standard — chosen to maximise sensitivity. Sensitivity is not simply signal over background: a selection keeping 100 signal and 10,000 background events gives a counting significance near S/√B = 100/100 = 1 standard deviation, while keeping 50 signal and 100 background gives 50/10 = 5. Optimising S/√(S+B) or a full likelihood is the quantitative core of cut design. Because analysts can unconsciously tune cuts to make a fluctuation look like a signal, many searches are blind: the signal region data remain hidden until selection, background model, and systematic uncertainties are frozen. Unblinding then reveals the result once, honestly.

Systematic uncertainties — energy scales, efficiencies, luminosity, theory cross sections, background modelling — often dominate over statistical ones in precision measurements. They are represented as nuisance parameters in a likelihood, constrained by auxiliary measurements and profiled: for each hypothesised signal strength, nuisance parameters adjust to their best-fitting values, and the likelihood ratio between hypotheses gives confidence intervals or significance. Correlations matter: a jet energy scale shift moves signal and background together in ways that partially cancel or amplify, and only the full likelihood treatment captures this.

## Significance, discovery, and the look-elsewhere effect

Particle physics quotes significance in standard deviations, sigma. A local significance of 5σ corresponds to a one-sided probability near 2.9 × 10^-7 that background alone fluctuates as high as observed — the conventional discovery threshold, chosen harshly because the field has been burned by 3σ and 4σ effects that vanished with more data. Evidence is claimed near 3σ. Two corrections are essential. First, the look-elsewhere effect: searching many masses, channels, or selections multiplies the chance of a fluctuation somewhere, so global significance, accounting for the search space, is lower than local. A bump at an unknown mass must clear a higher bar than an excess at a predicted mass. Second, significance must include systematic uncertainties; a 5σ statistical excess with a background known only to 20 percent may be no discovery at all. When no signal is seen, analyses set limits: for example, 95 percent confidence-level upper limits on cross section or signal strength, using frequentist or Bayesian constructions whose exact meaning must be stated. A limit is a result, not a failure: it excludes models and guides theory.

Reproducibility closes the chain. Analyses preserve data, simulation, software versions, and selection code; results are reviewed internally by the collaboration before publication, with independent teams often reproducing key numbers. Open data releases allow outsiders to test ideas on real collision data at reduced scale.

A final discipline is remembering that selection efficiency and acceptance connect the recorded sample to the underlying physics. A cross-section measurement divides the background-subtracted yield by integrated luminosity, acceptance, and efficiency, each with uncertainties. Acceptance depends on the theory model used to simulate the process, so results are often quoted in a fiducial volume close to the detector selection, minimising extrapolation. Differential measurements unfold detector smearing to present distributions as functions of true quantities, a mathematically ill-posed inversion regularised by assumptions that must be stated. Good analysis is therefore as much about defining the question so it can be answered robustly as about answering it.

> **Misconception:** Analysis is mostly plotting a histogram and seeing a bump. In reality the bump, if any, emerges only after triggering, reconstruction, calibration, background estimation, systematic treatment, and statistical interpretation, each capable of creating or erasing a signal. A second error is reading 5σ as certainty: it is a probability statement about background fluctuations under a model, valid only if backgrounds and systematics are correctly described and the look-elsewhere effect is included.

## Worked examples

**Example 1 — Counting significance.** A signal region expects B = 400 background events and S = 60 signal events. Approximate significance is S/√B = 60/20 = 3.0σ, or S/√(S+B) = 60/√460 ≈ 2.8σ. To reach 5σ at the same S/B ratio, scale both by factor k: significance grows as √k, so k ≈ (5/3)^2 ≈ 2.8 times more data are needed, assuming systematics do not intervene. If background systematic uncertainty is 5 percent, that is 20 events, comparable to √B, and significance saturates unless the background estimate improves.

**Example 2 — ABCD background estimate.** Two independent cuts define regions: A (signal, both cuts passed) with background unknown, B = 200, C = 150, D = 1000 events in control regions. If the cuts are independent for background, A_background = B × C/D = 200 × 150/1000 = 30 events. Observing 55 events in A suggests an excess of 25 over background, with uncertainty from control-region statistics and from the independence assumption, which must be validated in simulation or a validation region.

**Example 3 — Trigger arithmetic.** Input 40 MHz, first level output 100 kHz, final output 1 kHz. Reduction factors are 400 and 100, total 40,000. If an event is 1 MB, final data rate is 1 GB/s. Over a year with 10^7 s of live time, that is 10^16 bytes, 10 PB, before replication and derived datasets multiply the storage footprint several times.

## Exercises

1. A search expects S = 25, B = 100. Estimate significance by S/√B and S/√(S+B). How much more data, at fixed ratio, for 5σ by the first formula?
2. A background estimate has statistical uncertainty √B and systematic uncertainty 10 percent of B. For B = 10,000, which dominates? At what B do they become equal?
3. A local excess is 4.0σ at one mass, but the search scanned 100 independent mass windows. Roughly estimate the global probability of a fluctuation this large somewhere, using local one-sided p ≈ 3.2 × 10^-5.
4. Trigger efficiency for a lepton selection is measured as 0.92 ± 0.01 using an orthogonal trigger. A signal yield before trigger is 500 events. How many are recorded, and what uncertainty does trigger efficiency contribute?
5. Explain why simulation alone is not trusted for background estimation in a search, and give two data-driven alternatives.
6. An analysis sets a 95 percent confidence-level upper limit of 10 fb on a process cross section, while a model predicts 25 fb. State precisely what can and cannot be concluded.

### Solutions

1. S/√B = 25/10 = 2.5σ. S/√(S+B) = 25/√125 ≈ 2.24σ. Significance scales as √data, so reaching 5σ needs (5/2.5)^2 = 4 times the data, if systematics remain negligible.
2. Statistical: √10,000 = 100. Systematic: 0.10 × 10,000 = 1000, dominating by a factor ten. Equality when √B = 0.1 B, i.e. B = 100. Beyond that, more data do not help without better background control.
3. Global p ≈ 1 − (1 − p_local)^100 ≈ 100 × 3.2 × 10^-5 = 3.2 × 10^-3 for small p, corresponding to about 2.7σ. The look-elsewhere effect has demoted a striking local excess to a hint.
4. Recorded ≈ 0.92 × 500 = 460 events. Relative uncertainty from efficiency is 0.01/0.92 ≈ 1.1 percent, about 5 events on the yield, to be combined with other uncertainties.
5. Simulation mismodels detector effects, misidentification rates, and higher-order theory at levels that matter when backgrounds are large or tails are probed. Alternatives: sideband extrapolation, ABCD methods, fake-rate measurements applied to loose selections, and control-region normalisation with transfer factors.
6. Cross sections above 10 fb are excluded at the stated confidence level under the analysis assumptions, so the model predicting 25 fb is disfavoured or excluded in the tested parameter space. It does not prove the process does not exist below 10 fb, nor that the broader theory is false outside the tested assumptions.

## Essay prompts

1. The trigger discards 99.9975 percent of crossings irreversibly. Discuss how trigger design shapes the physics a collider can do, and how efficiency and bias are controlled.
2. Why does particle physics demand 5σ for discovery? Discuss statistical and systematic uncertainties, the look-elsewhere effect, and historical caution, and explain what a limit means when no signal is found.
