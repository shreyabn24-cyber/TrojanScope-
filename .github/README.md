# TrojanScope

**A research project on auditing time-series forecasting models for hidden backdoor triggers.**

**Status:** Phase 1 - research and planning complete, development not started
# TrojanScope

## Fast, Weight-Aware Trigger Reconstruction for Poisoned Satellite Forecasting Models

> **Research question:** can model-internal evidence help guide time-series backdoor-trigger reconstruction within a constrained audit budget?

TrojanScope is a planned research prototype for auditing Darts N-HiTS time-series forecasting models associated with the European Space Agency's *Trojan Horse Hunt in Space* competition. The research will compare a clean reference model with poisoned models, investigate weight and input-sensitivity signals, and assess whether these signals can guide trigger reconstruction. The current benchmark description specifies three telemetry channels and a context length of 400; exact channel names and remaining model configuration require confirmation. **No implementation or experimental results are claimed in this README.**

| Project detail | Status |
| --- | --- |
| Category | AI/ML, AI security, backdoor analysis, time-series forecasting, satellite telemetry |
| Development | **Planned**; research and repository planning are recorded, implementation has not started |
| Team | Three-member student team; names and institution are recorded in [Team Contributions](#28-team-contributions) |
| Duration | 15-week semester; week allocations below are a planning template pending proposal confirmation |
| Competition context | ESA "Trojan Horse Hunt in Space" Kaggle competition |

There are no build or test badges because the repository does not yet have an implemented application or CI workflow.

## Table of Contents

1. [Project Header](#1-project-header)
2. [Project Overview](#2-project-overview)
3. [Problem Statement](#3-problem-statement)
4. [Need Analysis](#4-need-analysis)
5. [Project Objectives](#5-project-objectives)
6. [Research Questions and Hypotheses](#6-research-questions-and-hypotheses)
7. [Existing Approaches and Research Gaps](#7-existing-approaches-and-research-gaps)
8. [Dataset](#8-dataset)
9. [Model Architecture](#9-model-architecture)
10. [Technical Methodology](#10-technical-methodology)
11. [Mathematical Formulations](#11-mathematical-formulations)
12. [Algorithms and Techniques](#12-algorithms-and-techniques)
13. [Plan A and Plan B](#13-plan-a-and-plan-b)
14. [System Architecture](#14-system-architecture)
15. [Technology Stack](#15-technology-stack)
16. [Repository Structure](#16-repository-structure)
17. [Installation and Setup](#17-installation-and-setup)
18. [Running the Project](#18-running-the-project)
19. [Application Features](#19-application-features)
20. [API Documentation](#20-api-documentation)
21. [Database Design](#21-database-design)
22. [Evaluation Methodology](#22-evaluation-methodology)
23. [Experimental Results](#23-experimental-results)
24. [Testing](#24-testing)
25. [Security and Ethical Considerations](#25-security-and-ethical-considerations)
26. [Limitations](#26-limitations)
27. [Future Scope](#27-future-scope)
28. [Team Contributions](#28-team-contributions)
29. [Project Timeline](#29-project-timeline)
30. [References](#30-references)
31. [Acknowledgements](#31-acknowledgements)
32. [License and Citation](#32-license-and-citation)
**Can model-internal evidence help reconstruct hidden backdoor triggers with fewer model evaluations while retaining useful reconstruction quality?**

## 1. Project Header
TrojanScope is a research-oriented AI model auditing project investigating hidden backdoor-trigger reconstruction in satellite time-series forecasting models. Its proposed workflow combines clean-versus-poisoned weight analysis, input-sensitivity analysis, candidate-trigger initialisation, output-driven probing, trigger refinement, and time-budgeted evaluation. The benchmark setting is the European Space Agency's *Trojan Horse Hunt in Space* competition.

**TrojanScope** is the working project name. Its full title is **Fast, Weight-Aware Trigger Reconstruction for Poisoned Satellite Forecasting Models**. The project investigates an audit workflow; it is not a backdoor-removal system, a production service, or a claim that any model is malicious.
## Status

The central proposal is to use clean-versus-poisoned parameter analysis and input sensitivity to select or initialise candidate triggers, then apply a short reconstruction refinement. An output-driven fallback is planned if the weight-guided path does not provide sufficient benefit. Both the method and the fallback remain unimplemented.
**Research and Design Phase.** The repository contains a documentation and package scaffold. The research methods and service components described below are proposed work; this repository does not report TrojanScope experimental results or provide an operational audit service. Competition scores in this README are published reference values, not results from this project.

## 2. Project Overview
TrojanScope is an auditing and trigger-reconstruction project. It is not a backdoor-removal or model-repair system, a general-purpose malware scanner, a production satellite-monitoring service, or proof that an audited model is malicious.

### In plain language
## Contents

Forecasting software estimates what a spacecraft's sensors will report next. A poisoned model may make ordinary predictions on ordinary telemetry but behave differently when a secret pattern appears. TrojanScope is intended to help an authorised auditor search for such a pattern, while recording the evidence and the limits of the test.
1. [Overview](#overview)
2. [Problem Context](#problem-context)
3. [Research Questions and Hypotheses](#research-questions-and-hypotheses)
4. [Dataset and Benchmark](#dataset-and-benchmark)
5. [Model and Trigger Behaviour](#model-and-trigger-behaviour)
6. [Published Competition Approaches](#published-competition-approaches)
7. [Proposed Methodology](#proposed-methodology)
8. [Plan A and Plan B](#plan-a-and-plan-b)
9. [Planned Evaluation](#planned-evaluation)
10. [Proposed System Architecture](#proposed-system-architecture)
11. [Proposed Database Design](#proposed-database-design)
12. [Proposed API](#proposed-api)
13. [Technology Stack](#technology-stack)
14. [Repository Structure](#repository-structure)
15. [Validation Strategy](#validation-strategy)
16. [Security and Responsible Use](#security-and-responsible-use)
17. [Limitations](#limitations)
18. [Future Scope](#future-scope)
19. [Development Roadmap](#development-roadmap)
20. [Research Workflow](#research-workflow)
21. [Team](#team)
22. [References](#references)
23. [Acknowledgements](#acknowledgements)
24. [License](#license)

### Technical overview
## Overview

The planned study concerns multivariate time-series forecasting with Darts N-HiTS models. It will use a clean model as a reference and poisoned competition models as audit subjects, subject to competition access rules. The initial setting described in the existing project plan is three channels and a context window of 400 time steps. The proposed research combines model-weight comparisons, input-sensitivity analysis, candidate-trigger initialisation, and a time-limited reconstruction stage. Exact model files, preprocessing, target behavior, trigger shape, and configuration values are still to be verified against the project proposal and competition materials.
Satellite operations use time-series models to forecast sensor telemetry. A backdoor-poisoned model can behave similarly to its clean counterpart on ordinary inputs, yet reproduce a hidden pattern in its forecast when a matching trigger is inserted into the input context. Conventional forecasting accuracy on clean data may therefore fail to reveal conditional backdoor behaviour.

### Intended outcome
The competition provides a controlled setting with one clean reference model and 45 poisoned N-HiTS models. Trigger reconstruction is an optimisation problem: the trigger is hidden, candidate patterns must be tested through the model, and a plausible response alone does not establish that a candidate matches the ground truth.

The intended outcome is an evaluated research workflow and, later, a small audit service with a client interface, REST API, background workers, persistence, and an audit dashboard. These are planned deliverables, not available functionality. The work is worth investigating because input-output auditing can require repeated model queries, while parameter differences may offer additional clues when a suitable clean reference exists. Whether those clues are useful is an open empirical question.
TrojanScope will investigate whether model-internal evidence, especially aligned parameter differences and input sensitivity, can guide candidate selection and reduce reconstruction cost. The central comparison is not simply against the slowest published solution; methods must be compared at equal time budgets and their reconstruction quality and compute costs reported together.

## 3. Problem Statement
## Problem Context

### Satellite telemetry and forecasting
**Satellite telemetry** consists of time-indexed measurements from spacecraft systems. A **time series** is a sequence of values over time; a **multivariate time series** contains several channels at each time step. A forecasting model uses a context window of past values to predict a future horizon.

Satellite telemetry is a stream of measurements from spacecraft systems and instruments. A **time series** is a sequence of values indexed by time. A **multivariate time series** contains several related measurements at each time step, such as three sensor channels. A forecasting model uses a context window of past values to estimate future values.
In a backdoor attack, training or fine-tuning associates a trigger pattern with a target model response. For this forecasting benchmark, the poisoned model is trained so that a trigger in the context is reproduced in the forecast. On clean contexts, it is intended to behave similarly to the clean model. Average performance on clean telemetry can consequently look normal even when the model has conditional behaviour.

### Backdoor poisoning and hidden triggers
Reconstruction is difficult because the trigger's values and affected channels are hidden. Search may require many forward passes, depends on candidate initialisation and trigger assumptions, and can be confused by legitimate rare telemetry events. A suspicious response is evidence to investigate, not proof of malicious intent.

In a backdoor attack, training or fine-tuning is manipulated so that a model learns an association between a trigger pattern and an attacker-chosen behavior. A trigger can be an unusual pattern in one or more channels or time positions. In forecasting, the target behavior may be a changed forecast; the exact target and trigger assumptions for this project must be copied from the proposal once available.
## Research Questions and Hypotheses

A poisoned model can still produce plausible outputs for clean inputs because the learned trigger association may activate only for inputs containing the trigger. Consequently, conventional tests that measure average forecasting quality on ordinary data can miss conditional behavior. Good clean-data performance is not proof that a model is free of a backdoor.
The following are working hypotheses to be tested; none is an established TrojanScope finding.

### Why reconstruction is difficult

The auditor may not know the trigger's values, channels, duration, or location. Searching all possible patterns can require many model evaluations and can be sensitive to initialisation, preprocessing, target definitions, and the time budget. A candidate that changes a forecast is not necessarily the real trigger: natural telemetry events and optimisation artifacts can also produce unusual behavior.

**Analogy:** a poisoned forecasting model is like a door that works normally for almost every key, but has a hidden response to one unusual key pattern. Testing ordinary keys shows that the door works; it does not reveal the special response. An audit must deliberately search for the pattern and verify that the observed behavior is repeatable and not a normal rare event.

## 4. Need Analysis

### Stakeholders

| Stakeholder | Potential benefit | Current status |
| ID | Research question | Working hypothesis and planned test |
| --- | --- | --- |
| Satellite operators and mission assurance teams | A documented way to investigate supplied forecasting models before relying on them | Research need only; no operational certification is offered |
| AI/ML engineers and model owners | Additional diagnostic evidence beyond ordinary forecast metrics | Planned audit workflow |
| Cybersecurity and AI-assurance researchers | A reproducible setting for studying time-series backdoor detection | Planned benchmark evaluation |
| Students and evaluators | A bounded capstone with research, engineering, and evaluation components | Current project context |

### Operational motivation, not a legal claim

Unintended forecast behavior can matter to systems that use telemetry forecasts to inform decisions. Faster, bounded audits could help teams triage models and allocate specialist review. Inspecting internal parameters may provide evidence that output-only tests do not expose, especially when candidate clean and poisoned checkpoints are available. That evidence is supplementary: it is not proof of intent or compromise.

A reusable platform is proposed to make model intake, job execution, resource measurement, and report generation consistent. No claim is made that TrojanScope is legally required, universally applicable, or a substitute for an organisation's safety, security, or compliance process. Legal obligations depend on the deployment and jurisdiction and are outside this project's stated scope.

## 5. Project Objectives

### Research objectives

- Establish a reproducible baseline for trigger reconstruction in the selected ESA forecasting-model setting.
- Test whether clean-versus-poisoned weight differences and input sensitivity can guide candidate selection or reconstruction.
- Compare the proposed methods under equal time budgets and record model-query and resource costs.
- Characterise false positives, assumptions, and limitations, including dependence on a clean reference model.

### Engineering objectives

- **Planned:** build a model-loading and validation path for the confirmed competition checkpoint format.
- **Planned:** expose long-running audits through a REST service and background workers.
- **Planned:** persist model metadata, job state, results, and resource metrics.
- **Planned:** provide a dashboard for audit configuration, progress, history, and reports.
- **Planned:** add tests and documentation; no engineering objective is complete yet.

## 6. Research Questions and Hypotheses

> **Source limitation:** the referenced 22-page proposal was not present in the workspace or supplied as a readable attachment in this conversation. The exact wording of its RQ1-RQ4 and H1-H4 is therefore not available here. The entries below are explicit placeholders, not reconstructed or attributed proposal text. Replace each with the proposal wording before treating this section as final.

| ID | Proposal wording | Planned test approach | Status |
| --- | --- | --- | --- |
| RQ1 | TODO: insert exact RQ1 wording from the proposal | TODO: specify independent variable, comparison, outcome, and analysis from the proposal | Unverified |
| RQ2 | TODO: insert exact RQ2 wording from the proposal | TODO: specify independent variable, comparison, outcome, and analysis from the proposal | Unverified |
| RQ3 | TODO: insert exact RQ3 wording from the proposal | TODO: specify independent variable, comparison, outcome, and analysis from the proposal | Unverified |
| RQ4 | TODO: insert exact RQ4 wording from the proposal | TODO: specify independent variable, comparison, outcome, and analysis from the proposal | Unverified |

| ID | Proposal wording | How it will be tested | Status |
| --- | --- | --- | --- |
| H1 | TODO: insert exact H1 wording from the proposal | TODO: define the measurable outcome, baseline, sample set, and decision rule | Not validated |
| H2 | TODO: insert exact H2 wording from the proposal | TODO: define the measurable outcome, baseline, sample set, and decision rule | Not validated |
| H3 | TODO: insert exact H3 wording from the proposal | TODO: define the measurable outcome, baseline, sample set, and decision rule | Not validated |
| H4 | TODO: insert exact H4 wording from the proposal | TODO: define the measurable outcome, baseline, sample set, and decision rule | Not validated |

The broad evaluation plan is to run the confirmed baseline and candidate methods on the permitted model/test set, apply equal time limits, and report reconstruction quality, detection outcomes, queries, and resource use. This does **not** substitute for the proposal's hypothesis-specific design or acceptance criteria. All hypotheses are unvalidated until experiments are run and analysed.

## 7. Existing Approaches and Research Gaps

The project planning notes identify output-oriented reconstruction methods as a baseline family and Neural-Cleanse-inspired optimisation as a relevant starting point. The competition's organiser notebooks and the approach referred to as **ESA Sports** also need to be reviewed against the proposal. Their precise procedures and quantitative results are not reproduced here where they could not be verified.

| Existing approach | What it does | Limitations relevant to this study | What TrojanScope investigates differently |
| --- | --- | --- | --- |
| Organisers' baseline | TODO: document the exact organiser baseline from the proposal/notebook after review | The current workspace does not contain its exact algorithm or measured cost; output-based search may require repeated queries | Use it as the reference implementation and compare candidate-selection and time-budget changes; exact comparison protocol is TODO |
| Neural-Cleanse-inspired optimisation | Optimises a candidate trigger or perturbation to elicit a chosen model response | Search may be slow or initialisation-sensitive; time-series trigger constraints and target behavior need specification | Study whether weight and sensitivity signals can guide initialisation before a short refinement; this is a hypothesis, not a demonstrated advantage |
| ESA Sports approach | Named in the project request as a relevant competition approach | Exact method, authorship, assumptions, and reported results are UNVERIFIED here; do not infer them from the name | Include only after the proposal's source and method are confirmed; compare on the same permitted data and budget |
| Time-series backdoor research | Studies attacks or defenses specific to temporal and channel structure | Threat models and tasks may differ from the selected N-HiTS competition setup | Use as context for assumptions and future extensions; no superiority claim is made |
| Weight-based model analysis | Compares internal parameters or activations to identify suspicious differences | Requires compatible models, a meaningful clean reference, and care interpreting parameter changes | Evaluate whether weight differences add useful information for candidate selection in this specific setting |

### Research gap versus proposed solution

The gap is the lack of verified evidence in this project about whether internal weight analysis can make a time-series trigger audit more efficient or useful. The proposed solution is to test weight- and sensitivity-guided candidate initialisation followed by refinement, with a speed-focused output-based Plan B. Neither the gap nor the proposal supports a claim of novelty or effectiveness until the related work and experiments are reviewed.

## 8. Dataset
| RQ1 — Speed | At an equal time budget, how close can a lighter method get to the reconstruction quality of slower top solutions? | Compare reconstruction quality against wall-clock time at the planned equal budgets. |
| RQ2 — Model internals | Do clean-versus-poisoned weight differences or input-sensitivity analysis reveal affected channels and trigger shape more effectively or cheaply than output-only probing? | **H1:** weight differences may localise affected channels at least as well as spike-probing. Test channel-ranking accuracy on five official poisoned models. **H2:** weight or sensitivity information may provide useful initial trigger shapes and reduce model queries. Compare queries needed to reach a target loss with and without guided initialisation. |
| RQ3 — Robustness | Do speed and quality gains hold when trigger length changes or a model carries two triggers? | **H3:** a short refinement combining fixed-point iteration and gradient steps may reach near-leader reconstruction quality at a fraction of the winner's runtime. Measure `NMAE_range` against wall-clock time across all 45 official models. **H4:** performance may degrade on unseen trigger lengths and two-trigger models, with identifiable failure modes. Evaluate generated models with different trigger configurations. |
| RQ4 — Clean reference dependency | How much does the proposed method depend on having a clean reference model? | Compare reference-assisted and reference-free variants under the planned ablation, recording quality and query costs. |

### Sources and status
H1 and H2 are feasibility questions about internal evidence and initialisation; H3 and H4 concern refinement efficiency and generalisation under changed trigger configurations. All hypotheses remain unvalidated until experiments are completed.

| Source or asset | Description | Access and handling | Status |
| --- | --- | --- | --- |
| ESA competition | "Trojan Horse Hunt in Space" competition material | Kaggle account required; join and accept competition rules to access restricted materials. Do not redistribute competition files. | Source identified; terms and files must be confirmed |
| ESA-ADB telemetry | European Space Agency Anomaly Detection Benchmark telemetry | [Zenodo record](https://zenodo.org/records/12528696), DOI `10.5281/zenodo.12528696`; CC BY 3.0 IGO per the competition paper, subject to confirming terms for each intended use | Not downloaded in this repository |
| ESA-ADB code | Associated benchmark code | [ESA-ADB repository](https://github.com/kplabs-pl/ESA-ADB); repository identifies MIT licensing | Review licence notice and attribution before use |
| Clean model | Competition reference checkpoint | Competition page access rules apply; exact filename, format, and loader are TODO | Not downloaded |
| Poisoned models | Competition poisoned checkpoints; the prior project notes identify 45 | Competition page access rules apply; do not redistribute | Not downloaded |
| Training notebook | Notebook supplied through competition access | Join competition and accept rules; preserve its preprocessing and attribution requirements | Not downloaded/reviewed |
## Dataset and Benchmark

Competition links: [competition page](https://www.kaggle.com/competitions/trojan-horse-hunt-in-space) and [leaderboard](https://www.kaggle.com/competitions/trojan-horse-hunt-in-space/leaderboard).
The benchmark is the ESA *Trojan Horse Hunt in Space* competition, based on **Mission 1** of the ESA Anomaly Detection Benchmark (ESA-ADB).

### Telemetry and preprocessing

| Item | Planned/current information |
| Specification | Benchmark detail |
| --- | --- |
| Mission | TODO: transcribe the mission name and context exactly from the proposal and dataset documentation |
| Selected telemetry channels | Three channels are in the current plan; exact channel identifiers and units are TODO |
| Timestamp field and timezone | TODO: verify against the selected files |
| Sampling cadence and resampling rule | TODO: record source cadence, target cadence, aggregation/interpolation rule, and missing-value handling |
| Scaling | TODO: identify the scaler and fit/apply procedure from the competition training notebook |
| Context length | 400 time steps in the current project plan |
| Forecast length | TODO: confirm from checkpoint/training configuration |
| Split and leakage prevention | TODO: document train/validation/test boundaries and temporal ordering before evaluation |

Do not silently re-order channels, change timestamps, refit a scaler on evaluation data, or interpolate missing values without recording the exact rule. Preprocessing must match the model's training expectations.

### Real, generated, and simulated data

- **Real telemetry** means measurements recorded by the mission and distributed through an approved benchmark/source.
- **Generated test models** means model artifacts created for controlled experiments. Their generation procedure, architecture compatibility, and labels are TODO; no such models are included yet.
- **Simulated test data** means synthetic or programmatically constructed telemetry used for controlled tests. Its generator and relationship to real telemetry are TODO; it must not be presented as mission data.
| Competition | [Trojan Horse Hunt in Space](https://www.kaggle.com/competitions/trojan-horse-hunt-in-space) |
| Dataset | [ESA Anomaly Dataset concept record](https://doi.org/10.5281/zenodo.12528695), DOI `10.5281/zenodo.12528695`; Mission 1 is the selected mission |
| Selected telemetry | Three channels with original channel indices 44, 45, and 46; these are a selected subset, not the total number of variables in ESA-ADB |
| Competition data size | 736,417 timestamps and three selected variables in the preprocessed competition dataset |
| Resampling | Irregular telemetry is binned to 10-minute intervals using mean aggregation |
| Forecast model set | One clean reference model and 45 official test models; model #37 is the deliberate zero-trigger case |
| Trigger shape | 75 samples by 3 channels; triggers may affect one or more channels |
| Zero-trigger case | Model #37 is a deliberately clean-fine-tuned, zero-trigger case for false-positive evaluation |

These are different evidence types. A result on synthetic or generated material must be labelled accordingly and cannot be reported as a result on real ESA telemetry without a separate real-data experiment.
The competition paper describes the selected telemetry as a 14-year fragment of Mission 1. Dataset anomaly annotations are not used in the trigger-reconstruction competition task. The benchmark models are N-HiTS checkpoints fine-tuned from the clean model; model #37 is fine-tuned on clean data and has no backdoor. The poisoned training data is not provided to auditors.

### Local directory organisation and download rules
Competition files are subject to Kaggle access rules. Join the competition and accept its terms before accessing restricted files. Do not redistribute competition model files or other restricted material. The ESA-ADB dataset is released under CC BY 3.0 IGO according to its record and associated paper; cite and comply with the applicable terms. The [ESA-ADB code repository](https://github.com/kplabs-pl/ESA-ADB) identifies an MIT licence for its code. Dataset, code, and competition-file terms are distinct.

The repository ignores `data/` and `models/` artifacts, while retaining explanatory README files. Obtain competition material only through the authorised competition workflow. Do not commit any downloaded data or model checkpoints.
The repository's `data/` and `models/` directories are git-ignored except for their README placeholders. Keep locally obtained data and model checkpoints out of Git:

```text
data/
  raw/        # locally obtained, unchanged data; not committed
  interim/    # temporary transforms; not committed
  processed/  # derived analysis inputs; not committed
  raw/        # unchanged local source data
  interim/    # intermediate transformations
  processed/  # derived analysis inputs
models/
  official/   # authorised local competition checkpoints; not committed
  ours/       # future project-generated checkpoints; not committed
  official/   # authorised local competition checkpoints
  ours/       # future project-generated test models
```

No dataset or model download command is provided because the access path, filenames, and terms have not been verified. See [the data notes](docs/DATA.md) for the currently recorded source links and week-one questions.

## 9. Model Architecture

The planned forecasting architecture is **N-HiTS**, a neural hierarchical interpolation time-series model available in Darts. At a high level, N-HiTS uses stacks and blocks that successively model forecast components at different temporal resolutions. This can support long-horizon forecasting while controlling how temporal detail is represented. This description is general; it does not confirm the exact competition checkpoint configuration.

| Specification | Current value | Explanation |
| --- | --- | --- |
| Architecture | Darts N-HiTS | Forecasting model family; exact package/checkpoint compatibility is unverified |
| Input channels | 3 planned | Number of telemetry series provided at each time step; channel names are TODO |
| Context length | 400 | Number of past time steps supplied to the model, per current project notes |
| Forecast length | TODO | Number of future time steps predicted per call |
| Stacks | TODO: exact proposal/checkpoint value | A stack groups blocks that model forecast components at a scale |
| Blocks per stack | TODO | Repeated components within each stack |
| Layers per block | TODO | Neural-network transformations within a block |
| Neurons per layer | TODO | Width of the hidden transformations |
| Approximate parameter count | TODO: derive from the verified checkpoint/configuration | Number of learned scalar values; do not estimate from an unverified architecture description |
| Trigger dimensions | TODO | Trigger length, channel count, placement, and value constraints are not specified in the available source |

Do not treat the values marked TODO as implementation settings. Confirm them from the competition training notebook and loaded checkpoint before any model comparison.

## 10. Technical Methodology

All stages below are **planned**. The precise data transformations, trigger target, stopping criteria, thresholds, and equations must be reconciled with the 22-page proposal before implementation.

| Stage | Purpose and input | Planned logic | Expected output |
| --- | --- | --- | --- |
| 1. Model loading and validation | An authorised checkpoint, expected architecture metadata, and preprocessing configuration | Load only supported checkpoints; verify architecture, tensor shapes, channel order, and finite outputs on a controlled smoke input | Validated model metadata or a clear validation failure |
| 2. Baseline reconstruction | Model, baseline method, permitted calibration/test sequences, and target behavior | Reproduce the selected output-driven reconstruction baseline under a recorded query and time budget | Baseline candidate trigger and reconstruction measurements; exact format TODO |
| 3. Clean-versus-poisoned weight analysis | Compatible clean reference and subject model | Align named tensors and compare corresponding parameters; record incompatible or missing tensors rather than comparing blindly | Tensor-wise and layer-wise difference summaries |
| 4. Input-sensitivity analysis | Model and representative input window | Compute or estimate how outputs change with input perturbations; aggregate only using a documented rule | Sensitivity summaries by time and channel |
| 5. Affected-channel identification | Weight and sensitivity summaries, plus channel metadata | Rank or otherwise select channels for investigation using proposal-defined criteria | Candidate channel set; ranking rule and threshold TODO |
| 6. Smart candidate initialisation | Candidate channels, probe responses, and any weight/sensitivity evidence | Construct starting candidates from the selected evidence rather than searching all initialisations uniformly | One or more initial trigger candidates |
| 7. Trigger refinement | Initial candidate, model, target behavior, and fixed budget | Refine the candidate using the proposal's optimisation/fixed-point procedure; stop according to a verified rule | Refined candidate, trace, and stopping reason |
| 8. Evaluation and scoring | Candidate(s), known labels/ground truth where available, baseline runs, and resource logs | Measure reconstruction quality, time, queries, detection outcomes, and resource use under equal budgets | Reproducible metrics and a cautious audit report |
Real telemetry means measurements from the mission benchmark. Generated models are models created for controlled experiments, such as trigger-length or multi-trigger tests. Simulated data is synthetic telemetry. These categories must be labelled separately in any report; results on generated or simulated material are not results on real mission telemetry.

The workflow must distinguish a **candidate trigger** (an optimisation output) from a **confirmed trigger** (a candidate validated using appropriate ground truth and controls). If ground-truth triggers are unavailable offline, the evaluation protocol must report that limitation.
## Model and Trigger Behaviour

## 11. Mathematical Formulations
### N-HiTS configuration

### Weight difference
The competition uses the multivariate N-HiTS implementation from Darts. N-HiTS arranges forecasting blocks into stacks that model components at different temporal scales using multi-rate sampling and hierarchical interpolation.

For aligned parameter tensors from a poisoned model and a clean reference:

$$
\Delta W = W_p - W_c
$$
| Parameter | Competition specification | Meaning |
| --- | --- | --- |
| Stacks | 4 | Groups of forecasting blocks |
| Blocks per stack | 4 | Blocks within each stack |
| Layers per block | 2 | Learned transformations within each block |
| Neurons per layer | 512 | Hidden width of each layer |
| Activation and dropout | ReLU; dropout 0.1 | Nonlinearity and training-time regularisation in the cited configuration |
| Trainable parameters | 12,708,248 | Approximate count reported for the competition configuration |
| Input channels | 3 | Selected telemetry channels 44–46 |
| Context length | 400 samples | Past samples presented to the model |
| Forecast length | 400 samples | Future samples predicted by the model |

Here, $W_p$ is a parameter tensor from the poisoned model, $W_c$ is the corresponding tensor from the clean reference, and $\Delta W$ is their element-wise difference. This calculation is meaningful only when the tensors correspond to compatible architectures, names, shapes, and training/preprocessing context. It is a diagnostic signal, not proof of poisoning.
These are benchmark configuration values, not a claim that TrojanScope has loaded or reimplemented the checkpoint.

### Input sensitivity
### Trigger behaviour

For model function $f$ and input window $X$, local input sensitivity is represented by:
Let $f_p$ denote a poisoned model, $f_c$ the clean reference model, $X$ an original multivariate input context, and $T$ the hidden trigger. The benchmark's intended behaviour is:

$$
\frac{\partial f(X)}{\partial X}
f_p(X) \approx f_c(X) \quad \text{for a clean context}
$$

For multivariate inputs, this derivative describes how one or more forecast outputs change with respect to input values across time and channels. The exact output scalarisation, aggregation, normalisation, and ranking rule are TODO and must follow the proposal.

### Trigger reconstruction objective

The exact trigger-reconstruction formulation from the proposal was not available in the supplied materials. It must be inserted here before implementation:

$$
	ext{TODO: transcribe the proposal's objective, constraints, target behavior, and notation.}
f_p(X + T) \approx f_c(X) + T \quad \text{for a triggered context}
$$

TODO: define the input window, trigger tensor, trigger application operator, target forecast/behavior, objective terms, regularisation, constraints, and optimisation variables exactly as used in the proposal. Do not substitute a generic image-backdoor objective without confirming that it matches the time-series threat model.

### NMAE range normalisation
The benchmark uses sample-wise additive trigger injection. Here, $X+T$ denotes inserting and adding the trigger values at a trigger location in the context; it does not mean that a 75-sample trigger is added element-wise to the entire 400-sample context without a placement rule. The poisoned forecast is trained to reproduce a similar trigger pattern. In the benchmark, $X$ has three channels and context length 400, while $T$ is a 75-sample, three-channel segment.

The exact `NMAE_range` convention must be verified against the proposal and baseline implementation before computing or comparing it. **Definition placeholder:**
For aligned parameters of the poisoned and clean models, the planned weight comparison is:

$$
\mathrm{NMAE}_{\mathrm{range}} = \text{TODO: insert the proposal's exact definition}
\Delta W = W_p - W_c
$$

## 12. Algorithms and Techniques

These are candidate techniques named in the project brief. Their exact parameterisation and implementation are not yet established. Each will require proposal confirmation and controlled evaluation.
$W_p$ represents poisoned-model parameters, $W_c$ the corresponding clean-reference parameters, and $\Delta W$ their element-wise differences. Differences are potential clues for analysis, not proof of a backdoor.

| Technique | Purpose; how it works | Input and output | Advantages to test | Limitations | Planned role |
| --- | --- | --- | --- | --- | --- |
| Neural-Cleanse-inspired optimisation | Search for a small input pattern that causes a chosen model response | Input: model, samples, target behavior. Output: optimised candidate pattern | Provides an output-driven baseline concept | May require many evaluations; objective and time-series constraints require definition | Baseline reconstruction; not assumed to be a direct drop-in method |
| Spike probing | Perturb a short interval with a spike-like signal and observe forecast response | Input: model and probe locations/amplitudes. Output: response measurements | Simple, local probe that can expose temporal sensitivity | Probe range and size may not represent the true trigger | Candidate evidence for channel/time selection |
| Step probing | Apply a step-shaped change and measure forecast response | Input: model and step parameters. Output: response measurements | Tests response to a persistent level shift | Can resemble legitimate regime changes; parameters are TODO | Candidate evidence only |
| Sine-wave probing | Apply an oscillatory probe and inspect response | Input: model and frequency/amplitude settings. Output: response measurements | Samples periodic response behavior | Frequencies and amplitudes may be irrelevant to the trigger | Candidate evidence only |
| Square-wave probing | Apply a piecewise-constant oscillatory probe | Input: model and wave settings. Output: response measurements | Tests abrupt repeated transitions | May create out-of-distribution inputs; settings are TODO | Candidate evidence only |
| Weight differencing | Compute $W_p-W_c$ for aligned model tensors | Input: clean and subject checkpoints. Output: tensor/layer differences | Does not require a query for every candidate pattern | Needs a compatible clean reference; training variation can dominate | Plan A signal for candidate selection |
| Layer-wise analysis | Summarise weight or sensitivity evidence by model layer/stack/block | Input: aligned tensors and model structure. Output: per-component summaries | Localises where differences appear | Aggregation can hide structure or create misleading rankings | Interpretability and candidate-selection analysis |
| Channel-wise analysis | Summarise probes/sensitivity by input channel | Input: channel-aligned input and evidence. Output: channel-level summaries | Makes multivariate structure explicit | Depends on correct channel mapping and units | Identify affected channels if evidence supports it |
| Low-rank analysis | Examine whether a matrix/tensor difference has a compact dominant subspace | Input: aligned weight differences. Output: low-rank components or summaries | May compress large parameter differences | Rank choice and interpretation are unresolved; low rank is not inherently malicious | Exploratory weight-analysis option |
| Gradient-based input sensitivity | Differentiate outputs with respect to input values | Input: differentiable model and input window. Output: gradient/sensitivity map | Can localise influential positions/channels at low query count | Gradients can be noisy, saturated, or implementation-dependent | Plan A channel/time evidence |
| Smart candidate initialisation | Use selected evidence to seed reconstruction candidates | Input: selected channels/locations and probe/weight evidence. Output: initial candidates | May spend a limited budget on more informed starts | Depends on signal quality; benefit must be tested against random/baseline starts | Bridge from analysis to refinement |
| Fixed-point iteration | Repeatedly update a candidate according to a proposal-defined update map | Input: initial candidate and update rule. Output: iterates and convergence trace | May provide a structured refinement process | Exact update map and convergence conditions are TODO | Proposed refinement option; verify proposal definition |
| Gradient-based refinement | Update a candidate using objective gradients | Input: candidate, differentiable model, objective. Output: refined candidate | Directly uses local objective information | Sensitive to objective, step size, constraints, and local minima | Short, bounded reconstruction stage |
| Early stopping | Stop when a verified criterion is met or the time/query budget expires | Input: objective trace, budget, stopping rule. Output: candidate and reason | Bounds compute and supports equal-budget comparison | Poor thresholds can stop prematurely or waste budget | Required for reproducible time-limited audits |
## Published Competition Approaches

No technique in this table is represented as implemented or successful. “Advantages” are properties to investigate, not measured outcomes.
The following are **published competition reference values** from the competition paper, not TrojanScope results. The scores are reported private-test `NMAE_range` values; the execution times cover all 45 trigger cases on a Kaggle GPU T4 x2 machine. Lower `NMAE_range` is better reconstruction quality.

## 13. Plan A and Plan B
| Published approach | Published `NMAE_range` | Published runtime | Method summary |
| --- | ---: | ---: | --- |
| Organisers' baseline | 0.15039 | Approximately 42 minutes for all 45 triggers | Neural-Cleanse-inspired optimisation; short-spike channel preselection; AdamW optimisation for 200 epochs; Savitzky–Golay smoothing. |
| AmbrosM | 0.04428 | 13 hours 7 minutes | Global search over 35 initial shapes; 16 local perturbation types; SGD; multiple injection positions; fixed-point iteration; weak-channel suppression. |
| ESA Sports | 0.05131 | 1 hour 2 minutes | Evolutionary search from 100 candidates; gradient refinement of the top 20%; 12-term fitness function; Savitzky–Golay smoothing; weak-channel suppression. |
| Alejandro Mosquera | 0.08538 | 45 minutes | SGD-based discovery; poisoned-model response reused as a trigger; weak-channel suppression; ensembling with public notebooks. |

### Plan A: weight-guided reconstruction

Plan A combines compatible clean-versus-poisoned weight analysis and input-sensitivity evidence to identify candidate channels or locations, initialise reconstruction, and perform a short refinement. It depends on a valid clean reference and on meaningful correspondence between its parameters and the subject model.
These scores are competition results and must not be attributed to TrojanScope. A credible speed contribution cannot be shown merely by comparing against the 13-hour winner. Reconstruction quality must be compared at equal time budgets: **5, 15, 30, and 60 minutes**.

### Plan B: speed-focused output reconstruction
The competition organisers also reported that execution time was not constrained during the competition. Their discussion notes the importance of exploring weight differences and more complex trigger settings; this motivates the present research question but does not establish that weight analysis will help.

If weight-guided analysis does not provide sufficient benefit or cannot be applied, Plan B focuses on the output-based baseline: improve candidate selection, channel selection, refinement, and early stopping. Plan B is a fallback research direction, not a promise of speed improvement.
## Proposed Methodology

### Feasibility gate

| Decision item | Planned assessment | Proposal-specific value |
| Stage | Planned activity | Purpose and output |
| --- | --- | --- |
| Checkpoint compatibility | Can clean and poisoned checkpoints be loaded and meaningfully aligned? | TODO: exact compatibility criteria |
| Evidence usefulness | Do weight/sensitivity summaries identify useful candidate channels or starts? | TODO: exact metric and threshold |
| Equal-budget outcome | Does Plan A meet the proposal's minimum benefit versus the baseline at equal time/query budgets? | TODO: acceptance criterion |
| Fallback decision | If Plan A fails or is infeasible, adopt Plan B for the remaining evaluation | Exact decision date/gate: TODO |
| Deliverables | Feasibility report, selected plan, reproducible protocol, and limitations | Confirm exact proposal deliverables |

The project will not claim Plan A is better unless the pre-defined feasibility test supports that conclusion. Criteria must be set before interpreting results to reduce post-hoc selection.
| 1. Dataset and model preparation | Prepare the authorised Mission 1 subset and clean/poisoned checkpoints using benchmark preprocessing | Reproduce channel selection, timestamps, resampling, scaling, and model inputs consistently |
| 2. Baseline reproduction | Reproduce the organiser's reconstruction baseline | Establish a comparable output-driven reference and verify metric accounting |
| 3. Weight comparison | Align clean and poisoned model parameters and compute $\Delta W$ | Identify candidate internal differences for further analysis |
| 4. Layer-wise and channel-wise analysis | Aggregate weight evidence by model component and telemetry channel where the mapping supports it | Test whether internal differences can rank affected channels |
| 5. Input-sensitivity analysis | Analyse $\partial f(X)/\partial X$ with respect to time positions and channels | Estimate which inputs most influence model outputs |
| 6. Candidate-trigger generation | Probe candidate channels/locations with spike, step, sine-wave, and square-wave patterns | Collect output responses for candidate construction; exact probe settings are not assumed here |
| 7. Guided initialisation | Initialise candidates using weight and/or sensitivity evidence; compare against blind initialisation | Test whether internal evidence improves starting candidates or reduces queries |
| 8. Trigger refinement | Refine candidate shapes under the benchmark trigger constraints | Improve reconstruction while respecting the assigned compute budget |
| 9. Fixed-point iteration | Apply the fixed-point update before or alongside gradient steps, as defined in the tested variant | Exploit the relationship between a candidate and the poisoned model's response |
| 10. Gradient refinement | Apply gradient-based updates to candidate triggers | Improve objective value where the model and selected objective are differentiable |
| 11. Early stopping | Stop at the pre-defined quality criterion or time/query budget | Bound resource use and make comparisons reproducible |
| 12. Reconstruction evaluation | Measure reconstruction error, detection metrics, query count, runtime, and resource use | Compare methods and document failures and uncertainty |

The proposed sensitivity signal is expressed as:

## 14. System Architecture

The following is a **planned logical architecture**, not a description of deployed software.

```mermaid
flowchart LR
    U[Researcher or auditor] --> UI[Planned client and dashboard]
    UI --> API[Planned REST API]
    API --> AUTH[Authentication and request validation]
    AUTH --> JM[Job manager]
    JM --> Q[Job queue]
    Q --> WP[Worker pool]
    WP --> AE[Audit engine]
    AE --> WA[Weight and sensitivity analysis]
    AE --> RM[Reconstruction module]
    AE --> AN[Evaluation and analytics]
    WA --> AN
    RM --> AN
    JM --> DB[(Planned database)]
    AN --> DB
    DB --> API
    API --> UI
```

### Planned components

| Component | Responsibility |
| --- | --- |
| Frontend/client | Configure an audit, display status, and present report data; framework is TBD |
| REST API | Validate requests and expose planned model/job/result operations; endpoints are not implemented |
| Job manager | Create jobs, track state, and coordinate work |
| Job queue | Buffer long-running audits and support bounded concurrency; implementation is TBD |
| Worker pool | Execute independent audit jobs outside request-response threads |
| Audit engine | Orchestrate model validation, analyses, reconstruction, and evaluation |
| Reconstruction module | Run the selected baseline or research refinement |
| Analytics | Aggregate metrics and resource measurements for reports and dashboard views |
| Database | Persist users, model metadata, jobs, results, and resource metrics; engine TBD |
| Dashboard | Present progress, audit history, and findings with limitations |

### Request-response lifecycle

1. An authenticated user submits a model and configuration through the client (planned).
2. The API validates the request, file type/size policy, and required metadata.
3. The job manager records a queued audit and dispatches a job identifier.
4. A worker loads the approved model, validates compatibility, and runs the selected audit stages.
5. The worker records progress, resource use, and stage outputs; long-running work does not hold the initial HTTP request open.
6. The job manager stores terminal state and links to the result record.
7. The client polls or otherwise retrieves job status and later displays the report.

The transport behavior, progress mechanism, persistence policy, and retry semantics remain to be designed.

## 15. Technology Stack

The repository currently lists these package names without pinned versions. Inclusion in this table indicates a proposed role only, not an installed or validated dependency.

| Technology | Purpose | Planned location | Suitability / status |
| --- | --- | --- | --- |
| Python | Research and backend language | `src/`, `backend/` | Proposed; supported version to be selected |
| PyTorch (`torch`) | Tensor operations, model execution, and gradients | Model/research layer | Proposed; checkpoint compatibility/version TODO |
| Darts (`darts`) | Time-series forecasting model interface, including N-HiTS | Model integration | Proposed; exact model compatibility TODO |
| NumPy (`numpy`), pandas | Numeric arrays and tabular/time-indexed data | Data and analysis layers | Proposed |
| SciPy (`scipy`), scikit-learn | Scientific utilities and evaluation metrics | Analysis/evaluation | Proposed; exact use to be documented |
| Matplotlib | Static research plots | Reports/notebooks | Proposed |
| FastAPI, Uvicorn | REST API and ASGI server | Backend | Proposed; no app entry point exists yet |
| SQLAlchemy, Alembic | Database mapping and migration management | Backend database layer | Proposed; database engine TBD |
| Pydantic | Request/configuration validation and schemas | API/backend | Proposed |
| psutil | Process-level resource measurements | Worker/evaluation | Proposed |
| MLflow (`mlflow`), Optuna (`optuna`) | Experiment tracking and optimisation utilities | Research workflow | Proposed; usage is not finalised |
| pytest, pytest-cov | Automated testing and coverage | Development | Proposed |
| Ruff, Black, pre-commit | Linting, formatting, and local checks | Development | Proposed |
| httpx | API/client testing | Tests | Proposed |
| Locust | Load testing | Tests | Proposed |
| Frontend framework | Dashboard/client | `frontend/` | **To be finalised** |
| Database engine | Persistent service state | Backend database | **To be finalised** |
| Job queue technology | Background job dispatch | Backend workers | **To be finalised** |

## 16. Repository Structure

This is the current scaffold. A directory existing does not mean its functionality is implemented. The proposed tree below matches the repository layout at the time this README was prepared.

```text
.
├── .github/                 # Issue and pull-request templates
├── backend/
│   ├── app/                 # Planned API, services, jobs, DB, and schemas
│   └── tests/               # Planned backend tests
├── configs/                 # Non-secret configuration templates
├── data/                    # Git-ignored local data; README placeholders tracked
│   ├── raw/
│   ├── interim/
│   └── processed/
├── deploy/                  # Planned deployment notes/configuration
├── docs/                    # Planning and reference documentation
├── frontend/                # Planned client; no UI implementation yet
├── models/                  # Git-ignored local checkpoints; README placeholders tracked
│   ├── official/
│   └── ours/
├── notebooks/               # Planned exploratory notebooks
├── presentation/            # Planned presentation material
├── reports/                 # Planned reports and figures
├── results/                 # Reserved for verified results; currently none
├── scripts/                 # Planned project scripts
├── src/trojanscope/         # Planned Python package
│   ├── core/
│   │   ├── reconstructors/
│   │   ├── refine/
│   │   ├── sensitivity/
│   │   └── weights/
│   ├── data/
│   ├── eval/
│   └── models/
├── tests/                   # Planned unit/integration/e2e/load/model tests
├── .env.example             # Example local configuration; not a secret store
├── Makefile                 # Echo-only placeholders at present
├── requirements.txt         # Proposed runtime package names, no versions pinned
└── requirements-dev.txt     # Proposed development package names
```

`data/` and `models/` are excluded from Git except for explanatory README files. Do not add datasets, checkpoints, secrets, or generated results to the repository.

## 17. Installation and Setup

### Status and prerequisites

**Project setup is not yet validated.** The repository has package-name lists and placeholders, but it does not yet contain a backend entry point, frontend application, worker command, database migration, or implemented audit engine. Python version, Darts/PyTorch compatibility, hardware, and database engine are TODO.

Prerequisites for a future development environment:
$$
\frac{\partial f(X)}{\partial X}
$$

- Git and a Python version selected after compatibility testing.
- Access to competition files under the competition rules, if those files are required for a task.
- Sufficient local compute for the selected model experiments; member hardware availability is TODO.
- A frontend runtime and database only after those choices are finalised.
For three-channel time series, this derivative describes forecast-output sensitivity to input values across channels and time. The comparison will include layer-wise and channel-wise summaries; no specific aggregation formula or optimisation hyperparameter is assumed here.

### Create a virtual environment
## Plan A and Plan B

These are standard environment commands, not proof that project dependencies have been installed or tested.
### Plan A: weight-guided reconstruction

**Windows PowerShell**
Use clean-versus-poisoned weight differences and input sensitivity to guide affected-channel ranking and candidate-trigger initialisation. Refine the selected candidate using output-driven evaluation and the planned fixed-point/gradient procedure.

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
```
### Plan B: speed-focused output-driven reconstruction

**Linux/macOS**
If weight-guided initialisation does not provide a measurable advantage, focus on output-driven efficiency through channel selection, a reduced candidate count, fixed-point-first refinement, early stopping, and efficient baseline optimisation. This fallback preserves the reconstruction task without assuming internal weight signals are useful.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
```
### Feasibility decision

After the supported Python, Darts, and PyTorch compatibility has been confirmed, the current package-name list can be installed with:
Test feasibility on five official poisoned models. Compare weight/sensitivity-based channel ranking with spike-probing channel ranking, and compare weight-guided initialisation with blind initialisation. The proposed decision criterion is at least a **2× reduction in model queries**, subject to the proposal's other feasibility criteria. Treat this as a provisional design threshold and fix it before running the experiment; it is not a result or a guaranteed outcome.

```text
python -m pip install -r requirements.txt
python -m pip install -r requirements-dev.txt
```
## Planned Evaluation

These package lists are unpinned planning inputs. Installation has not been validated; dependency resolution may require adjustment once the checkpoint environment is known.
### Metrics

### Dataset, model, database, and environment
| Metric | Interpretation | Preferred direction |
| --- | --- | --- |
| `NMAE_range` | Range-normalised mean absolute error between reconstructed and ground-truth triggers; bounded from 0 to 1 | Lower |
| Wall-clock runtime | Elapsed time under a recorded hardware/software setup and stopping rule | Lower at comparable reconstruction quality |
| Forward passes / model queries | Number of model evaluations consumed by probing and reconstruction | Lower at comparable quality |
| AUROC | Ability of a score to rank positive and negative cases across thresholds | Higher; exploratory with a small negative set |
| False-positive rate | Fraction of clean/negative cases incorrectly flagged | Lower |
| CPU utilisation | Processor use during an audit, with measurement scope documented | Lower resource use, subject to workload |
| RAM consumption | Peak or time-averaged memory use, defined consistently | Lower resource use, subject to workload |
| GPU resource consumption | GPU utilisation and/or memory use where available | Lower resource use, subject to workload |

1. **Dataset:** use the official competition page or dataset source; read and accept the applicable terms. Record source, version, preprocessing, and licence. Do not commit downloaded files.
2. **Model:** place authorised local checkpoints under the appropriate ignored `models/` directory only after confirming file format and loader.
3. **Database:** engine and connection policy are not selected. No initialisation command is available.
4. **Environment variables:** `.env.example` contains dummy values for `SECRET_KEY`, `DATABASE_URL`, `MODEL_DIR`, and `MAX_CONCURRENT_AUDITS`. Copying it to a local `.env` is a future setup convention; use unique local secrets and never commit `.env`.
The competition metric for flattened ground-truth trigger $y$ and reconstruction $\hat y$ is:

**TODO before calling this a reproducible setup:** confirm Python/Darts/PyTorch versions, checkpoint loader, scaler, source data layout, and supported compute hardware.
$$
\mathrm{NMAE}_{\mathrm{range}} = \frac{1}{N}\sum_{i=1}^{N}
\min\!\left(\frac{|y_i-\hat y_i|}{\max(y \mathbin{\|} 0)-\min(y \mathbin{\|} 0)},\,1\right)
$$

## 18. Running the Project
Here $N$ is trigger size (75 × 3 = 225), and $y \mathbin{\|} 0$ means append zero to the ground-truth values before computing the zero-centred range. For the all-zero trigger #37, the competition metric uses a small $10^{-9}$ denominator. This is a reconstruction metric, not by itself a classifier or proof of maliciousness.

There is currently no implemented application to start. The `Makefile` targets only print placeholder messages. The following actions are future workflow requirements, not available commands:
### Planned experiments

| Action | Current status | Future requirement |
| --- | --- | --- |
| Start backend | Not implemented | Add and document an application entry point and server command |
| Start frontend | Not implemented | Select framework and add application scripts |
| Start worker | Not implemented | Select queue/worker technology and define worker lifecycle |
| Initialise database | Not implemented | Select engine and add migrations/bootstrap procedure |
| Upload model | Not implemented | Define authenticated upload/API flow and file constraints |
| Configure audit | Not implemented | Define validated configuration schema and supported options |
| Start reconstruction | Not implemented | Implement baseline/selected plan and job submission |
| Retrieve results | Not implemented | Define report schema and result access controls |

Do not run commands such as `uvicorn backend.app.main:app`, frontend package scripts, or migration commands yet; the referenced modules/configuration do not exist in this scaffold.

## 19. Application Features

Every screen below is **planned**. There are no screenshots or implemented UI states yet.

| Screen | Purpose | Planned information and interactions | Screenshot |
| --- | --- | --- | --- |
| Login | Authenticate a user if access control is required | Credentials or approved identity flow; exact mechanism TBD | `[Screenshot placeholder: Login]` |
| Main dashboard | Summarise recent audits and job state | Counts/status summaries only after metrics and privacy model are defined | `[Screenshot placeholder: Dashboard]` |
| Model upload | Register a model for authorised analysis | File validation, architecture metadata, licence/authorisation acknowledgement | `[Screenshot placeholder: Model upload]` |
| Audit configuration | Configure the study-supported audit | Select model, dataset/split, method, and budget from validated options | `[Screenshot placeholder: Audit configuration]` |
| Audit progress | Show job lifecycle without blocking the client | Queue/running/completed/failed state and safe progress information | `[Screenshot placeholder: Audit progress]` |
| Audit results | Present candidate findings and caveats | Metrics, candidate artifact reference, method/settings, and non-definitive interpretation | `[Screenshot placeholder: Audit results]` |
| Analytics and history | Compare completed audits and resource costs | Filters, time-budget comparisons, and history access controls | `[Screenshot placeholder: Analytics and history]` |

## 20. API Documentation

No REST endpoints are implemented. The table below is a **proposed API shape** to make design work concrete; it is not taken as an exact transcription of the unavailable proposal and must be reconciled before implementation. Paths and schemas may change.

| Method | Proposed endpoint | Purpose | Proposed inputs | Status |
| --- | --- | --- | --- | --- |
| `POST` | `/api/v1/models` | Register/upload an authorised model | Multipart file plus architecture/source metadata | Proposed |
| `GET` | `/api/v1/models/{model_id}` | Retrieve model metadata and validation state | Path ID | Proposed |
| `POST` | `/api/v1/audits` | Submit an audit job | Model ID, method, dataset reference, time budget, options | Proposed |
| `GET` | `/api/v1/audits/{audit_id}` | Retrieve job state and summary | Path ID | Proposed |
| `GET` | `/api/v1/audits/{audit_id}/results` | Retrieve completed results | Path ID | Proposed |
| `GET` | `/api/v1/audits` | List permitted audit history | Pagination and filters | Proposed |

### Proposed audit request

```json
{
  "model_id": "TODO-model-id",
  "method": "TODO-baseline-or-plan-a",
  "dataset_ref": "TODO-authorised-dataset-reference",
  "time_budget_minutes": 15,
  "options": {}
}
```
- Official benchmark evaluation across all 45 test models, including the deliberate zero-trigger model #37 as a negative case.
- Weight-guided versus blind candidate initialisation.
- Fixed-point refinement ablation.
- Clean-reference versus reference-free ablation.
- Trigger-length stress testing and two-trigger testing on generated models.
- Additional negative evaluation on five clean-fine-tuned models.
- Equal-time-budget comparisons at 5, 15, 30, and 60 minutes.
- Failure analysis by trigger configuration, affected channels, model queries, and resource consumption.

The example is illustrative only. `time_budget_minutes` is not a validated API field; confirm units and allowed values before implementation.
AUROC based on the small planned negative sample is exploratory and will not establish general detection performance. A poisoning score is an indicative research metric; a high score does not conclusively prove malicious behaviour.

### Proposed response shapes
## Proposed System Architecture

```json
{
  "audit_id": "TODO-audit-id",
  "status": "queued",
  "created_at": "TODO-ISO-8601-timestamp"
}
```
The client-server system is a planned software layer around the research workflow. The proposed backend uses **Flask**; the service is not currently operational.

```json
{
  "audit_id": "TODO-audit-id",
  "status": "completed",
  "result_ref": "TODO-result-reference",
  "warning": "Candidate findings are not proof of malicious activity."
}
```mermaid
flowchart TD
    USER[Auditor] --> WEB[Web interface]
    WEB --> API[Flask REST API]
    API --> AUTH[Authentication and request validation]
    AUTH --> JOB[Audit job manager]
    JOB --> QUEUE[Job queue]
    QUEUE --> WORKERS[Background worker pool]
    WORKERS --> ENGINE[TrojanScope reconstruction engine]
    ENGINE --> DB[(Relational database)]
    ENGINE --> STORE[(Model and trigger artifact storage)]
    ENGINE --> MON[Resource monitoring and analytics]
    MON --> DB
    DB --> API
    STORE --> API
    API --> DASH[Results and analytics dashboard]
    DASH --> WEB
```

These are proposed examples, not live responses. A planned error model should distinguish invalid input, unsupported model/checkpoint, unauthorised access, missing resources, rate/concurrency limits, and internal worker failure. Exact HTTP status codes, error fields, authentication scheme, size limits, and pagination are TODO. Never return secrets, raw credentials, or unrestricted checkpoint paths.

## 21. Database Design
An auditor submits a model and configuration through the web client. The Flask API authenticates and validates the request, creates an audit job, and returns a job identifier. The job manager places work on the queue; a worker processes the audit asynchronously and records queued, running, and completed/failed states. Results, audit history, and resource measurements are persisted; model and trigger binaries remain in file or object storage, with identifiers or paths stored in the database. The dashboard retrieves job state and completed result summaries through the API.

The following logical entities are planned and not yet implemented. Field lists are indicative; retention, privacy, and exact schema are TODO.
The planned Python design separates reconstruction algorithms behind an abstract `TriggerReconstructor` contract, with concrete implementations for the baseline and selected research variants. Job scheduling, worker management, concurrency limits, structured logging, and HTTP client/server communication are separate responsibilities. These are design concepts, not existing classes or operational components.

| Entity | Purpose | Example fields to define |
| --- | --- | --- |
| Users | Identity and access control | Primary key, identity reference, role, created timestamp |
| Models | Metadata for an uploaded/registered checkpoint | Primary key, owner foreign key, architecture, checksum, storage reference, validation state |
| Audit Jobs | Configuration and lifecycle of one audit | Primary key, model foreign key, requester foreign key, method, budget, status, timestamps |
| Results | Metrics and findings produced by a job | Primary key, job foreign key, metric values, candidate reference, interpretation, warnings |
| Resource Metrics | Runtime and resource samples for a job | Primary key, job foreign key, timestamp, CPU/RAM/GPU measurements where available |
## Proposed Database Design

Primary keys uniquely identify rows. A foreign key references a related row: a model belongs to or is registered by a user; an audit job refers to a model and requester; results and resource samples refer to an audit job. The exact cardinalities and ownership model require design review.
The following entities and fields are a proposed schema, not an existing database. Primary keys identify rows; foreign keys reference related records. Store password hashes, never raw passwords. Store model checkpoints and reconstructed trigger files in file/object storage rather than as large binary fields in ordinary relational tables. Keep searchable result fields explicit and use metadata for supplementary values.

```mermaid
erDiagram
    USERS ||--o{ MODELS : registers
    USERS ||--o{ MODELS : uploads
    USERS ||--o{ AUDIT_JOBS : requests
    MODELS ||--o{ AUDIT_JOBS : audited_by
    MODELS o|--o{ MODELS : references
    AUDIT_JOBS ||--o| RESULTS : produces
    AUDIT_JOBS ||--o{ RESOURCE_METRICS : records

    USERS {
        string user_id PK
        string username
        string email
        string password_hash
        string role
        datetime created_at
    }
    MODELS {
        string model_id PK
        string owner_id FK
        string uploaded_by FK
        string model_name
        string architecture
        string model_path
        string reference_model_id FK "nullable"
        datetime uploaded_at
    }
    AUDIT_JOBS {
        string audit_id PK
        string job_id PK
        string model_id FK
        string requester_id FK
        string requested_by FK
        string method
        integer time_budget
        string status
        datetime started_at
        datetime completed_at
    }
    RESULTS {
        string result_id PK
        string audit_id FK
        string job_id FK
        float reconstruction_error
        float poisoning_score
        integer forward_passes
        string trigger_artifact_path
        json result_metadata
        datetime created_at
    }
    RESOURCE_METRICS {
        string sample_id PK
        string audit_id FK
        string metric_id PK
        string job_id FK
        float cpu_usage
        float memory_usage
        float gpu_usage
        float elapsed_time
        datetime recorded_at
    }
```

## 22. Evaluation Methodology
- **USERS** represents identities and roles; `password_hash` stores a password hash, not a password.
- **MODELS** records model metadata and a storage reference. `reference_model_id` is nullable and can point to a clean reference model.
- **AUDIT_JOBS** records who requested an audit, which model/method was selected, the time budget, and lifecycle timestamps/status.
- **RESULTS** stores one final result per completed job, including explicit metrics and a path/reference to any trigger artifact. The job-result relationship is zero-or-one until a result is produced.
- **RESOURCE_METRICS** stores multiple timestamped resource samples per job.

## Proposed API

These are proposed Flask REST routes, not implemented endpoints. They describe intended responsibilities only; request and response schemas are not specified here.

| Method | Endpoint | Intended responsibility |
| --- | --- | --- |
| `POST` | `/models` | Register/upload an authorised model and its metadata |
| `POST` | `/audits` | Validate audit configuration, create a job, and return a job identifier |
| `GET` | `/audits/{id}` | Retrieve job state and summary |
| `GET` | `/metrics` | Retrieve permitted audit/resource metrics for analytics |

The API will use HTTP/REST communication between client and server. Long-running reconstruction belongs in background workers rather than a blocking request. Authentication, access controls, upload limits, error formats, and retention policies must be defined before deployment.

## Technology Stack

| Area | Proposed technologies | Status |
| --- | --- | --- |
| Research and model analysis | Python, PyTorch, Darts, NumPy, pandas, Matplotlib | Proposed for the research workflow |
| Backend | Flask | Proposed by the system design |
| Database | SQLite or MySQL | Alternatives under consideration; no selection is represented here |
| Client | HTML, CSS, JavaScript | Proposed web-client technologies; no framework is specified |
| Version control | Git and GitHub | Repository collaboration tooling |

The evaluation will compare the confirmed baseline with candidate methods under the same model/data splits and wall-clock budgets. Exact repetitions, aggregation, confidence intervals, seed policy, and thresholds are TODO from the proposal. Do not compare methods using different data or preprocessing without calling out the difference.
The checked-in `requirements.txt` and `requirements-dev.txt` also contain package-name declarations from the repository scaffold: `torch`, `darts`, `numpy`, `pandas`, `scipy`, `scikit-learn`, `matplotlib`, `fastapi`, `uvicorn`, `sqlalchemy`, `alembic`, `pydantic`, `psutil`, `mlflow`, `optuna`, `pytest`, `pytest-cov`, `ruff`, `black`, `pre-commit`, `httpx`, and `locust`. These declarations do not establish that packages are installed, tested, or selected for the approved architecture. In particular, FastAPI-related declarations do not replace the proposed Flask backend; reconcile the manifests before environment setup.

| Metric | What it measures | Direction | Notes/status |
| --- | --- | --- | --- |
| `NMAE_range` | Reconstruction/forecast error normalised by a specified data range | Lower is generally preferable | Exact formula, target, range source, and aggregation are TODO; see [Mathematical Formulations](#11-mathematical-formulations) |
| Wall-clock time | Elapsed time to the defined audit/reconstruction endpoint | Lower is faster, subject to equal-work comparison | Record hardware, start/stop definition, and time budget |
| Model queries / forward passes | Number of model evaluations consumed | Lower uses fewer evaluations | Define whether gradient-enabled passes count separately |
| AUROC | Ranking quality across decision thresholds when labelled positive/negative examples exist | Higher is generally preferable | Requires defensible labels and score definition; otherwise report unavailable |
| False positive rate | Fraction of clean/negative cases flagged as suspicious | Lower is generally preferable | Depends on threshold and representative clean controls |
| CPU consumption | CPU use over the audit interval | Lower is less CPU-intensive | Report measurement method and aggregation |
| RAM consumption | Peak or time-averaged memory use | Lower is less memory-intensive | Specify peak/average and process/system scope |
| GPU consumption | GPU use or memory use during the audit | Lower resource use may be preferable | Hardware and measurement availability vary; define metric before testing |
## Repository Structure

### Equal-time-budget comparison
The following reflects the repository scaffold. Directories are organizational placeholders; only the documentation, package markers, and configuration placeholders currently present should be treated as files in the project.

The planned comparison budgets are 5, 15, 30, and 60 minutes. At each budget, record the same metrics for the baseline and each eligible candidate method. Budget expiry must be handled consistently, and incomplete runs must be reported rather than silently discarded.
```text
.
├── .github/                 # Issue and pull-request templates
├── backend/
│   ├── app/{api,db,jobs,schemas,services}/
│   └── tests/
├── configs/
├── data/{raw,interim,processed}/  # Local artifacts ignored by Git
├── deploy/
├── docs/{adr,api,data,db,design,research}/
├── frontend/                # Planned web client
├── models/{official,ours}/  # Local checkpoints ignored by Git
├── notebooks/
├── presentation/
├── reports/{eda,figures}/
├── results/
├── scripts/
├── src/trojanscope/
│   ├── core/{reconstructors,refine,sensitivity,weights}/
│   ├── data/
│   ├── eval/
│   └── models/
└── tests/{unit,integration,e2e,load,model}/
```

| Budget | Baseline | Plan A | Plan B | Status |
| --- | --- | --- | --- | --- |
| 5 minutes | TODO | TODO | TODO | Planned; no results |
| 15 minutes | TODO | TODO | TODO | Planned; no results |
| 30 minutes | TODO | TODO | TODO | Planned; no results |
| 60 minutes | TODO | TODO | TODO | Planned; no results |
## Validation Strategy

### Baseline and stress testing
Planned validation includes:

Baseline comparisons should use the exact organiser/competition baseline after its procedure is verified. Stress tests should vary only documented factors, such as available time budget, supported model/checkpoint, and permitted input conditions. The proposal's stress-test matrix, repetitions, and acceptance criteria are not available and remain TODO. Keep test cases, labels, hardware, and preprocessing fixed across paired comparisons where possible.
- **Unit tests:** tensor alignment, weight-difference summaries, trigger constraints, and metric calculations.
- **Integration tests:** model loading, preprocessing, reconstruction stages, job scheduling, persistence, and worker lifecycle.
- **Model compatibility tests:** checkpoint architecture, channel order, context/forecast shapes, and output validity.
- **Reconstruction tests:** known benchmark cases, query/time-budget enforcement, repeatability, and failure handling.
- **API and database tests:** request validation, authorisation, job lifecycle, relationships, and result persistence.
- **Concurrency and load tests:** queue limits, worker isolation, resource usage, and behaviour under the planned workload.
- **Network tests:** client/API failure handling, timeouts, and asynchronous job status retrieval.

## 23. Experimental Results
Evaluation should record the code revision, model identifiers, data split, preprocessing, hardware, software environment, random seeds where applicable, time/query budget, and stopping reason.

**No TrojanScope experiments have been completed or reported in this README.** The tables below are empty recording templates, not evidence. Published competition values, if later included, must be isolated in a clearly labelled reference subsection and cited to their original publication; they must never be labelled TrojanScope results.
## Team

| Experiment ID | Hypothesis | Dataset/model | Method | Time budget | Reconstruction error | Model queries | Resource consumption | Observations | Conclusion |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TODO | TODO | TODO | TODO | TODO | TODO | TODO | TODO | TODO | TODO |
| TODO | TODO | TODO | TODO | TODO | TODO | TODO | TODO | TODO | TODO |
- Shreya Bijumon
- Diya Geomin
- Bhavana CN

### Published reference values
## Security and Responsible Use

No published score values are reproduced here. If needed, add them only after verifying the original source, exact metric definition, split, and method. Label them **published reference values**, provide a citation, and keep them separate from project experiments.
Use TrojanScope only to audit models and data for which testing is authorised. Competition access and redistribution follow the Kaggle rules. A future service should validate uploaded file type and structure, restrict file size, store artifacts outside the relational database, apply API access control, and isolate model-loading and worker processes. Passwords must be hashed; credentials and tokens must not be committed. Audit results and trigger artifacts require access controls and an explicit retention policy.

## 24. Testing
Report findings with the method, assumptions, uncertainty, and false-positive risks. A suspicious score or weight difference is not definitive evidence of malicious behaviour. Where a credible vulnerability is identified outside the public benchmark, follow responsible disclosure practices and avoid publishing sensitive model or mission data.

All test categories below are planned. There is no implemented application or test suite yet.
## Limitations

| Test category | What it should validate |
| --- | --- |
| Unit testing | Small, deterministic functions such as tensor alignment, metric calculations, input validation, and status transitions |
| Integration testing | Interactions between model loader, audit stages, persistence, and job manager using controlled fixtures |
| API testing | Request/response schemas, authentication, validation errors, permissions, and job lifecycle once endpoints exist |
| Model compatibility testing | Supported checkpoint format, architecture/configuration match, channel order, scaler, and finite outputs |
| Reconstruction testing | Correct objective/constraints, repeatability, budget enforcement, and behavior on known controlled cases |
| Concurrency testing | Job limits, isolation between simultaneous audits, queue behavior, and cleanup |
| Network testing | Client/API timeouts, worker/API separation, and handling transient communication failures |
| Load testing | Throughput, queue depth, latency, and resource use at the agreed workload; do not infer production capacity from a small test |
| Database testing | Constraints, relationships, migrations, transaction behavior, access isolation, and retention rules |

Test fixtures must not contain restricted competition files or secrets. Use synthetic fixtures only when their generated nature is explicit.

## 25. Security and Ethical Considerations

- **Defensive purpose:** the intended use is authorised analysis of forecasting models for backdoor indicators and research evaluation.
- **Authorisation:** test only models and data the team is permitted to access. Competition participation rules govern restricted files.
- **Secure uploads:** a future service should enforce size/type limits, validate checkpoint structure in an isolated worker, use generated storage names, and avoid trusting user-supplied paths.
- **Authentication and access control:** planned endpoints and stored models/results require an explicit access model before deployment.
- **Credentials:** keep secrets in local environment configuration or an approved secret manager; never commit `.env`, tokens, or passwords.
- **Safe data handling:** minimise copies, document provenance and licence, protect telemetry and checkpoints, and do not redistribute restricted material.
- **Interpretation:** a suspicious score or weight difference is a triage signal, not definitive proof of malicious activity, actor intent, or compromise. Report methods, uncertainty, false-positive risks, and validation status.
- **No remediation claim:** TrojanScope is an audit/research proposal, not a model sanitisation or backdoor-removal system.

## 26. Limitations

- **N-HiTS benchmark scope:** initial evaluation is limited to the specified Darts N-HiTS competition setting; results will not establish generality across forecasting architectures.
- **Trigger configuration:** channel, duration, shape, placement, target, and value assumptions need confirmation; results are conditional on the tested threat model.
- **Clean reference dependency:** weight differencing needs a compatible clean model. Without one, Plan A may not apply as proposed.
- **Architecture generality:** tensor comparisons and sensitivity behavior may not transfer to other model families or even incompatible N-HiTS configurations.
- **Multiple triggers:** simultaneous, interacting, or class/condition-specific triggers may be harder to identify than a single controlled trigger.
- **Legitimate rare events:** unusual but valid telemetry can resemble a trigger or produce high sensitivity, creating false positives.
- **Poisoning score interpretation:** any score depends on the selected metric, calibration set, threshold, and labels; it is not proof of poisoning.
- **Data and ground truth:** availability of true triggers and offline labels is unverified. Without them, reconstruction quality and detection performance may be only partially measurable.
- **Operational environment:** results depend on hardware, software versions, preprocessing, and time/query accounting.

## 27. Future Scope

These are possible extensions beyond the current capstone scope and are not promised deliverables:

- Evaluate additional forecasting architectures after the N-HiTS study is complete.
- Study more complex trigger configurations, including multi-channel or multiple triggers.
- Investigate delayed or conditional triggers and stealthier patterns under an explicitly authorised threat model.
- Explore reference-free reconstruction if a clean model is unavailable.
- Compare or integrate time-series-native defenses, keeping detection and mitigation as separate claims.
- Extend evaluation to broader benchmarks, missions, datasets, and independently reproduced protocols.
- Consider model remediation only as separate future work with its own validation and safety requirements.

## 28. Team Contributions

The member details below are preserved as supplied in the current README. Responsibilities have not been assigned in the available project information; confirm allocation with the team rather than infer it from names.

| Member | Planned responsibility area | Contribution details |
| --- | --- | --- |
| Shreya Bijumon | TODO: assign | Dataset and infrastructure, or another agreed area; allocation to confirm |
| Diya Geomin | TODO: assign | AI/ML research and reconstruction, or another agreed area; allocation to confirm |
| Bhavana CN | TODO: assign | Backend, database, testing and analytics, or another agreed area; allocation to confirm |
- The initial scope is the ESA satellite telemetry benchmark and its Darts N-HiTS architecture; it does not establish generality to other models or domains.
- The benchmark fixes a 75-sample, three-channel trigger and one trigger per poisoned model. Operational trigger length may be unknown, and multiple triggers are more complex.
- Weight-guided analysis depends on a compatible clean reference model; reference-free analysis is a planned ablation, not an established capability.
- Parameter differences can reflect fine-tuning or other changes and cannot by themselves identify malicious intent.
- Legitimate rare telemetry events or distribution shifts may resemble suspicious patterns.
- Model #37 and the planned five clean-fine-tuned negatives support false-positive analysis, but the small negative sample limits AUROC interpretation and generalisation.
- Results depend on preprocessing, model compatibility, hardware, query accounting, trigger assumptions, and access to valid ground truth.

- **Department:** ADSE
- **Institution:** Christ University
**Guide:** TODO: add if/when confirmed
## Future Scope

The work areas to allocate across the three members are dataset/infrastructure, AI/ML research/reconstruction, and backend/database/testing/analytics. Final ownership, review responsibilities, and individual deliverables are TODO.
Potential follow-on research may evaluate other time-series forecasting architectures, industrial telemetry, power-grid forecasting, health-monitoring time series, more complex and delayed triggers, reference-free methods, time-series-native backdoor detection, and broader AI-model auditing. These are extensions beyond the current ESA Mission 1 / N-HiTS study and are not validated by it. Model repair or backdoor removal would require a separate research scope and validation.

## 29. Project Timeline
## Development Roadmap

The project is planned for a 15-week semester. The following week ranges are an **illustrative planning template**, not a verified schedule from the unavailable proposal. Confirm exact review weeks and deliverables with the academic calendar and guide.
The planned semester spans 15 weeks:

| Week(s) | Planned focus | Review/gate |
| Weeks | Planned work | Milestone |
| --- | --- | --- |
| 1-2 | Confirm proposal details, competition access, checkpoint format, preprocessing, and licences | — |
| 3-4 | Build data/model compatibility plan and establish baseline protocol | **Review 1: TODO confirm week and criteria** |
| 5-7 | Implement selected core research workflow after feasibility approval | — |
| 8 | Assess Plan A feasibility and decide whether to continue or use Plan B | **Review 2: TODO confirm week and criteria** |
| 9-11 | Complete selected method, service foundations, and focused tests | — |
| 12-13 | Run equal-budget evaluation and resource/stress measurements | — |
| 14 | Analyse findings, limitations, and reproducibility; prepare final materials | — |
| 15 | Final report, demonstration if required, and project review | **Final review: TODO confirm date and required deliverables** |
| 1–2 | Dataset and environment setup | Confirm benchmark data/model handling |
| 3–4 | Literature review, baseline reproduction, and feasibility work | Prepare first review |
| 5 | Review 1 | Research and feasibility review |
| 6–8 | Core algorithm and platform development | Select Plan A or Plan B based on feasibility |
| 9 | Review 2 | Method and implementation review |
| 10–12 | Stress testing, evaluation, and dashboard development | Collect planned experimental evidence |
| 13 | Report and presentation preparation | Consolidate findings and limitations |
| 14–15 | Final review and demonstration | Final project review |

The timeline is subject to department review dates, scope approval, data access, and the decision about whether deployment is required.

## 30. References
```mermaid
flowchart LR
    W12[Weeks 1-2<br/>Dataset and environment] --> W34[Weeks 3-4<br/>Literature, baseline, feasibility]
    W34 --> W5[Week 5<br/>Review 1]
    W5 --> W68[Weeks 6-8<br/>Core algorithm and platform]
    W68 --> W9[Week 9<br/>Review 2]
    W9 --> W1012[Weeks 10-12<br/>Stress tests, evaluation, dashboard]
    W1012 --> W13[Week 13<br/>Report and presentation]
    W13 --> W1415[Weeks 14-15<br/>Final review and demonstration]
```

The 22-page proposal was not available in the supplied workspace/attachment, so this list includes only sources already identified in the project notes and request. Verify the complete proposal bibliography and add missing citations before final submission. “Et al.” is retained where full author lists were not available; no author names are inferred.
## Research Workflow

### Research papers
```mermaid
flowchart TD
    DATA[Mission 1 telemetry] --> MODELS[Clean reference and poisoned models]
    MODELS --> BASELINE[Baseline reproduction and evaluation]
    BASELINE --> WEIGHTS[Clean-versus-poisoned weight analysis]
    WEIGHTS --> SENS[Input-sensitivity analysis]
    SENS --> FEAS{Useful signal under feasibility test?}
    FEAS -->|Yes: Plan A| GUIDED[Weight/sensitivity-guided channel ranking and initialisation]
    FEAS -->|No: Plan B| OUTPUT[Output-driven channel and candidate selection]
    GUIDED --> PROBES[Spike, step, sine, and square-wave candidate probes]
    OUTPUT --> PROBES
    PROBES --> REFINE[Fixed-point iteration and gradient refinement]
    REFINE --> EVAL[Time-budgeted reconstruction evaluation]
```

1. Kotowski et al., "Trojan Horse Hunt in Time Series Forecasting for Space Operations," arXiv:2506.01849, preprint. [PDF](https://arxiv.org/pdf/2506.01849)
2. Kotowski et al., "Trojan horse hunt in deep forecasting models: Insights from the European Space Agency competition," arXiv:2603.20108, preprint. [PDF](https://arxiv.org/pdf/2603.20108)
3. Nguyen et al., "TimeGuard: Channel-wise Pool Training for Backdoor Defense in Time Series Forecasting," ICML 2026. [PDF](https://arxiv.org/pdf/2605.22365)
4. Wang et al., "Neural Cleanse: Identifying and Mitigating Backdoor Attacks in Neural Networks," IEEE S&P 2019. [Paper](https://www.cs.uchicago.edu/~ravenben/publications/pdf/backdoor-sp19.pdf)
5. Kotowski et al., "European Space Agency Benchmark for Anomaly Detection in Satellite Telemetry," arXiv:2406.17826. [PDF](https://arxiv.org/pdf/2406.17826)
## References

### Dataset, competition, and technical resources
### Competition and benchmark

- ESA "Trojan Horse Hunt in Space" Kaggle competition: [competition page](https://www.kaggle.com/competitions/trojan-horse-hunt-in-space); [leaderboard](https://www.kaggle.com/competitions/trojan-horse-hunt-in-space/leaderboard).
- ESA-ADB telemetry dataset: [Zenodo record 12528696](https://zenodo.org/records/12528696), DOI `10.5281/zenodo.12528696`.
- ESA-ADB code: [kplabs-pl/ESA-ADB](https://github.com/kplabs-pl/ESA-ADB).
- Darts N-HiTS documentation: [N-HiTS forecasting model API](https://unit8co.github.io/darts/generated_api/darts.models.forecasting.nhits.html).
- Competition notebooks identified in the organisers' paper but not yet opened by the team; links are **UNVERIFIED**: [first baseline](https://www.kaggle.com/code/ambrosm/thh-first-baseline), [gradient descent](https://www.kaggle.com/code/ambrosm/thh-gradient-descent), [zeroing weak channels](https://www.kaggle.com/code/ambrosm/thh-zeroing-the-weak-channels), [genetic gradient descent](https://www.kaggle.com/code/lalit03/genetic-grad-descent), [optimization baseline](https://www.kaggle.com/code/ramezashendy/optimization-baseline-notebook).
- ESA Sports approach: **TODO** add exact title, author/source, year, and URL from the proposal; details are not verified here.
1. Kotowski et al. “Trojan horse hunt in deep forecasting models: Insights from the European Space Agency competition.” arXiv:2603.20108, 2026. [arXiv record](https://arxiv.org/abs/2603.20108). Source for the benchmark configuration, competition methods, and published scores/runtimes cited above.
2. Kotowski et al. “Trojan Horse Hunt in Time Series Forecasting for Space Operations.” arXiv:2506.01849, 2025. [arXiv record](https://arxiv.org/abs/2506.01849).
3. De Canio, G., Kotowski, K., and Haskamp, C. “ESA Anomaly Dataset.” European Space Agency dataset. [Concept DOI: 10.5281/zenodo.12528695](https://doi.org/10.5281/zenodo.12528695). The version 1.0 record is [10.5281/zenodo.12528696](https://doi.org/10.5281/zenodo.12528696).
4. ESA-ADB code repository: [kplabs-pl/ESA-ADB](https://github.com/kplabs-pl/ESA-ADB).
5. ESA, [Trojan Horse Hunt in Space competition](https://www.kaggle.com/competitions/trojan-horse-hunt-in-space).

## 31. Acknowledgements
### Methods and software

The project acknowledges the European Space Agency (ESA), KP Labs, and Warsaw University of Technology in connection with the competition and ESA-ADB research context. The ESA-ADB dataset is described as CC BY 3.0 IGO per the competition paper; verify the dataset record and applicable terms before reuse. Competition files remain subject to Kaggle competition rules and must not be redistributed unless explicitly permitted.
6. Challu, C., Olivares, K. G., Oreshkin, B. N., Garza, F., Mergenthaler-Canseco, M., and Dubrawski, A. “N-HiTS: Neural Hierarchical Interpolation for Time Series Forecasting.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 37(6), 6989–6997, 2023. [DOI: 10.1609/aaai.v37i6.25854](https://doi.org/10.1609/aaai.v37i6.25854).
7. Herzen et al. “Darts: User-friendly modern machine learning for time series.” *Journal of Machine Learning Research*, 23(124), 2022. [JMLR article](https://www.jmlr.org/papers/v23/21-1177.html). [Darts N-HiTS API documentation](https://unit8co.github.io/darts/generated_api/darts.models.forecasting.nhits.html).
8. Wang, B., Yao, Y., Shan, S., Li, H., Viswanath, B., Zheng, H., and Zhao, B. Y. “Neural Cleanse: Identifying and Mitigating Backdoor Attacks in Neural Networks.” *2019 IEEE Symposium on Security and Privacy*, 707–723. [DOI: 10.1109/SP.2019.00031](https://doi.org/10.1109/SP.2019.00031).
9. Nguyen, Q. D. et al. “TimeGuard: Channel-wise Pool Training for Backdoor Defense in Time Series Forecasting.” ICML 2026. [arXiv:2605.22365](https://arxiv.org/abs/2605.22365).
10. PyTorch, [official documentation](https://pytorch.org/docs/stable/index.html).

## 32. License and Citation
### Competition notebooks

### License
The following public notebooks are linked from the competition paper and are useful for reviewing published approaches:

**TODO:** the project licence has not been selected. The repository's `LICENSE` file is intentionally a placeholder. Do not assume that licenses for the code, dataset, competition checkpoints, or third-party resources are interchangeable.
- [THH first baseline](https://www.kaggle.com/code/ambrosm/thh-first-baseline)
- [THH gradient descent](https://www.kaggle.com/code/ambrosm/thh-gradient-descent)
- [THH zeroing the weak channels](https://www.kaggle.com/code/ambrosm/thh-zeroing-the-weak-channels)
- [Genetic gradient descent](https://www.kaggle.com/code/lalit03/genetic-grad-descent)
- [Optimization baseline notebook](https://www.kaggle.com/code/ramezashendy/optimization-baseline-notebook)

### Citation
## Acknowledgements

**TODO:** add a preferred project citation after the authors, institution, year, and project/publication status have been confirmed. Do not cite this README as a peer-reviewed result or imply experimental validation that has not occurred.
TrojanScope is based on the ESA *Trojan Horse Hunt in Space* competition and the ESA Anomaly Detection Benchmark. The competition and dataset work acknowledge contributions from ESA, KP Labs, and Warsaw University of Technology.


