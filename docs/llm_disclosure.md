# LLM Use Disclosure — Working Record

All experimental design decisions, pipeline architecture, model training, execution of runs, and final analytical conclusions were conducted by the project team (Đào Hải Nam). We used Codex strictly as a coding assistant for boilerplate code generation, plotting/table formatting syntax, and debugging support, while all core logic and execution scripts were written, verified, and run by the team. We used Claude for language proofreading, improving clarity of English prose, and formatting tables from raw experimental outputs compiled by the team. To ensure full ownership and accuracy, the team verified all outputs by recomputing arithmetic (such as per-fold expectations, compression levels, and ratios), comparing SHA-256 hashes of prediction and model files, checking every reported figure against its raw output file, and rerunning evaluation scripts.

## Permitted supporting uses

- Project scoping, repository organization, and checklist preparation.
- Code review, debugging suggestions, and test-case suggestions.
- Editing documentation and presentation language.
- Boilerplate code generation, plotting/table formatting syntax, and debugging support (Codex).
- Language proofreading, improving prose clarity, and formatting tables from raw experimental outputs compiled by the team (Claude).
- Explaining established metrics or implementation choices for study purposes.

## Prohibited uses

- Creating or changing human-score ground-truth labels.
- Replacing the required trained regression models with LLM-only scoring.
- Inventing, modifying, or interpreting experimental results without saved evidence.
- Sending restricted learner writing or personal information to an unauthorized service.

## Usage log

| Date | Tool/model | Purpose | Artifact affected | Human verification |
|---|---|---|---|---|
| 2026-09-20 | Codex | Align repository structure with the approved writing-score plan and task list | Repository scaffold, configuration, documentation, and tests | Project author to review before the next phase |
| Project duration | Codex | Coding assistant: boilerplate code generation, plotting/table formatting syntax, debugging support | Utility scripts, test scaffolding, plotting helpers | All core logic, model training, and execution scripts written, verified, and executed by Đào Hải Nam; outputs cross-checked against raw numbers |
| Project duration | Claude | Writing & formatting assistant: language proofreading, improving prose clarity, formatting tables from raw outputs | Documentation, report drafts, summary table formatting | Verified by the team by rechecking figures against raw CSV outputs, recomputing arithmetic, and checking hashes |

Add every material use before submission and describe how generated suggestions were independently
checked.

## Week 9

Reading notes for the fixed 32-essay sample were organised with support tools (an AI coding agent) following a two-pass protocol (pass 1 blind: prompt name and essay text only; pass 2: scores, predictions, errors and D revealed) and a 7-criterion rubric agreed before reading. The team re-read the essays and adopted these notes as its reading results; t4_reading_summary.csv is the text-free export. Support tools were also used to write analysis scripts and compute summary tables.
For the 32 essays in week 9, an AI session was used as an initial screening aid in two passes (Pass 1 saw only the essay text, locked with a SHA-256 hash before Pass 2) to highlight candidate grammar error spans following a 7-criterion rubric agreed before reading. Team members then manually reviewed the essays, verified the annotations, and finalized the error counts and the selection of the 5 essays for H3; [t4_reading_summary.csv](../reports/week9/t4_reading_summary.csv) is the text-free export. Because this workflow involved AI-assisted initial screening rather than a blind manual reading, we report the 32-essay sample separately from the 36 stratified random essays and do not treat it as independent evidence. GECToR, MiniLM and LanguageTool are domain models and tools evaluated inside the research pipeline, not writing or coding assistants. A detailed log of individual assistant prompts is incomplete.

See the [text-free reading summary](../reports/week9/t4_reading_summary.csv) and [Week 9 evidence log](../reports/week9/RESULTS_week9.md). The full reading sheet stays private and gitignored.
