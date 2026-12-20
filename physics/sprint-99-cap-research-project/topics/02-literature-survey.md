# Topic 2 — Literature Survey and Prior Results

No research question exists in a vacuum. Someone has usually measured a similar quantity, derived a similar model, or discovered the trap that the new project is about to fall into. A literature survey is the systematic search for that prior knowledge: what is known, how well it is known, which methods worked, and where disagreement remains. Done well, it prevents wasted effort, supplies realistic effect sizes and uncertainties for feasibility estimates, and locates the gap that makes the new project worth doing. Done badly — a handful of convenient sources quoted without scrutiny — it decorates a report while misleading its design.

## What a survey must deliver

A survey has four deliverables. First, the established result: the accepted value, law, or model, with its stated uncertainty and domain of validity. Second, the methods landscape: how others measured or computed the quantity, what apparatus or approximations they used, and what limited their accuracy. Third, the disagreements: values that scatter more than their uncertainties allow, models that fail in some regime, effects reported by one group and not another. Fourth, the gap: the specific range, combination, or precision that prior work has not covered and that the new project will address.

Notice that only the first deliverable is a fact to quote. The others are judgements to argue. A report whose literature section merely lists what each source said, in sequence, has not yet done the work. Synthesis means comparing sources against each other: converting units, aligning definitions, checking whether two "different" results actually agree within uncertainties, and explaining why one method should be trusted more in a particular regime. The reader should finish the survey understanding the state of the question, not just its bibliography.

Sources differ in kind and in trust. Textbooks summarise settled knowledge and are excellent for theory and standard methods, but they rarely report the newest values or the messy limits of a technique. Peer-reviewed papers report original work with methods described for scrutiny, though publication does not guarantee correctness. Preprints and reports are faster and less filtered. Manufacturer datasheets are authoritative for instrument specifications and silent about everything else. General web pages vary from excellent university material to confident nonsense. A survey should prefer primary sources for numbers that the project will rely on, and should record enough bibliographic detail — author, title, year, and where it was published or posted — for a reader to find each source again.

## Searching systematically

Systematic searching starts with keywords and their synonyms. A project on pendulum period might search "pendulum period amplitude correction", "simple pendulum large angle", and "physical pendulum moment of inertia", because different authors name the same physics differently. Combining terms narrows results; synonyms joined by OR widen them. Each search should be logged with its terms and date, so the survey can be repeated or extended later. The log sounds bureaucratic until the moment a half-remembered result must be found again under deadline pressure.

Two expansion techniques complement keyword search. Backward citation chasing follows the references of a good paper to the earlier work it builds on. Forward chasing finds later papers that cite it, revealing corrections, replications, and extensions. Starting from one strong source and chasing in both directions often maps a field faster than repeated keyword searches, because the citation network encodes what practitioners themselves found relevant.

Screening keeps the survey finite. Titles and abstracts are read first; most records are excluded for clear reasons such as wrong system, wrong regime, or no usable data. Full texts are read for the survivors, and a smaller set is included as evidence in the report. Recording the numbers at each stage — found, deduplicated, screened, read, included — makes the survey auditable and exposes bias: a survey that included only sources agreeing with the expected answer should be visible as such from its own funnel. Exclusion criteria should be stated before screening where possible, for the same pre-commitment reason discussed in Topic 1: criteria invented afterwards tend to exclude inconvenient results.

## Reading a paper critically

A research paper is an argument, and reading it means checking the argument, not absorbing the conclusion. The abstract states the claim; the methods section states what was actually done; the results show the evidence; the discussion interprets it. Critical reading asks: What exactly was measured, and is it the same quantity the new project needs? What were the uncertainties, and are they random, systematic, or both? Were controls and calibrations described? Do the graphs show the data or only a fitted line? Does the conclusion stay inside the range actually explored, or does it extrapolate silently?

Numerical claims deserve arithmetic checks. If a paper reports a period of 2.01 s for a 1.00 m pendulum, the implied g is 4π²L/T² = 39.48/4.0401 ≈ 9.77 m/s², close to the standard 9.81 m/s²; the claim is plausible. If the same paper reported T = 1.50 s, the implied g would be about 17.5 m/s², and something — units, length definition, or a misprint — would need investigation before the number is used. Such checks take a minute and catch a surprising fraction of transcription and unit errors, including errors in one's own notes.

Uncertainties are the part of a result most often dropped in casual citation, and dropping them destroys information. "g = 9.78" and "g = 9.84" look contradictory; "g = 9.78 ± 0.04" and "g = 9.84 ± 0.02" are compatible within about 1.3 combined standard uncertainties, since the difference 0.06 is comparable to √(0.04² + 0.02²) = √0.0020 ≈ 0.045. A survey that preserves uncertainties can combine results; a survey that strips them can only list disagreements.

## Combining prior results

When several independent measurements of the same quantity exist, the best combined estimate weights each by the inverse square of its uncertainty:

$$ x_mean = Σ(w_i x_i)/Σw_i,  w_i = 1/σ_i² $$

