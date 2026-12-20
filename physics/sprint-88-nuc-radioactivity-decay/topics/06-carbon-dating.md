# Topic 6 — Carbon Dating and Radiometric Clocks

Every living thing is slightly radioactive, and that fact is a clock. Cosmic rays continually manufacture carbon-14 in the upper atmosphere; plants absorb it as carbon dioxide, animals eat plants, and while an organism lives its carbon-14 fraction tracks the atmosphere's. At death, exchange stops. The carbon-14 already present beta-decays with a half-life of about 5,730 years, unreplenished, so the surviving fraction measures the time since death. Radiocarbon dating, developed by Libby and colleagues around 1949, turned this into a tool that revolutionized archaeology and earth science. It is also the clearest example of a general pattern: radiometric dating compares a decaying parent, or its accumulated daughter, against a known initial condition.

## Production and the living reservoir

Cosmic-ray neutrons convert nitrogen-14 into carbon-14 by the reaction n + ¹⁴N → ¹⁴C + p. The carbon-14 oxidizes to carbon dioxide and mixes through atmosphere, oceans, and biosphere. In living carbon the ratio of carbon-14 to total carbon is about 1.2 × 10⁻¹²: roughly one carbon-14 atom per trillion carbon atoms. One gram of living carbon therefore contains about 6 × 10¹⁰ carbon-14 atoms and decays at about 0.23 Bq, roughly 14 decays per minute. That small but countable activity is the signal.

Production is not perfectly constant. Solar activity and Earth's magnetic field modulate the cosmic-ray flux, ocean circulation redistributes carbon, and human activity perturbs the reservoir both ways: burning fossil fuel dilutes atmospheric carbon-14 with ancient, carbon-14-free carbon, while atmospheric nuclear testing in the mid-twentieth century roughly doubled the atmospheric carbon-14 level at its peak, creating the bomb pulse, a sharp marker now used to date recent materials and trace carbon movement through ecosystems. Radiocarbon dating handles these variations by calibration rather than by assuming constancy.

## The dating equation

If F is the measured carbon-14 fraction relative to the modern living standard, the radiocarbon age is

$$ t = −(T½ / ln 2) × ln F ≈ −8,267 × ln F years $$

using T½ = 5,730 years, so the mean life is about 8,267 years. A sample with F = 0.5 is one half-life old, about 5,730 years. F = 0.25 gives about 11,460 years. F = 0.10 gives about 19,000 years. F = 0.01 gives about 38,100 years, and F = 0.001 about 57,100 years. Beyond roughly 50,000 to 60,000 years the surviving fraction is so small that contamination and background dominate, setting the practical limit of the method. Conventional radiocarbon ages are reported using the older Libby half-life of 5,568 years and a defined modern standard, then converted to calendar ages by calibration; the distinction matters when comparing published numbers.

Measurement today is usually by accelerator mass spectrometry, which counts carbon-14 atoms directly relative to carbon-12 and carbon-13, rather than waiting for decays. It needs only milligrams of carbon and reaches higher precision. The older decay-counting method needs grams of carbon and long counting times, because 0.23 Bq per gram is a whisper of a signal. Either way, Poisson statistics and background set the uncertainty: a 1 percent error in F translates to an age error of about 8,267 × 0.01 ≈ 83 years, independent of the sample's age, which is why old samples, with tiny F, are so vulnerable to small absolute contamination. Adding just 1 percent modern carbon to a truly 40,000-year-old sample raises F from about 0.0079 to about 0.0179 and makes it appear roughly 33,200 years old — nearly 7,000 years too young. Contamination control is not a detail; it is the method.

## Calibration and reservoirs

Because atmospheric carbon-14 has varied, a radiocarbon age is not directly a calendar age. Calibration curves, built from tree rings of known age and other independently dated archives, map measured radiocarbon ages to calendar age ranges. The mapping is wiggly: plateaus in the curve mean one radiocarbon age can correspond to a broad calendar range, while steep sections give precise dates. Reported results are therefore probability ranges, not single years, and honest reporting keeps them that way.

Reservoir effects add further offsets. Ocean surface water mixes with old deep water, so marine organisms appear several hundred years older than contemporaneous land organisms; local corrections are needed. Freshwater systems draining ancient carbonate rock can produce similar hard-water offsets. Isotopic fractionation — plants preferring lighter carbon isotopes slightly — is corrected using the measured carbon-13 ratio. None of these effects invalidates the method; they define the care needed to apply it, and they are why radiocarbon dates are strongest when several samples and independent evidence agree.

## What can and cannot be dated

Radiocarbon dates the death of an organism, or more precisely when its carbon stopped exchanging with the atmosphere: wood, charcoal, bone collagen, seeds, textiles, parchment. It does not date stone, metal, or the firing of pottery directly, though associated organic material may. Old wood reused in a younger structure dates the tree's death, not the building. Shells, bones, and sediments each carry reservoir and contamination caveats. The method's range, from decades (using the bomb pulse) to about 50,000 years, covers human prehistory and the last ice age superbly and nothing of deep geological time.

## Other radiometric clocks

