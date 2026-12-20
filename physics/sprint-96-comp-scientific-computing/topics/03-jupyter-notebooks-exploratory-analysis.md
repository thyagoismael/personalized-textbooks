# Topic 3 — Jupyter Notebooks and Exploratory Analysis

Exploration and production are different modes of work. Exploration asks: what does this data look like, which model might fit, where is the anomaly? It is iterative, visual, and full of dead ends. Production asks: run this exact procedure on this exact input and produce this exact output, reliably, again. The Jupyter notebook — a document of cells, each holding code, text, or output, executed by a persistent kernel process — is built for exploration. Used well, it is a superb instrument. Used carelessly, it produces results that no one, including its author a month later, can reproduce. This topic is about the difference.

## Anatomy of a notebook

A notebook file (`.ipynb`) is JSON text containing cells. **Code cells** hold Python; **Markdown cells** hold formatted text, including mathematics; outputs — numbers, tables, figures — are stored inside the file alongside the code that produced them. A **kernel** is the separate Python process that executes cells and holds state: variables defined in one cell persist for later cells. The interface (in a browser or an editor) is only a front end; the kernel does the work and remembers.

That persistent state is both the power and the hazard. A variable can be defined, used, redefined, and used again, and the notebook displays cells in document order while execution may have happened in any order. Each code cell shows an execution count, `In [7]`, recording when it last ran. A notebook whose counts read 1, 2, 3, … in order was run cleanly top to bottom. Counts like 1, 5, 2, 9 reveal a history of jumping around — and raise the question whether the displayed outputs correspond to the displayed code at all.

## The hidden-state problem

Consider a notebook where cell 3 defines `g = 9.81`, cell 5 computes a period using g, and later cell 3 is edited to `g = 3.71` for a Mars calculation but only cell 5 is re-run — or the reverse, cell 3 re-run and cell 5 not. The document now shows code and output that do not belong together. Worse, a variable may exist in the kernel from a cell that was later deleted: the notebook runs fine in the current session and fails, or silently differs, on a fresh restart. This is **hidden state**: the true program is the history of executions, not the document on screen.

The discipline that defeats hidden state is simple and non-negotiable: before trusting or sharing a notebook, restart the kernel and run all cells from top to bottom, in order, without intervention. If it completes and reproduces the outputs, the document is the program. If it fails or changes, hidden state was load-bearing and the notebook was a record of a session, not a reproducible analysis. Many tools automate exactly this check by executing the notebook fresh and comparing outputs.

## Notebooks as lab notebooks

The analogy to a paper lab notebook is instructive if taken seriously. A good notebook interleaves Markdown narrative — the question, the method, the interpretation — with code and figures, so a reader can follow the reasoning, not just the arithmetic. Parameters appear once, near the top, named with units. Figures have labelled axes with units, because an unlabelled plot saved into a notebook is exactly as useless as one taped into a paper notebook without annotation. Dead ends that taught something can stay, marked as such; confusion that taught nothing should be deleted before sharing.

Outputs stored in the file deserve thought. A figure of 400 KB stored as base64 text inflates by a factor of 4/3, to about 533 KB; twenty such figures make a notebook over 10 MB, unwieldy to share and to version-control (Topic 4). Common practice is to clear outputs before committing a notebook to version control, keeping the code and narrative as the record, and regenerating outputs by running. The counter-consideration is archival: a notebook with outputs frozen is evidence of what was seen. The choice should be deliberate and consistent within a project, not accidental per file.

## From notebook to script

Exploration ends when the procedure stabilises: the same analysis must run on new data, or run unattended, or be tested automatically. That is the moment to move code out of the notebook into modules and scripts (Topics 1 and 6), leaving the notebook as a thin presentation layer that imports trusted functions and displays results. Functions defined inside notebooks cannot be imported by other code or unit-tested conveniently; functions in a `.py` module can. A useful rule of thumb: if a cell's code would be painful to rewrite, it belongs in a module; the notebook keeps the narrative, the parameter choices, and the figures.

Parameterised execution bridges the two modes. Tools exist to execute a notebook with injected parameter values — a different data file, a different threshold — producing a fresh executed copy each time. A notebook designed for this, with parameters isolated in one clearly marked cell, becomes a report generator: same analysis, new data, no manual editing, and the executed copy records exactly what was run.

## Plotting as measurement

