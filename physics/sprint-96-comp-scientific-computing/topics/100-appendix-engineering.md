# Appendix — Scientific Computing in Engineering

Curiosity reading, not evaluated. One subsection per topic.

## A.1 Python as engineering glue

Instrument control, data pipelines, and test automation in engineering run heavily on Python orchestrating compiled libraries and hardware interfaces. The pattern of Topic 1 — physics in functions, units in names, loud errors — is what separates a control script that fails safely from one that drives equipment with a silently wrong parameter.

## A.2 Arrays at scale

Weather forecasting, computational fluid dynamics, and finite-element analysis are array computations at 10⁹–10¹² element scale, distributed across thousands of processors. The memory arithmetic of Topic 2 — bytes per element times element count — decides feasibility before any code runs, and condition numbers decide whether the linear algebra at the core can be trusted.

## A.3 Notebooks in industry

Exploratory notebooks are standard in data-driven engineering: failure analysis, sensor diagnostics, model prototyping. Mature organisations enforce the restart-and-run-all check automatically in their pipelines, converting notebooks from session records into verified documents before results inform decisions.

## A.4 Version control beyond code

Git's content-addressed history now versions engineering artefacts far beyond source code: configuration for deployed systems, infrastructure definitions, documentation, and design parameters. The commit hash as exact identifier serves the same audit role wherever a configuration must be stated precisely.

## A.5 Review and safety

In safety-critical engineering, independent code review is a regulatory requirement, not a courtesy: avionics and medical-device standards mandate traceability from requirement to code to test. The small-diff, second-reader discipline of Topic 5 is the everyday form of that principle.

## A.6 Environments and deployment

Containers and lock files are how engineering software ships: the tested environment is the deployed environment, bit for bit. Dependency drift — a library update changing behaviour in production — is a recognised failure class, and pinned, recorded environments are the standard defence.

## A.7 Testing as certification

Verification and validation, distinguished in Topic 7, are formal stages in engineering sign-off: verification against specification and known solutions, validation against physical test data. Convergence studies and conservation checks are routine evidence in simulation reports submitted for certification.

## A.8 Provenance and accountability

When a computed result informs a structure, a device, or a policy, provenance becomes accountability: which data, which code version, which parameters, whose review. Automated provenance records, checksums, and archived releases are how engineering organisations answer those questions years later, under scrutiny.

## Closing note

Scientific computing began as a convenience and became infrastructure: the result and its reproducibility record are now a single artefact. Building both, deliberately, is the engineering standard this sprint describes.