The same logic with different half-lives covers other timescales. Potassium-40 (half-life 1.25 billion years) decays partly to argon-40, a gas trapped in cooling volcanic rock; potassium-argon and argon-argon dating clock eruptions and the fossils between them. Uranium-lead dating uses the two uranium chains ending in lead-206 and lead-207, cross-checking each other over billions of years; it dates the oldest rocks and meteorites and gives Earth's age near 4.54 billion years. Rubidium-strontium, samarium-neodymium, and lutetium-hafnium systems serve other minerals and questions. Isochron methods avoid assuming the initial daughter amount by comparing several minerals from the same rock: their present ratios fall on a line whose slope gives the age. Shorter-lived systems such as lead-210 (22 years) and caesium-137 fallout date recent sediments and ice. Choosing a clock means matching its half-life to the age sought: after too many half-lives the parent is gone; after too few, the change is unmeasurable.

A useful check on deep time: uranium-235, half-life 704 million years, has decayed far more than uranium-238 over Earth's 4.54 billion years. Only about 1.1 percent of the original uranium-235 remains, against about 49 percent of the uranium-238, which is why natural uranium today is only about 0.72 percent uranium-235. Working backward, the ratio at Earth's formation was roughly 0.31, about 24 percent uranium-235. The present composition of uranium is itself a decay clock reading.

> **Misconception:** Carbon dating measures how much carbon-14 a sample contains in absolute terms, so bigger samples look younger. The measurement is a ratio to total carbon, corrected for fractionation; sample size affects precision, not the age. A second error is that radiocarbon can date anything old, including dinosaur fossils. Dinosaurs died tens of millions of years ago, thousands of carbon-14 half-lives; no original carbon-14 survives, and any measured signal is contamination or background. The method ends near 50,000 years, and other clocks take over.

## Worked examples

**Example 1 — Age from fraction.** A charcoal sample has F = 0.60 relative to modern. Its radiocarbon age is t ≈ −8,267 × ln(0.60) ≈ 8,267 × 0.511 ≈ 4,220 years, before calibration. A second sample with F = 0.125 is three half-lives old, about 17,200 years. Note the logarithmic compression: each halving of F adds the same 5,730 years.

**Example 2 — Contamination.** A sample truly 30,000 years old has F = exp(−30,000/8,267) ≈ 0.0265. Contamination with 1 percent modern carbon gives measured F ≈ 0.99 × 0.0265 + 0.01 × 1 ≈ 0.0362. Apparent age ≈ −8,267 × ln(0.0362) ≈ 27,400 years, about 2,600 years too young. The same 1 percent contamination in a 5,000-year-old sample shifts the age by only a few decades. Old samples demand extreme cleanliness.

**Example 3 — Counting versus atom counting.** One gram of modern carbon decays at 0.23 Bq, about 14 counts per minute before detector efficiency. A 40,000-year-old gram decays at 0.23 × 0.0079 ≈ 0.0018 Bq, about one decay every nine minutes, buried in background. Accelerator mass spectrometry instead counts the roughly 4.8 × 10⁸ surviving carbon-14 atoms in that gram directly, which is why it transformed dating of old, small samples.

## Exercises

1. A sample has F = 0.75. Compute its radiocarbon age. Another has F = 0.030; compute its age and comment on reliability.
2. How many half-lives correspond to F = 0.001, and what age is that? Why is this near the practical limit?
3. A laboratory measures F with 0.5 percent relative uncertainty. What age uncertainty does that imply? Does it depend on the sample age?
4. Marine shells from a coastal site date 400 radiocarbon years older than charcoal from the same layer. Give the likely explanation and the remedy.
5. Natural uranium is 0.72 percent uranium-235. Using the survival fractions over 4.54 billion years, about 0.011 for uranium-235 and 0.49 for uranium-238, estimate the original uranium-235 percentage.
6. Which clock would you choose for: a wooden artifact suspected 3,000 years old; a volcanic layer 2 million years old; a meteorite 4.5 billion years old; lake sediment from the last century? Justify by half-life matching.

### Solutions

1. t ≈ −8,267 × ln(0.75) ≈ 8,267 × 0.288 ≈ 2,380 years. For F = 0.030, t ≈ 8,267 × 3.51 ≈ 29,000 years; reliable only with rigorous contamination control, since 1 percent modern carbon would shift it by millennia.
2. log₂(1000) ≈ 9.97 half-lives, about 57,100 years. The signal is a thousandth of modern, comparable to contamination and background levels, so ages beyond this are generally not credible by radiocarbon.
3. Age error ≈ 8,267 × 0.005 ≈ 41 years. For relative uncertainty in F it is independent of age, because age depends on ln F; the practical difficulty for old samples is achieving that relative precision on a tiny signal.
4. The marine reservoir effect: surface ocean carbon is depleted in carbon-14 by mixing with old deep water, so shells start with lower F and appear older. Apply a marine calibration with a local reservoir correction, or date terrestrial material instead.
5. Original ratio uranium-235/uranium-238 ≈ present ratio × (0.49/0.011). Present ratio ≈ 0.0072/0.9928 ≈ 0.00725. Original ratio ≈ 0.00725 × 44.5 ≈ 0.32, so uranium-235 fraction ≈ 0.32/1.32 ≈ 24 percent.
6. Radiocarbon for the wood; potassium-argon or argon-argon for the volcanic layer; uranium-lead for the meteorite; lead-210 and caesium-137 profiles for recent sediment. In each case the half-life is comparable to the age, so parent and daughter are both measurable.

## Essay prompts

1. Radiocarbon dating rests on production, exchange, death, and decay. Explain each stage, where the assumptions can fail, and how calibration and reservoir corrections rescue calendar ages from those failures.
2. "Every radiometric clock is the decay law plus an initial condition." Develop this claim across carbon-14, potassium-argon, and uranium-lead dating, including how isochron methods avoid assuming the initial daughter amount.
