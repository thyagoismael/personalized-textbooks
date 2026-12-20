# Topic 8 — Writing and Presenting a Report

Uncommunicated research cannot be checked, reused, or criticised by others. The report is not a decorative summary appended to the real work; writing is where gaps in reasoning become visible, often to the author first.

## Structure: the argument in sections

A standard report follows the logic of the investigation. The title states the system and the question compactly. The abstract, typically 150 to 250 words, summarises question, method, main result with uncertainty, and conclusion; many readers will read only this, so it must stand alone and must not overclaim. The introduction motivates the question and states it precisely. The literature or background section synthesises prior work and identifies the gap, as developed in Topic 2. Methods describe apparatus, procedure, controls, calibration, and analysis choices in enough detail for replication. Results present data and fits with uncertainties, reserving interpretation. Discussion interprets, compares with prior work and theory, states limitations, and proposes next steps. Conclusions answer the original question in a few sentences. References list every cited source completely.

Separating results from discussion is a discipline with a purpose: readers can see what was found before being told what it means, and can form their own judgement. Methods written in the past tense and passive or impersonal style remain conventional in many fields, but clarity outranks convention; a sentence that hides who did what, when that matters for replication, is worse than a direct one. Each section should be writable from the project record — protocol, logbook, data files — rather than from memory. If a method detail cannot be recovered at writing time, that is evidence the record-keeping of Topic 6 needs strengthening in the next project.

Length is a budget. A 3000-word report might allocate roughly 400 words to introduction and background, 600 to methods, 700 to results, 900 to discussion, 200 to conclusions, and 200 to the abstract, with figures and tables carrying dense information efficiently. Writing to a budget forces the essential skill of selection: every paragraph must earn its place by advancing the argument. Material that does not serve the question, however interesting, belongs in an appendix or in the next project.

## Figures and tables

A figure should make one point clearly. Axes carry quantities and units; data points show uncertainty bars; fitted curves are distinguished from data; captions state what is plotted, under what conditions, and what the reader should notice, so the figure is interpretable without hunting through the text. Consistent symbols and scales across related figures allow comparison. Colour must survive printing in greyscale and remain distinguishable for colour-blind readers; shape and line style can carry the same distinctions redundantly.

Tables suit exact values: fitted parameters with uncertainties, condition settings, calibration results. Numbers in a table share consistent decimal places aligned to their uncertainties, as Topic 6 required: 9.82 ± 0.02, not 9.8200 ± 0.02. A table that duplicates a figure exactly wastes space; figures show patterns, tables give values for reuse. Both are numbered and referred to in the text, and every figure and table mentioned must exist, with the numbering checked in the final pass — a small thing that signals care to every reviewer.

Graphs must not mislead. Truncated axes, dual axes with arbitrary scaling, and smoothed curves through noisy points without disclosure all distort. The ethical rule is simple: a reader glancing at the figure should form approximately the same impression as a reader studying the numbers. Where a logarithmic or transformed axis is used, it is labelled as such, for the reasons Topic 7 discussed.

## Claims, citations, and reproducibility

Every claim in the report sits on a ladder of strength: observation, consistency, support, demonstration. The wording must match the rung the evidence reaches, as Topic 7 argued. "The period increased with length" is observation. "The data are consistent with T ∝ √L within 2 percent" is a tested claim. "This proves the theory" is almost never available from one project and should be replaced by the precise statement of what was ruled out or bounded.

Citations give credit and allow verification. Each borrowed value, method, or idea is attributed to its source at the point of use, and the reference list gives full details. Quoting a number without its uncertainty or conditions, criticised in Topic 2, is a citation failure even when the source is named. Direct quotation is rare in scientific writing; paraphrase with attribution is the norm, and paraphrase must preserve meaning, including caveats.

Reproducibility is the report's contract with the future. Data files, analysis scripts, and protocol versions are archived and identified so that the analysis can be rerun. Software versions matter when results depend on them. A reproducibility checklist — raw data location, processed data, code, parameters, random seeds for simulations — takes minutes to write during the project and is nearly impossible to reconstruct afterwards. For simulation work, the seed and step-size convergence evidence of Topic 4 belong in this record.

## Presenting: talks and posters

An oral presentation is a different medium from a report, not a reading of it. Spoken delivery runs at roughly 120 to 140 words per minute, so a 10-minute talk carries about 1300 words of speech: far less than a full report. The talk therefore selects one storyline — question, approach, key result, meaning — and supports it with a small number of legible slides, perhaps eight to ten, each making one point with large type and a single figure. Slides are visual aids, not documents; a slide dense with text competes with the speaker and loses.

