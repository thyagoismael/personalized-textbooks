# Personalized Textbooks

Self-study courses built sprint by sprint. Each course is a knowledge
graph (DAG) of ~2-week nodes; each node is one sprint with Markdown
topic sources and one print-ready PDF (English, A4, black-and-white,
two columns).

## Courses

0. **Physics** (`physics/`, PHYS-001…PHYS-100) — complete: 100 sprints,
   from algebra and calculus through quantum mechanics, relativity,
   statistical mechanics, and capstone topics. Each sprint has eight
   topics with exercises and solutions, an evaluation, a practical
   project, and an engineering appendix. PDFs in `physics/pdfs/`.
1. **Critical Thinking and Argumentation** (`critical-thinking/`) —
   queued. No numeric calculations; formal logic included.
2. **Neuroscience** (`neuroscience/`) — queued.
3. **Psychology** (`psychology/`) — queued.
4. **Photovoltaic Technology and Power Systems** (`photovoltaic/`) —
   25-node graph; sprint PDFs in preparation. Shared nodes reference
   existing physics sprints instead of duplicating them.

## Structure

```text
physics/
  graph.json                  the 100-node knowledge graph (DAG)
  sprint-NN-<node>/topics/    Markdown sources, one file per topic
  pdfs/                       the sprint PDFs, PHYS-001 ... PHYS-100
tools/                        the PDF builder (see tools/BUILDING.md)
```

An A3 poster of the physics graph, with a checkbox on every node for
tracking progress on a wall, is at
`physics/physics-knowledge-graph-poster-A3-portrait.pdf`.

## How to use

Follow the graph order: each node assumes its prerequisites. Read a
sprint, work the topic exercises, then sit the end-of-sprint evaluation
closed-book. The practical project is optional; the engineering
appendix is curiosity reading. Mark each completed node on the poster.

Course queue and design: `COURSES.md`.

Generated texts are public-safe: sensitive topics are treated
generically, with no references to any individual's personal
behaviour, history, psychology, or circumstances. Private adaptation
material is deliberately not in this repository.

## License

No license has been chosen yet. All rights reserved — please ask
before reusing or redistributing the material.
