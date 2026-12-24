# Topic 2 — Quantum Efficiency and Spectral Response

Quantum efficiency is the cell's report card, wavelength by wavelength. The **external quantum efficiency**, EQE(λ), is the number of electrons collected in the external circuit per photon incident on the cell at wavelength λ. The **internal quantum efficiency**, IQE(λ), counts electrons per photon actually absorbed, so IQE = EQE/(1 − R(λ)) where R is reflectance, ignoring parasitic absorption. A good crystalline-silicon cell has EQE above 0.95 through much of the visible, falling at short wavelengths where front-surface recombination and emitter losses bite, and falling beyond about 1000 nm where absorption weakens and carriers generated deep in the wafer recombine before collection. EQE cannot exceed 1 for an ordinary cell (one pair per photon); values reported above 1 indicate measurement error or exotic multiple-exciton processes not present in commercial devices.

EQE connects spectrum to current. The short-circuit current density is the integral over wavelength of EQE times the incident photon flux Φ(λ) (photons per unit area, time and wavelength), times the elementary charge:

$$ J_{sc} = q ∫_{λ_1}^{λ_2} EQE(λ) Φ(λ) dλ $$

where the integral runs over the spectrum. Photon flux, not power, is the right weighting: a watt of 1000 nm light contains 2.5 times as many photons as a watt of 400 nm light, and each photon counts once. This is why the red-rich morning spectrum of PV-001 Topic 3 is not as poor for silicon as its power suggests, and why spectral response is expressed per photon. The related **spectral responsivity** S(λ), in amperes per watt, is S = EQE × qλ/(hc) = EQE × λ(nm)/1240 A/W. At λ = 800 nm and EQE = 0.95, S = 0.95 × 800/1240 = 0.61 A/W. Responsivity rises with wavelength at fixed EQE because longer-wavelength photons are cheaper in energy, so a watt buys more of them; it then collapses at the band edge where EQE falls to zero.

Reading an EQE curve diagnoses a cell. A depressed blue response (300–450 nm) points to front-surface recombination, a too-heavy emitter (a "dead layer" where carriers recombine before reaching the junction), or absorption in the antireflection coating. A depressed red/infrared response (900–1100 nm) points to short bulk lifetime, poor rear passivation, or insufficient light trapping. A uniform depression across the spectrum suggests reflectance or shading by front grid fingers — metal fingers covering 3–5% of the front area shade that fraction unless busbar and finger design minimises it. Production lines measure EQE on samples and use the shape, not just J_sc, to steer process changes; two cells with equal efficiency can have opposite EQE defects requiring opposite fixes.

Numbers anchor the integral. Under AM1.5G at 1000 W/m², the photon flux above silicon's gap corresponds to a maximum J_sc of about 43.5 mA/cm² if EQE were 1 for every above-gap photon and 0 below. Real high-quality silicon cells reach J_sc of 41–42.5 mA/cm², capturing about 95% of the available photon current; the missing few percent are reflection, grid shading, parasitic absorption and incomplete infrared collection. A typical production cell at J_sc = 40 mA/cm² over an area of 182 mm × 182 mm (331 cm²) delivers I_sc = 0.040 × 331 = 13.2 A. Current density, not total current, is the material-and-design figure; total current follows from cell size, which is why larger wafer formats raise module current and force changes in strings and inverters (PV-005).

EQE is measured with monochromatic light, usually chopped and detected with a lock-in amplifier against a calibrated reference detector, often with white bias light to set the cell near operating conditions. The measurement is small-signal: it reports collection probability at short circuit. At the maximum-power point the junction is forward-biased, the depletion region narrower, and collection of marginally collected carriers slightly worse; EQE at short circuit therefore slightly overstates operating collection, one of several small corrections between laboratory characterisation and field yield. Temperature also shifts the EQE edge: as the gap shrinks with heating, the infrared cutoff moves to longer wavelength by roughly 0.3 nm per kelvin, adding a little current — the microscopic origin of the positive temperature coefficient of I_sc.