Structure the talk as the report in miniature: why the question matters, what was done, what was found, what it means, what remains. Rehearse aloud with a timer, because silent rehearsal underestimates duration and hides sentences that cannot be spoken. Questions afterwards are part of the scientific process, not an examination ambush: listening fully, answering the question asked, and saying "that was not tested; here is how it could be" when appropriate are marks of a researcher who understands the boundaries of the evidence.

A poster compresses the same storyline into a single visual field read at a distance. Title and key result must be graspable in seconds; figures dominate; text is rationed to short blocks. The poster session's real product is conversation, so the poster is an invitation to discuss, with the author ready to explain methods and limitations in depth. In all formats, the same virtues apply: precise question, honest uncertainties, visible limitations, and claims matched to evidence.

Peer review, formal or informal, closes the loop. Criticism of a draft — unclear methods, overclaimed conclusions, missing controls — is the system working. Responding point by point, revising where the criticism is right and rebutting with evidence where it is not, improves both the report and the researcher. The final report should be the version that survives its toughest fair reader, because that reader is the one whose trust the work needs.

> **Misconception:** Writing is a final cosmetic stage that merely describes completed science. In practice, drafting exposes missing controls, undefined variables, and conclusions the data cannot carry, while there may still be time to address them. A second error is treating the abstract as an introduction; it is a complete miniature of the work, results included. A third is believing presentation slides should contain the full argument as insurance. Dense slides undermine delivery, and the detailed argument belongs in the report and in answers to questions.

## Worked examples

**Example 1 — Abstract with numbers.** Weak: "Pendulum periods were measured and the results agreed well with theory." Strong: "Periods of a simple pendulum were measured for lengths from 0.30 m to 0.90 m at release angles below 10 degrees. A fit of T² against L gave g = 9.78 ± 0.06 m/s², consistent with the standard value within one standard uncertainty. Residuals showed no structure, bounding amplitude and timing systematics below 1 percent." The strong version states range, method, result with uncertainty, and verdict in three sentences.

**Example 2 — Talk budget.** A 12-minute talk at 130 words per minute allows about 1560 spoken words. Allocating 2 minutes to motivation and question, 3 to methods, 4 to results, 2 to interpretation, and 1 to conclusions gives a structure that can be rehearsed against the clock. Ten slides over 12 minutes average 72 seconds per slide, a comfortable pace; twenty slides would force 36 seconds each and fragment the storyline.

**Example 3 — Claim calibration.** Data give an effect of 0.06 ± 0.10 units where 0.50 was claimed. Overclaim: "The claimed effect does not exist." Calibrated: "No effect was detected; effects larger than about 0.26 units are excluded at roughly 95 percent confidence, which rules out the claimed 0.50 units while leaving smaller effects possible." The calibrated version is longer and is the one a careful reader can trust and reuse.

## Exercises

1. Draft a title for a project measuring how cooling rate depends on container insulation, naming system and variable.
2. A report is budgeted at 2400 words. Using the proportions in the text, estimate words for methods and for discussion.
3. A figure shows bars for two conditions, 9.8 and 10.0 units, with the axis starting at 9.5. Explain the visual distortion and the fix.
4. Rewrite the overclaim "This experiment proves friction is proportional to load" as a calibrated claim, inventing plausible numbers.
5. A 15-minute talk is planned at 130 words per minute with 18 slides. Compute spoken words and average seconds per slide; comment.
6. List four items for a reproducibility checklist for a simulation-based project.

### Solutions

1. Example: "Effect of container insulation on the cooling rate of water between 80 °C and 40 °C." System, variable, and range are visible in the title.
2. Methods proportion is 600/3000 = 20 percent, giving about 480 words. Discussion is 900/3000 = 30 percent, giving about 720 words. Budgets are planning guides, adjusted when a section genuinely needs more.
3. Starting the axis at 9.5 makes bar lengths proportional to 0.3 and 0.5 rather than 9.8 and 10.0, visually suggesting a roughly 67 percent difference instead of about 2 percent. Fix by starting the axis at zero for bar charts, or using points with uncertainty bars if the small difference is the subject.
4. Example: "Over loads from 2 N to 10 N, friction force was proportional to normal load with ratio 0.32 ± 0.02 and no detectable curvature, consistent with the standard model within the 6 percent precision achieved." Range, value, uncertainty, and precision bound the claim.
5. Spoken words ≈ 15 × 130 = 1950. Seconds per slide = 900/18 = 50 seconds. That is feasible but brisk; reducing to about 12 slides, at 75 seconds each, would give the storyline more room.
6. Examples: raw data or simulation inputs archived; analysis code with version; parameter values and their sources; random seed; step size and convergence evidence; software versions. Any four that would let another researcher rerun the work.

## Essay prompts

1. "Writing is where gaps in reasoning become visible." Discuss how drafting a report functions as a quality-control step for the research itself.
2. Compare the report, the talk, and the poster as scientific communication: what does each format select, omit, and make possible?
