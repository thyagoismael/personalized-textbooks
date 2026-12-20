# Topic 7 — Radiation, Ionization, and Absorbed Dose

Radioactivity matters to living things because radiation deposits energy in tissue, and deposited energy breaks molecules. Yet the energies involved are, in bulk terms, trivial: a whole-body dose that would kill half of those exposed raises body temperature by about a thousandth of a degree. The damage is not thermal but microscopic — energy delivered in dense, localized packets that ionize molecules along particle tracks, including DNA. This topic builds the quantitative language of dose: ionization, absorbed dose in grays, dose rate, and how each radiation type deposits its energy. Topic 8 adds biological weighting, background, limits, and protection.

## Ionization and tracks

An ionizing radiation carries enough energy per particle or photon to knock electrons off atoms, typically requiring of order 10 eV or more per ionization. Alpha particles, beta particles, gamma rays, X-rays, and neutrons all qualify; visible light and radio waves do not, however intense, because their photons are individually too weak — intensity cannot substitute for photon energy in ionization. In water or tissue, creating one ion pair costs on average about 33 eV of deposited energy, so a 1 MeV particle fully stopped produces roughly 30,000 ionizations along its track.

Track structure differs sharply by radiation type. An alpha particle deposits its several MeV within tens of micrometres: linear energy transfer, LET, of order 100 keV per micrometre, a dense column of damage that cells struggle to repair correctly. A beta particle spreads its energy over millimetres to centimetres, LET around 0.2 keV per micrometre, sparse ionizations. Gamma rays deposit energy through the fast electrons they set in motion, so their tracks resemble beta tracks, sparse and scattered. Neutrons, uncharged, knock protons and other nuclei into motion; those recoiling charged particles, especially protons, have intermediate to high LET. Dense tracks cause clustered DNA damage — multiple breaks close together — which is the physical root of the different biological effectiveness formalized in Topic 8.

## Absorbed dose: the gray

Absorbed dose D is energy deposited per unit mass:

$$ D = E / m $$

with unit the gray, 1 Gy = 1 joule per kilogram. The older unit rad equals 0.01 Gy. Dose is an average over a specified mass: whole body, an organ, or a gram of tissue near a source. A dose of 1 Gy to a 70 kg person deposits 70 J in total, warming tissue by roughly 1/4,186 of a degree per gray if spread through water — about 0.00024 degrees. The lethality of a few grays delivered acutely to the whole body therefore has nothing to do with heating; it is the pattern of ionization, concentrated in cell nuclei and DNA, that kills cells faster than tissues can replace them.

Dose rate matters as much as dose. Cells repair much sublethal damage over hours, so the same total dose spread over years is far less harmful, for acute effects, than delivered in minutes. Radiotherapy exploits fractionation: splitting dose into daily fractions lets healthy tissue repair between sessions while tumour control accumulates. Conversely, dose-rate is what shielding and distance calculations target in protection: millisieverts per hour at a workstation, integrated over occupancy time.

## From activity to dose rate

Connecting a source's activity to dose requires knowing radiation type, energy, geometry, and absorption. A useful mental model: dose rate from a point gamma source falls with inverse square of distance and rises in proportion to activity and photon energy, reduced by shielding attenuation as in Topic 3. As a rough benchmark, 1 curie (37 GBq) of cobalt-60 gives a dose rate of order 13 mGy per hour at 1 metre; the same activity of caesium-137 gives roughly 3 mGy per hour at 1 metre, reflecting lower photon energy and yield. These are serious dose rates — an hour at 1 metre from such a source approaches annual occupational limits — while the same activities sealed, shielded, and handled remotely are routine industrial tools. Geometry and shielding, not activity alone, decide exposure.

Internal emitters invert the problem. An alpha emitter outside the body deposits its energy in dead skin and air; inhaled or ingested, it irradiates living tissue at point-blank range for as long as it remains in the body. The relevant quantities become intake, distribution among organs, and retention: physical half-life combined with biological elimination gives an effective half-life governing how long the dose continues. Iodine concentrates in the thyroid, which is why iodine-131 both treats thyroid disease and is a key internal hazard after reactor accidents; radium and plutonium deposit in bone; radon progeny plate onto lung tissue. Committed dose integrates the dose rate over the years following an intake.

## Detectors measure interactions, not dose

No detector measures dose directly; each measures interactions and infers. Geiger–Müller counters count ionization events with high sensitivity but poor energy information, and their count rate converts to dose only with calibration for a specified radiation. Ionization chambers measure charge liberated in a known gas mass and are the reference instruments for dose, because charge per unit mass in air connects cleanly to energy deposition. Scintillation detectors convert deposited energy to light, giving energy spectra. Semiconductor detectors do the same with charge, achieving the fine resolution of gamma spectroscopy. Personal dosimeters — film, thermoluminescent, or electronic — record cumulative dose to the wearer. Choosing an instrument means matching sensitivity, energy response, and dose-rate range to the task; a clicking counter near a source proves presence, not magnitude of risk.

## Deterministic and stochastic effects

Radiation health effects divide into two families. Deterministic effects, now often called tissue reactions, appear above threshold doses and worsen with dose: skin reddening around a few grays to a local area, cataracts with threshold near 0.5 Gy to the lens, temporary sterility, and at whole-body acute doses of roughly 3 to 5 Gy, lethal bone-marrow failure without treatment. These arise from killing or disabling many cells; below threshold, repair and replacement keep up. Stochastic effects — cancer induction and heritable effects — are treated in protection as having probability proportional to dose with no threshold, while severity does not depend on dose. That linear no-threshold model is a prudent protection assumption extrapolated from higher-dose data; at doses of a few millisieverts the predicted excess risk is far too small to measure directly against background cancer rates. Topic 8 uses these ideas quantitatively.