For other technologies the EQE shape reflects their gaps and architecture. CdTe (1.45 eV) cuts off near 855 nm, surrendering the 855–1107 nm photons silicon uses, in exchange for higher voltage per photon. Perovskites near 1.55 eV cut off near 800 nm. A tandem stacking a 1.7 eV top cell over silicon splits the spectrum: the top cell takes blue and green photons at high voltage, transmits red and infrared to silicon, and the series connection forces current matching, so the tandem EQE shows two plateaus whose integrals must balance. Quantum efficiency is thus the common language in which single-junction limits and multi-junction gains are both stated.

EQE also governs how a cell behaves away from the reference spectrum. Two cells with equal J_sc under AM1.5G but different EQE shapes diverge under morning, cloudy or high-altitude spectra: the cell with stronger blue response gains under diffuse skies, the cell with stronger infrared response gains under red-rich low Sun. Yield models that apply spectral correction factors are integrating EQE against modelled spectra hour by hour. For bifacial cells, rear EQE is measured separately and summarised by bifaciality, the ratio of rear to front efficiency, typically 0.7 to 0.85. Reporting EQE curves, not only J_sc, is therefore part of complete cell characterisation, and procurement for unusual spectra — high altitude, desert, indoor light — should ask for them.

> **Misconception:** EQE of 0.95 means 95% of the light's energy becomes electricity. EQE counts electrons per photon; energy efficiency also depends on voltage per electron relative to photon energy, which is where thermalisation and the diode limit exact their toll.

## Worked examples

1. **Responsivity.** EQE = 0.90 at 600 nm: S = 0.90 × 600/1240 = 0.435 A/W. Incident monochromatic power 2 mW on the cell gives I = 0.87 mA.
2. **IQE from EQE.** EQE = 0.92, reflectance R = 0.04: IQE = 0.92/0.96 = 0.958. Of absorbed photons, 4.2% fail to produce collected electrons.
3. **Cell current.** J_sc = 41.5 mA/cm², cell 210 mm × 210 mm = 441 cm². I_sc = 0.0415 × 441 = 18.3 A.

## Exercises

1. Find S at λ = 500, 900 and 1100 nm for EQE = 0.95, 0.90 and 0.30 respectively.
2. EQE = 0.88 with R = 0.10. Find IQE. If coating improves R to 0.03 at same IQE, find new EQE.
3. Maximum photon current for silicon under AM1.5G is 43.5 mA/cm². A cell achieves J_sc = 39.8 mA/cm². What fraction of available photon current is collected, and what is I_sc for a 331 cm² cell?
4. Monochromatic light at 700 nm, power 5 mW, EQE 0.94. Find current via responsivity, and photon rate check: photon energy 1240/700 = 1.77 eV = 2.84 × 10⁻¹⁹ J.
5. Grid fingers shade 4% of area; reflectance 3%; IQE 0.97. Estimate peak EQE.
6. A tandem top cell (E_g = 1.70 eV) over silicon: find top-cell cutoff wavelength and state which photons reach silicon.

## Solutions

1. S = EQE·λ/1240: 0.95×500/1240 = 0.383 A/W; 0.90×900/1240 = 0.653 A/W; 0.30×1100/1240 = 0.266 A/W.
2. IQE = 0.88/0.90 = 0.978. New EQE = 0.978 × 0.97 = 0.949.
3. Fraction = 39.8/43.5 = 0.915. I_sc = 0.0398 × 331 = 13.2 A.
4. S = 0.94 × 700/1240 = 0.531 A/W; I = 0.531 × 0.005 = 2.65 mA. Photon rate = 0.005/2.84×10⁻¹⁹ = 1.76 × 10¹⁶/s; electrons = 0.94 × that = 1.66 × 10¹⁶/s; I = 1.66×10¹⁶ × 1.602×10⁻¹⁹ = 2.65 mA. Consistent.
5. EQE ≈ (1 − 0.04)(1 − 0.03)(0.97) = 0.96 × 0.97 × 0.97 ≈ 0.903.
6. λ_g = 1240/1.70 = 729 nm. Photons longer than ~729 nm (and shorter than silicon's 1107 nm) reach the silicon bottom cell, apart from parasitic losses.

## Essay prompts

1. Sketch in words the EQE curve of a good silicon cell and assign each feature — blue fall, plateau, infrared fall — to a physical mechanism and a process remedy.
2. Why is current computed from photon flux rather than power? Use responsivity to explain why a watt of infrared light can produce more current than a watt of blue light, yet less power at the terminals.
