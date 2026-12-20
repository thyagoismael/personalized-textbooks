# Topic 8 — Reproducible Research and Provenance

A scientific result is a claim that others can check. When the claim rests on computation, checking requires more than the final number: it requires the data, the code, the parameters, the environment, and the chain of transformations connecting them. **Reproducibility** is the property that an independent person, given those materials, obtains the same result. This closing topic assembles the sprint's tools — scripts, arrays, notebooks, version control, environments, tests — into a single standard of practice, and examines the degrees of reproducibility, the recording of provenance, and the honest limits of the enterprise.

## A spectrum, not a switch

Reproducibility comes in grades. At the weakest, the same author re-runs the same code on the same machine and gets the same number: repeatability. Stronger: another person, given the code and data, reproduces the result on a different machine. Stronger still: an independent team reimplements the method from its description and reaches the same conclusion — replication, which tests the method rather than the code. Each grade catches errors the previous cannot. Repeatability catches lost files and hidden state. Portability catches environment dependence and undocumented steps. Replication catches conceptual errors shared by code and author alike.

Bitwise identity is usually the wrong target. Floating-point arithmetic varies in last bits across hardware and library versions (Topic 6), parallel summation order varies run to run, and Monte Carlo results depend on seeds. The meaningful standard is agreement to the precision the conclusion requires: if a result is quoted as 2.006 ± 0.001, reproduction means landing within that uncertainty by a defensible route, not matching the fifteenth digit. Stating the required precision is part of stating the result.

## Provenance: the chain from input to figure

**Provenance** is the recorded lineage of a result: which raw data, identified by checksum; which code, identified by commit hash; which parameters and configuration; which environment, identified by lock file; which random seeds; when and by what command the output was generated. A SHA-256 checksum, printed as 64 hexadecimal characters, fingerprints a data file so that any alteration, corruption, or substitution is detectable — the same content-addressing principle as Git's commit hashes (Topic 4), applied to data.

The practical implementation is automation. A script that writes its outputs together with a metadata record — commit hash, parameter values, library versions, seed, input checksums, timestamp — cannot forget, cannot mistype, and cannot be separated from the result it describes. Provenance recorded by hand in a separate document drifts from reality within weeks; provenance emitted by the generating code is correct by construction. Figures deserve the same treatment: the generating script, its inputs, and its parameters are the figure's provenance, and a figure whose generating code is lost is an anecdote with axes.

## Data management

Data divides by regenerability. Raw data — detector output, observational records, simulation inputs from external sources — cannot be regenerated and must be archived immutably, with checksums, in at least two locations. Derived data can be regenerated from raw data plus code, and is kept or discarded by cost of regeneration. The metadata describing data — units, calibration, collection conditions, column definitions — is as important as the numbers: a file of unitless floats without provenance is not data, it is numerology.
Versioning applies to data as well as code, but large data does not belong in Git (Topic 4). The pattern is to version the *reference*: the repository records the dataset's identifier, version, and checksum, while the data itself lives in an archive designed for it. A changed dataset then appears in history as a changed reference, visible and reviewable, without bloating the repository.

## Randomness, seeds, and statistical honesty

Every stochastic element — Monte Carlo sampling, randomised algorithms, shuffled train-test splits, bootstrap resampling — must be seeded and the seed recorded, so the exact sequence can be regenerated (Topic 2). But a seed is not a statistical argument. A Monte Carlo result carries sampling error scaling as 1/√N; estimating π from 10⁶ points has standard error about 0.0016, and reproducing the run with the same seed reproduces the same deviation from π, not the truth. Reproducibility guarantees the computation can be repeated; the uncertainty analysis guarantees the conclusion drawn from it is warranted.

$$ σ(Monte Carlo) ∝ 1/√N $$
 Both are required, and neither substitutes for the other.

Seed selection itself can be abused, innocently or otherwise: trying seeds until a result looks favourable is a form of multiple testing. Decide seed and sample size on principled grounds; prefer larger N over luckier seeds.

## Sharing and archiving

Work is shared at several levels: code in a version-controlled repository with a README and licence stating terms of reuse; data in an archive with a persistent identifier; the exact software release behind a publication archived with its own identifier, so the citation points at immutable bits rather than a moving branch. Containers — packaged environments bundling code with its operating-system-level dependencies — offer the strongest portability: the same image runs the same way years later, at the cost of size and of hiding the environment's contents behind another layer that itself needs provenance.
Documentation completes the package: what the code does, how to install and run it, what the inputs and outputs mean, and what its limitations are. Undocumented code is unreproducible code with extra steps, because the next person cannot distinguish intended behaviour from accident.

## The cost-benefit reality

Reproducible practice costs time: structuring projects, writing tests, recording provenance, maintaining environments. The return is also concrete: bugs found by tests instead of by referees, results regenerated in minutes instead of reconstructed in weeks, collaborators onboarded by a README instead of by interrogation, and the author's own future self — the most frequent and least forgiving reuser — able to resume work after a year away. Matching rigour to stakes is judgement, erring toward recording more.