> **Misconception:** A becquerel is a unit of danger, so equal activities are equally hazardous. Activity counts decays; hazard depends on radiation type and energy, whether the source is inside or outside the body, which organs it reaches, and for how long. A gigabecquerel of tritium, emitting feeble beta particles, and a gigabecquerel of a gamma or alpha emitter present utterly different risks. A companion error is that dose is a temperature-like quantity: a gray is only a joule per kilogram, thermally negligible, and its biological power comes from microscopic concentration along tracks.

## Worked examples

**Example 1 — Ionizations from a dose.** Tissue absorbs 1 mGy, that is 0.001 J per kg. At 33 eV per ion pair, with 1 eV = 1.602 × 10⁻¹⁹ J, each pair costs about 5.3 × 10⁻¹⁸ J, so 1 mGy creates about 0.001 / 5.3 × 10⁻¹⁸ ≈ 1.9 × 10¹⁴ ion pairs per kilogram. A cell of mass about 10⁻¹² kg receives on average roughly 190 ionizations at 1 mGy, most in water, a small fraction in DNA — which is why repair, not absence of damage, is the normal story at low dose.

**Example 2 — Heating check.** A whole-body dose of 4 Gy deposits 4 J/kg. With specific heat near that of water, 4,186 J per kg per degree, the temperature rise is 4/4,186 ≈ 0.001 degrees. The same 4 Gy acutely is potentially lethal through marrow and gut cell killing. Energy amount is the wrong intuition; energy concentration along tracks is the right one.

**Example 3 — Distance and time.** A gamma source gives 0.80 mSv per hour at 1.0 m. A worker must spend 30 minutes at 2.0 m. Dose rate falls by inverse square to 0.80/4 = 0.20 mSv per hour, so the dose is 0.20 × 0.5 = 0.10 mSv. Adding one half-value layer of shielding halves it again to 0.050 mSv. Time, distance, shielding multiply together.

## Exercises

1. A 5.0 MeV alpha particle stops in tissue. Roughly how many ion pairs does it create, at 33 eV per pair? Over what distance, order of magnitude, and what LET does that imply?
2. An organ of mass 0.20 kg absorbs 0.010 J from a medical procedure. What is the absorbed dose to the organ? If the same energy were spread over a 70 kg body, what whole-body dose would result?
3. A source gives 6.0 mGy per hour at 0.50 m. Estimate dose rate at 3.0 m. How long could a worker stay there to accumulate 0.10 mGy?
4. Explain why alpha emitters are primarily an internal hazard while gamma emitters are primarily an external hazard, using range and LET.
5. Two sources each have activity 1 GBq: tritium (beta endpoint 18.6 keV) and cobalt-60 (gamma rays totalling about 2.5 MeV per decay). Estimate the total radiation power of each, using average beta energy about 6 keV for tritium. What does the comparison show?
6. A Geiger counter reads 5,000 counts per minute near a source and 40 counts per minute background. State what can and cannot be concluded about dose without further calibration.

### Solutions

1. Ion pairs ≈ 5.0 × 10⁶ eV / 33 eV ≈ 1.5 × 10⁵. Range is tens of micrometres, say 40 micrometres, giving LET ≈ 5,000 keV / 40 micrometres ≈ 125 keV per micrometre, densely ionizing.
2. Organ dose = 0.010/0.20 = 0.050 Gy = 50 mGy. Spread over 70 kg: 0.010/70 ≈ 1.4 × 10⁻⁴ Gy ≈ 0.14 mGy. Dose depends on the mass over which energy is averaged; organ dose and whole-body dose answer different questions.
3. Distance factor 6, dose rate falls by 36: 6.0/36 ≈ 0.17 mGy per hour. Time for 0.10 mGy ≈ 0.10/0.17 ≈ 0.60 hours, about 36 minutes.
4. Alpha range is centimetres in air and tens of micrometres in tissue, so external alphas die in dead skin, but internal alphas deposit high-LET energy directly in living cells. Gamma rays penetrate the whole body from outside, depositing sparse ionization throughout; internally they partly escape, reducing local dose per decay.
5. Tritium power ≈ 10⁹ × 6,000 eV × 1.602 × 10⁻¹⁹ J/eV ≈ 9.6 × 10⁻⁷ W, about a microwatt. Cobalt-60: 10⁹ × 2.5 × 10⁶ × 1.602 × 10⁻¹⁹ ≈ 4.0 × 10⁻⁴ W, about 400 times more, and penetrating. Equal activity, wildly different hazard.
6. The source is clearly present and count rate is about 125 times background. Dose cannot be inferred without knowing radiation type, energy, geometry, and the counter's calibrated response; the same count rate could correspond to very different dose rates.

## Essay prompts

1. A lethal dose barely warms the body. Explain this paradox through track structure, LET, and ionization density, and use it to distinguish alpha, beta, gamma, and neutron damage.
2. Trace the chain from activity in becquerels to absorbed dose in grays for an external gamma source and for an inhaled alpha emitter. Where do geometry, shielding, retention, and organ distribution enter, and why is activity alone a poor hazard measure?