Most notebook output is figures, and a figure is a measurement instrument: it can reveal structure or manufacture it. Axis ranges chosen carelessly exaggerate or hide variation; a logarithmic scale is honest for quantities spanning decades and misleading for quantities near zero; plotting points without uncertainty bars invites over-interpretation of scatter. The quantitative habit transfers: a random walk of 10,000 steps of size 1 has expected displacement scale √10000 = 100, so a plotted walk wandering to ±250 is unremarkable, while one reaching ±1000 demands explanation. Knowing the expected scale before plotting turns a picture into a test.

$$ σ(walk) = step × √N,    σ(counts) = √μ $$


Saving figures from notebooks should be programmatic — code writes the figure file with its parameters in the filename or metadata — never a screenshot. A screenshot cannot be regenerated when data change; a saved figure with generating code can.

> **Misconception:** A notebook that displays a result proves the result follows from the displayed code. It proves only that some execution history produced that output once. Without a restart-and-run-all check, edited cells, deleted definitions, and out-of-order execution make the document an unreliable witness. The fix costs one restart; skipping it has cost research groups months of chasing results that existed only in a kernel's memory.

## Worked examples

**Example 1 — Diagnosing execution counts.** A notebook shows counts 1, 2, 7, 4, 8 down the page. Cell 3 ran after cell 4, and cells 5–6 of the history are missing (deleted or elsewhere). Conclusion: outputs cannot be trusted as a top-to-bottom product. Restart and run all; if cell 3 now fails because it used a variable defined in cell 4, the dependency was real but backwards, and the cells must be reordered so the document order matches the logical order.

**Example 2 — Notebook file size.** A notebook contains 20 figures, each a 400 KB image. Stored as base64, each becomes about 533 KB, totalling roughly 10.7 MB before code and text. Clearing outputs reduces the file to the code and narrative, perhaps 50 KB. For version control, the difference is between a repository that grows by megabytes per commit and one that stays lean; outputs can be regenerated by executing, which is also the reproducibility check.

**Example 3 — Expected scatter before plotting.** A detector records counts with mean 400 per interval. For Poisson counting, the standard deviation is √400 = 20, so values mostly fall within 400 ± 40. A notebook plot showing intervals ranging from 300 to 500 is not showing ordinary counting noise; something varies — gain drift, a changing source, a bug in the counting code. Stating the expected scatter in the Markdown cell above the plot makes the figure a test rather than a Rorschach image.

## Exercises

1. A notebook's cells show execution counts 1, 2, 3, 3, 5. What is suspicious, and what single action resolves the doubt?
2. A variable `threshold` is defined in cell 2 as 0.5, used in cell 6, then cell 2 is edited to 0.7 and only cell 2 is re-run. The notebook is saved and shared. What does a reader who runs it fresh obtain, and what did the author last see?
3. A figure file is 750 KB. Stored in a notebook as base64, roughly how large is its contribution? A notebook with 12 such figures?
4. A random walk simulation with step size 2 and 2,500 steps is plotted; the endpoint is at displacement 180. Expected scale? Is the result surprising?
5. State two criteria for moving code from a notebook into a module, and one thing that should stay in the notebook.
6. Why is clearing outputs before version control common practice, and what is lost by doing so? How can the loss be mitigated?

### Solutions

1. Two cells share count 3, impossible in a single clean run — the kernel was restarted or cells were copied between sessions. Restart the kernel and run all cells in order; only then do counts and outputs certify the document.
2. The fresh run uses threshold 0.7 throughout, so cell 6 produces the 0.7 result. The author last saw cell 6's output computed with 0.5, displayed next to code that now says 0.7. The saved notebook misrepresents its own computation until re-run cleanly.
3. Base64 inflates by 4/3: about 1,000 KB, roughly 1 MB. Twelve figures contribute about 12 MB.
4. Expected displacement scale is step × √N = 2 × √2500 = 2 × 50 = 100. An endpoint at 180 is 1.8 times the scale — within normal fluctuation for a single walk (the distribution has standard deviation 100), not surprising.
5. Criteria: the code is reused by other analyses or must run unattended; it needs automated tests; it is long or intricate enough that rewriting would be painful. Staying in the notebook: narrative, parameter choices for this dataset, and figure presentation.
6. Outputs bloat the file and create noisy, unreadable differences between versions, since binary figure data change wholesale. Lost: the frozen evidence of what was seen. Mitigation: regenerate by executing (which doubles as a reproducibility check), and archive an executed copy separately when a result is reported.

## Essay prompts

1. The notebook is compared to a lab notebook. Where does the analogy hold, where does the digital version exceed paper, and where does it fall short — particularly regarding hidden state and the reliability of the record?
2. Exploration and production impose opposite requirements on code. Discuss how a project should move work between notebook and script over its life, and what goes wrong when either mode is used for the other's job.