> **Misconception:** Reproducibility is a bureaucratic burden imposed for other people's benefit, separable from doing the science. In practice the first beneficiary is the author: most reproduction attempts are by the original researcher, weeks or months later, trying to extend, debug, or defend earlier work. The tools of this sprint — version control, tests, recorded environments, seeded randomness — are what stand between that future self and an unrecoverable tangle. Reproducibility is not paperwork about the work; it is part of the work, in the same way that recording experimental conditions is part of an experiment.

## Worked examples

**Example 1 — Provenance record for a figure.** A script generating a decay-curve figure writes, alongside the image, a metadata file: code commit `9f3ac21`, input data checksum (64 hex characters), parameters (initial value 1.0, rate 0.5 /s, tolerances rtol 1e-9), library versions, seed if any, and the command used. Months later, a discrepancy with a new run is diagnosed by diffing metadata files: the rate parameter differs. Without the record, the same diagnosis requires archaeology; with it, seconds.

**Example 2 — Seed versus sample size.** A Monte Carlo estimate with N = 10⁴ has standard error 0.02. Re-running with the recorded seed reproduces the estimate exactly, including its error. Reducing the error to 0.002 requires N = 10⁶, a hundredfold increase, because error scales as 1/√N. Reproducibility (same seed, same number) and accuracy (enough samples, small error) are independent axes; a result needs both, and reporting one as if it were the other is a category error.

**Example 3 — Grades of reproduction.** A result is re-run by its author: same number (repeatability). A colleague clones the repository, builds the environment from the lock file, runs the documented command on a different operating system: agreement to 10⁻⁹ relative, differing in last bits from hardware variation (portability). An independent group implements the published method from scratch and obtains the same physical conclusion within uncertainties (replication). Each grade rules out a class of error the previous could not: hidden state, environment dependence, and conceptual mistake respectively.

## Exercises

1. Classify each scenario by grade — repeatability, portability, replication — and state what error class it can detect: (a) author re-runs script, same output; (b) independent team reimplements method, same conclusion; (c) colleague runs the repository on a different machine, same result.
2. A result is quoted as 9.81 ± 0.02 m/s². A reproduction obtains 9.795 m/s² by a documented route. Is the result reproduced? What if the reproduction obtains 9.81 exactly but by an undocumented route with unrecorded parameters?
3. List the minimum provenance record for a Monte Carlo figure, item by item, and justify each item by the failure it prevents.
4. Why is a checksum a stronger identifier for a data file than its filename and modification date? What does a matching checksum guarantee, and what does it not guarantee?
5. A researcher tries 20 seeds for a Monte Carlo test and reports the seed giving the most significant result. Analyse the statistical problem and propose the honest procedure.
6. Derived data of 50 GB can be regenerated in 10 minutes of computation from archived raw data and versioned code. Argue for or against archiving the derived data itself, considering cost, risk, and provenance.

### Solutions

1. (a) Repeatability: detects lost files, hidden state, unrecorded manual steps. (c) Portability: detects environment dependence, absolute paths, undocumented dependencies. (b) Replication: detects conceptual and implementation errors shared by the original code and author.
2. Yes: 9.795 lies within the quoted uncertainty, obtained by a checkable route — reproduction to the precision the claim requires. The exact match by an undocumented route is weaker evidence: without recorded parameters it cannot be checked, extended, or trusted to be the same computation rather than a coincidence or an adjustment.
3. Code commit hash (which code), input data checksum (which data), parameter values (which settings), random seed (which random sequence), library versions or lock file (which environment), generating command and date (how and when). Each item closes a specific avenue of irreproducibility; omitting any one leaves that avenue open.
4. Filename and date are labels that can stay fixed while content changes, or change while content stays fixed. A checksum is computed from content: matching checksums guarantee the bits are identical (to cryptographic certainty), so the data are exactly what was recorded. It does not guarantee the data are correct, well-calibrated, or what the label claims — integrity, not validity.
5. Selecting the most favourable of 20 seeds inflates significance: the reported result is an extreme of 20 draws, not a typical outcome, so its nominal uncertainty understates the real one. Honest procedure: fix seed and sample size in advance on principled grounds, or run many seeds and report the distribution; increase N to reduce sampling error rather than shopping for luck.
6. Against archiving, usually: regeneration is cheap and verified, storage and curation of 50 GB are not free, and archived derived data can drift from the code that supposedly produced it. For archiving: if regeneration depends on fragile environments, or the derived data is itself an input to others' work. The deciding factors are regeneration cost and reliability versus storage cost and drift risk, with provenance recorded either way.

## Essay prompts

1. Reproducibility is presented as a spectrum from repeatability to replication. Discuss what each grade contributes to scientific confidence, and argue where the standard should sit for computational results entering the published record.
2. Provenance emitted automatically by generating code is claimed to be correct by construction. Examine the limits of that claim: what can automated provenance still miss, and what human judgements remain irreplaceable?