and the uncertainty of the combination is σ_mean = 1/√(Σw_i). Precise results dominate, as they should, but a result with a suspiciously small claimed uncertainty also dominates, which is why claimed uncertainties must be scrutinised rather than merely harvested. If the scatter of the values exceeds what their uncertainties predict, the honest conclusion is that at least one uncertainty is underestimated — a common situation in real metrology, and itself a finding worth reporting in the survey.

Consistency can be quantified with a chi-square statistic, Σ((x_i − x_mean)/σ_i)², compared with the number of degrees of freedom, typically the number of measurements minus one. A chi-square near the degrees of freedom indicates consistency; a value many times larger indicates underestimated uncertainties or an unrecognised systematic difference between methods. This test reappears in Topic 7 for judging model fits; in the survey it judges whether prior results can be pooled at all.

The survey ends by writing the gap statement: one short paragraph stating what is known, what is not, and exactly what the new project will add. If that paragraph cannot be written, either the survey is incomplete or the project has no clear purpose yet. Both are cheaper to discover at this stage than after data collection.

> **Misconception:** A literature survey is a list of sources summarised one by one, assembled to show that reading occurred. Its real function is decision-making: choosing methods, setting expected effect sizes, avoiding known traps, and locating the gap. A related error is quoting values without uncertainties or conditions, which makes compatible results look contradictory and incompatible ones look fine. A third error is searching only for support. A survey that never encounters a result the researcher wishes were absent has probably screened by agreement rather than by relevance.

## Worked examples

**Example 1 — The screening funnel.** A search returns 240 records. Removing 36 duplicates leaves 204 to screen by title and abstract. Of these, 168 are excluded as irrelevant, leaving 36 full texts to read. Fourteen are finally included as evidence. The inclusion rate is 14/240 ≈ 5.8 percent of the original records, and 14/36 ≈ 39 percent of the full texts read. Reporting the funnel lets a reader judge whether the survey was broad and whether exclusions look principled.

**Example 2 — Weighted mean of two measurements.** Two groups report g = 9.78 ± 0.04 m/s² and g = 9.84 ± 0.02 m/s². The weights are w_1 = 1/0.04² = 625 and w_2 = 1/0.02² = 2500. The weighted mean is (625 × 9.78 + 2500 × 9.84)/(625 + 2500) = 30712.5/3125 ≈ 9.83 m/s², with σ_mean = 1/√3125 ≈ 0.018 m/s². The more precise result pulls the combination toward itself, but the less precise one still contributes.

**Example 3 — Checking consistency.** For the same two results about their weighted mean 9.828, chi-square = ((9.78 − 9.828)/0.04)² + ((9.84 − 9.828)/0.02)² = 1.44 + 0.36 = 1.8, with one degree of freedom. A value of 1.8 where about 1 is expected is unremarkable; the results are consistent, and pooling them is defensible. Had chi-square been 25, at least one uncertainty would be suspect.

## Exercises

1. A search finds 180 records; 25 are duplicates, 120 are excluded at screening, and 9 are finally included. How many full texts were read? What fraction of screened records was included?
2. A source reports T = 1.42 s for a pendulum of L = 0.50 m. Compute the implied g and judge plausibility.
3. Measurements x = 5.20 ± 0.10 and x = 5.35 ± 0.05. Compute the weighted mean and its uncertainty.
4. Two results differ by 0.30 units with uncertainties 0.10 and 0.10. Compute the difference in units of the combined uncertainty and comment.
5. Give one reason to chase citations forward from a key paper, and one reason backward.
6. A survey includes only papers whose values agree with the expected answer. Name the bias and one procedural defence against it.

### Solutions

1. After deduplication: 180 − 25 = 155 screened. Full texts read: 155 − 120 = 35. Included fraction of screened: 9/155 ≈ 5.8 percent.
2. g = 4π²L/T² = 39.48 × 0.50/2.0164 ≈ 9.79 m/s², close to 9.81 m/s². The report is plausible; small differences could reflect length definition or local g.
3. Weights: 1/0.10² = 100 and 1/0.05² = 400. Mean = (100 × 5.20 + 400 × 5.35)/500 = (520 + 2140)/500 = 5.32. Uncertainty = 1/√500 ≈ 0.045. So x = 5.32 ± 0.045.
4. Combined uncertainty = √(0.10² + 0.10²) ≈ 0.141. The difference is 0.30/0.141 ≈ 2.1 combined standard uncertainties: mildly surprising, worth noting, not yet a contradiction.
5. Forward chasing finds later corrections, replications, and extensions that may supersede the key paper. Backward chasing finds the original methods and data the key paper relied on, which may contain details or caveats the later summary omitted.
6. Confirmation bias in source selection. Defences include stating inclusion criteria before screening, logging the full funnel with exclusion reasons, and deliberately searching for contradictory terms such as "no effect" or "discrepancy".

## Essay prompts

1. "A literature survey is an argument about the state of knowledge, not a catalogue of papers." Explain what distinguishes synthesis from summary, with reference to uncertainties and methods.
2. When prior results disagree beyond their stated uncertainties, what are the possible explanations, and how should that disagreement shape the design of a new project?
