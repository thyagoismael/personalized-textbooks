# Course queue

Courses are built in this order, each only after the previous one is
complete:

0. **Physics** — complete. 100-node DAG, PHYS-001…PHYS-100.
1. **Critical Thinking and Argumentation** — labels `CT-001`, `CT-002`, …
2. **Neuroscience** — labels `NEURO-001`, `NEURO-002`, …
3. **Psychology** — labels `PSY-001`, `PSY-002`, …
4. **Photovoltaic Technology and Power Systems** — labels `PV-001`, …
   25-node DAG; shared nodes reference existing physics sprints.

## Course design

- **DAG first.** Each course starts with a full knowledge graph
  (`<course>/graph.json`): id, title, category, description, topics
  covered, prerequisites, estimated weeks ≈ 2. Prerequisites are real
  dependencies. The graph is validated (acyclic, all prerequisite ids
  exist) before building.
- **Sprints.** One graph node = one sprint = one PDF: English, A4,
  black-and-white, two columns, body 10pt, titles 12pt, a UUID and
  label on the cover, header/footer, and evaluation title, and a QR
  code encoding exactly the UUID on the cover and at the evaluation.
  Markdown sources live in `sprint-*/topics/`; PDFs in `<course>/pdfs/`.
- **Structure per sprint:** topics with exercises and solutions, an
  evaluation, one practical project, and an applications appendix.
- **Writing rule.** Generated texts are public-safe and
  non-incriminating: sensitive topics are discussed generically only,
  with no references to any individual's personal behaviour, history,
  psychology, or circumstances. Private adaptation material, grading
  notes, and answers are never published.

## Critical Thinking and Argumentation

Goal: think and argue independently. Zero starting knowledge assumed.
No numeric calculation exercises, but formal logic is included:
propositions and connectives, truth tables, validity vs. soundness,
natural deduction, predicate logic, translation between ordinary
language and symbols, and common formal fallacies. Exercises are
argument work: reconstructing arguments charitably, formalizing and
testing validity, spotting fallacies, evidence quality, base rates and
Bayesian reasoning conceptually, causal reasoning, and definitions.

## Neuroscience

Mechanistic understanding of the brain and mind as a material system:
neurons and circuits, systems, cognition and consciousness as emergent
phenomena, then intervention literacy — plasticity, learning,
pharmacology, stimulation, prosthetics/BCI — with evidence strength
and risks. Conceptual and mechanistic; exercises are explanation,
prediction, and claim evaluation. Mechanisms, evidence, and risks
only: no DIY protocols and no personalized medical advice.

## Psychology

How minds behave, how we know it, and which levers actually change
behaviour: learning and habit formation, environment design, cognitive
biases as mechanism failures, motivation, social influence, and
interventions evaluated by evidence. Heavy emphasis on method:
experiments, replication, effect sizes, correlation vs. causation.
Exercises evaluate studies and claims and design fair tests. Material
is about humans in general; no diagnosing anyone.
