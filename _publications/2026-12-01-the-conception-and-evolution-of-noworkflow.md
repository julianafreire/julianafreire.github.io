---
title: "The Conception and Evolution of noWorkflow"
collection: "publications"
generated_by: "scripts/generate_publications.py"
permalink: "/publication/2026-12-01-the-conception-and-evolution-of-noworkflow"
date: "2026-12-01"
year: 2026
authors: "João Felipe Pimentel, Arthur Paiva, João Pedro Lopez, Eduardo Jandre, Ruslan Marzo, Bruno Gonçalves, Matheus Lobo, Felipe Coutinho, Juliana Freire, Leonardo Murta, and Vanessa Braganholo"
venue: "Information Systems"
citation: "João Felipe Pimentel, Arthur Paiva, João Pedro Lopez, Eduardo Jandre, Ruslan Marzo, Bruno Gonçalves, Matheus Lobo, Felipe Coutinho, Juliana Freire, Leonardo Murta, and Vanessa Braganholo \"The Conception and Evolution of noWorkflow.\" Information Systems 2026"
bibtex_key: "pimentel_conception_2026"
featured: true
is_new: true
excerpt: "Provenance, the history of how data and results were produced, is essential for understanding, reproducing, and auditing scientific experiments. Workflow management systems capture provenance naturally, but many scientists implement their experiments as scripts, trading provenance benefits for flexibility. Scripts blur the boundary between activities and data, have control flow and cycles that obscure data dependencies, and run in uncontrolled environments. Annotation-based approaches demand user effort and become stale as code evolves, while automatic capture may introduce false positives or negatives. We present noWorkflow 2, a tool supporting the entire provenance lifecycle of Python scripts (collection, management, and analysis) without changes to user code. noWorkflow transparently captures fine- and coarse-grained provenance with configurable depth, links execution and deployment provenance to the script definitions, and records the history of trials with restore capabilities. It also records the external programs a script invokes, such as R scripts and binaries, exposing changes in non-Python code. Captured provenance is exposed through command-line and web interfaces, SQL, Prolog, and pattern-matching queries, and visualizations. We evaluate noWorkflow 2 in three ways. First, we translate the First Provenance Challenge questions to scripts and show that it answers six of the eight we adapted, the other two requiring annotations on individual files and outputs. Second, we show that it requires less user effort than MLflow and manual PROV instrumentation. Third, we measure execution-time and storage overhead on real-world Python scripts, showing that it is acceptable in most cases and that tuning depth and granularity of capture reduces it further."
paperurl: "https://doi.org/10.1016/j.is.2026.102830"
image: "/images/papers/noworkflow-2026.png"
githuburl: "https://github.com/gems-uff/noworkflow"
themes: ["provenance"]
---

[View publication](https://doi.org/10.1016/j.is.2026.102830) · [GitHub](https://github.com/gems-uff/noworkflow)
