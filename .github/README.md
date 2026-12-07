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

## 1. Project Header

**TrojanScope** is the working project name. Its full title is **Fast, Weight-Aware Trigger Reconstruction for Poisoned Satellite Forecasting Models**. The project investigates an audit workflow; it is not a backdoor-removal system, a production service, or a claim that any model is malicious.

The central proposal is to use clean-versus-poisoned parameter analysis and input sensitivity to select or initialise candidate triggers, then apply a short reconstruction refinement. An output-driven fallback is planned if the weight-guided path does not provide sufficient benefit. Both the method and the fallback remain unimplemented.

## 2. Project Overview

### In plain language

Forecasting software estimates what a spacecraft's sensors will report next. A poisoned model may make ordinary predictions on ordinary telemetry but behave differently when a secret pattern appears. TrojanScope is intended to help an authorised auditor search for such a pattern, while recording the evidence and the limits of the test.

### Technical overview

The planned study concerns multivariate time-series forecasting with Darts N-HiTS models. It will use a clean model as a reference and poisoned competition models as audit subjects, subject to competition access rules. The initial setting described in the existing project plan is three channels and a context window of 400 time steps. The proposed research combines model-weight comparisons, input-sensitivity analysis, candidate-trigger initialisation, and a time-limited reconstruction stage. Exact model files, preprocessing, target behavior, trigger shape, and configuration values are still to be verified against the project proposal and competition materials.

### Intended outcome

The intended outcome is an evaluated research workflow and, later, a small audit service with a client interface, REST API, background workers, persistence, and an audit dashboard. These are planned deliverables, not available functionality. The work is worth investigating because input-output auditing can require repeated model queries, while parameter differences may offer additional clues when a suitable clean reference exists. Whether those clues are useful is an open empirical question.

## 3. Problem Statement

### Satellite telemetry and forecasting

Satellite telemetry is a stream of measurements from spacecraft systems and instruments. A **time series** is a sequence of values indexed by time. A **multivariate time series** contains several related measurements at each time step, such as three sensor channels. A forecasting model uses a context window of past values to estimate future values.

### Backdoor poisoning and hidden triggers

In a backdoor attack, training or fine-tuning is manipulated so that a model learns an association between a trigger pattern and an attacker-chosen behavior. A trigger can be an unusual pattern in one or more channels or time positions. In forecasting, the target behavior may be a changed forecast; the exact target and trigger assumptions for this project must be copied from the proposal once available.

A poisoned model can still produce plausible outputs for clean inputs because the learned trigger association may activate only for inputs containing the trigger. Consequently, conventional tests that measure average forecasting quality on ordinary data can miss conditional behavior. Good clean-data performance is not proof that a model is free of a backdoor.

### Why reconstruction is difficult

The auditor may not know the trigger's values, channels, duration, or location. Searching all possible patterns can require many model evaluations and can be sensitive to initialisation, preprocessing, target definitions, and the time budget. A candidate that changes a forecast is not necessarily the real trigger: natural telemetry events and optimisation artifacts can also produce unusual behavior.

**Analogy:** a poisoned forecasting model is like a door that works normally for almost every key, but has a hidden response to one unusual key pattern. Testing ordinary keys shows that the door works; it does not reveal the special response. An audit must deliberately search for the pattern and verify that the observed behavior is repeatable and not a normal rare event.

## 4. Need Analysis

### Stakeholders

| Stakeholder | Potential benefit | Current status |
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

### Sources and status

| Source or asset | Description | Access and handling | Status |
| --- | --- | --- | --- |
| ESA competition | "Trojan Horse Hunt in Space" competition material | Kaggle account required; join and accept competition rules to access restricted materials. Do not redistribute competition files. | Source identified; terms and files must be confirmed |
| ESA-ADB telemetry | European Space Agency Anomaly Detection Benchmark telemetry | [Zenodo record](https://zenodo.org/records/12528696), DOI `10.5281/zenodo.12528696`; CC BY 3.0 IGO per the competition paper, subject to confirming terms for each intended use | Not downloaded in this repository |
| ESA-ADB code | Associated benchmark code | [ESA-ADB repository](https://github.com/kplabs-pl/ESA-ADB); repository identifies MIT licensing | Review licence notice and attribution before use |
| Clean model | Competition reference checkpoint | Competition page access rules apply; exact filename, format, and loader are TODO | Not downloaded |
| Poisoned models | Competition poisoned checkpoints; the prior project notes identify 45 | Competition page access rules apply; do not redistribute | Not downloaded |
| Training notebook | Notebook supplied through competition access | Join competition and accept rules; preserve its preprocessing and attribution requirements | Not downloaded/reviewed |

Competition links: [competition page](https://www.kaggle.com/competitions/trojan-horse-hunt-in-space) and [leaderboard](https://www.kaggle.com/competitions/trojan-horse-hunt-in-space/leaderboard).

### Telemetry and preprocessing

| Item | Planned/current information |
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

These are different evidence types. A result on synthetic or generated material must be labelled accordingly and cannot be reported as a result on real ESA telemetry without a separate real-data experiment.

### Local directory organisation and download rules

The repository ignores `data/` and `models/` artifacts, while retaining explanatory README files. Obtain competition material only through the authorised competition workflow. Do not commit any downloaded data or model checkpoints.

```text
data/
  raw/        # locally obtained, unchanged data; not committed
  interim/    # temporary transforms; not committed
  processed/  # derived analysis inputs; not committed
models/
  official/   # authorised local competition checkpoints; not committed
  ours/       # future project-generated checkpoints; not committed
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

The workflow must distinguish a **candidate trigger** (an optimisation output) from a **confirmed trigger** (a candidate validated using appropriate ground truth and controls). If ground-truth triggers are unavailable offline, the evaluation protocol must report that limitation.

## 11. Mathematical Formulations

### Weight difference

For aligned parameter tensors from a poisoned model and a clean reference:

$$
\Delta W = W_p - W_c
$$

Here, $W_p$ is a parameter tensor from the poisoned model, $W_c$ is the corresponding tensor from the clean reference, and $\Delta W$ is their element-wise difference. This calculation is meaningful only when the tensors correspond to compatible architectures, names, shapes, and training/preprocessing context. It is a diagnostic signal, not proof of poisoning.

### Input sensitivity

For model function $f$ and input window $X$, local input sensitivity is represented by:

$$
\frac{\partial f(X)}{\partial X}
$$

For multivariate inputs, this derivative describes how one or more forecast outputs change with respect to input values across time and channels. The exact output scalarisation, aggregation, normalisation, and ranking rule are TODO and must follow the proposal.

### Trigger reconstruction objective

The exact trigger-reconstruction formulation from the proposal was not available in the supplied materials. It must be inserted here before implementation:

## What is this project?
$$
	ext{TODO: transcribe the proposal's objective, constraints, target behavior, and notation.}
$$

Satellites use forecasting models to predict future sensor readings and support spacecraft operations. A model can be secretly poisoned so that a hidden pattern, called a trigger, causes it to produce false forecasts. This project will study whether model weights can help reveal signs of such a backdoor. The planned study uses Darts N-HiTS models with three sensor channels and a context length of 400. It is based on the ESA "Trojan Horse Hunt in Time Series Forecasting" Kaggle competition. Our aim is to find a trigger faster by combining clean-versus-poisoned weight analysis with a short trigger-reconstruction refinement. Development has not started, and no experimental results are available.
TODO: define the input window, trigger tensor, trigger application operator, target forecast/behavior, objective terms, regularisation, constraints, and optimisation variables exactly as used in the proposal. Do not substitute a generic image-backdoor objective without confirming that it matches the time-series threat model.

## Why it matters
### NMAE range normalisation

- A hidden trigger could cause a forecasting model to behave incorrectly under particular telemetry patterns.
- Space telemetry models need to be assessed for behavior that may not be visible from ordinary input-output checks alone.
- A practical audit process could help researchers examine models and document what is known and still uncertain.
The exact `NMAE_range` convention must be verified against the proposal and baseline implementation before computing or comparing it. **Definition placeholder:**

## Research gap
$$
\mathrm{NMAE}_{\mathrm{range}} = \text{TODO: insert the proposal's exact definition}
$$

Published methods are reported as accurate but slow, and they primarily inspect model outputs. The competition organisers noted that weight-based approaches were not reported. Whether weight analysis helps identify triggers or reduce audit time is unknown; that is the question this project will test.
## 12. Algorithms and Techniques

## Proposed approach
These are candidate techniques named in the project brief. Their exact parameterisation and implementation are not yet established. Each will require proposal confirmation and controlled evaluation.

The proposal is to compare weights from a clean model and poisoned models, identify suspicious weight patterns, and use those findings to guide a short trigger-reconstruction refinement. This is a research proposal, not an implemented or validated method. The study will retain an output-based fallback if weight analysis does not help.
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

No technique in this table is represented as implemented or successful. “Advantages” are properties to investigate, not measured outcomes.

## 13. Plan A and Plan B

### Plan A: weight-guided reconstruction

Plan A combines compatible clean-versus-poisoned weight analysis and input-sensitivity evidence to identify candidate channels or locations, initialise reconstruction, and perform a short refinement. It depends on a valid clean reference and on meaningful correspondence between its parameters and the subject model.

### Plan B: speed-focused output reconstruction

If weight-guided analysis does not provide sufficient benefit or cannot be applied, Plan B focuses on the output-based baseline: improve candidate selection, channel selection, refinement, and early stopping. Plan B is a fallback research direction, not a promise of speed improvement.

### Feasibility gate

| Decision item | Planned assessment | Proposal-specific value |
| --- | --- | --- |
| Checkpoint compatibility | Can clean and poisoned checkpoints be loaded and meaningfully aligned? | TODO: exact compatibility criteria |
| Evidence usefulness | Do weight/sensitivity summaries identify useful candidate channels or starts? | TODO: exact metric and threshold |
| Equal-budget outcome | Does Plan A meet the proposal's minimum benefit versus the baseline at equal time/query budgets? | TODO: acceptance criterion |
| Fallback decision | If Plan A fails or is infeasible, adopt Plan B for the remaining evaluation | Exact decision date/gate: TODO |
| Deliverables | Feasibility report, selected plan, reproducible protocol, and limitations | Confirm exact proposal deliverables |

The project will not claim Plan A is better unless the pre-defined feasibility test supports that conclusion. Criteria must be set before interpreting results to reduce post-hoc selection.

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

- Git and a Python version selected after compatibility testing.
- Access to competition files under the competition rules, if those files are required for a task.
- Sufficient local compute for the selected model experiments; member hardware availability is TODO.
- A frontend runtime and database only after those choices are finalised.

### Create a virtual environment

These are standard environment commands, not proof that project dependencies have been installed or tested.

**Windows PowerShell**

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
```

**Linux/macOS**

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
```

After the supported Python, Darts, and PyTorch compatibility has been confirmed, the current package-name list can be installed with:

```text
python -m pip install -r requirements.txt
python -m pip install -r requirements-dev.txt
```

These package lists are unpinned planning inputs. Installation has not been validated; dependency resolution may require adjustment once the checkpoint environment is known.

### Dataset, model, database, and environment

1. **Dataset:** use the official competition page or dataset source; read and accept the applicable terms. Record source, version, preprocessing, and licence. Do not commit downloaded files.
2. **Model:** place authorised local checkpoints under the appropriate ignored `models/` directory only after confirming file format and loader.
3. **Database:** engine and connection policy are not selected. No initialisation command is available.
4. **Environment variables:** `.env.example` contains dummy values for `SECRET_KEY`, `DATABASE_URL`, `MODEL_DIR`, and `MAX_CONCURRENT_AUDITS`. Copying it to a local `.env` is a future setup convention; use unique local secrets and never commit `.env`.

**TODO before calling this a reproducible setup:** confirm Python/Darts/PyTorch versions, checkpoint loader, scaler, source data layout, and supported compute hardware.

## 18. Running the Project

There is currently no implemented application to start. The `Makefile` targets only print placeholder messages. The following actions are future workflow requirements, not available commands:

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

The example is illustrative only. `time_budget_minutes` is not a validated API field; confirm units and allowed values before implementation.

### Proposed response shapes

```json
{
  "audit_id": "TODO-audit-id",
  "status": "queued",
  "created_at": "TODO-ISO-8601-timestamp"
}
```

```json
{
  "audit_id": "TODO-audit-id",
  "status": "completed",
  "result_ref": "TODO-result-reference",
  "warning": "Candidate findings are not proof of malicious activity."
}
```

These are proposed examples, not live responses. A planned error model should distinguish invalid input, unsupported model/checkpoint, unauthorised access, missing resources, rate/concurrency limits, and internal worker failure. Exact HTTP status codes, error fields, authentication scheme, size limits, and pagination are TODO. Never return secrets, raw credentials, or unrestricted checkpoint paths.

## 21. Database Design

The following logical entities are planned and not yet implemented. Field lists are indicative; retention, privacy, and exact schema are TODO.

| Entity | Purpose | Example fields to define |
| --- | --- | --- |
| Users | Identity and access control | Primary key, identity reference, role, created timestamp |
| Models | Metadata for an uploaded/registered checkpoint | Primary key, owner foreign key, architecture, checksum, storage reference, validation state |
| Audit Jobs | Configuration and lifecycle of one audit | Primary key, model foreign key, requester foreign key, method, budget, status, timestamps |
| Results | Metrics and findings produced by a job | Primary key, job foreign key, metric values, candidate reference, interpretation, warnings |
| Resource Metrics | Runtime and resource samples for a job | Primary key, job foreign key, timestamp, CPU/RAM/GPU measurements where available |

Primary keys uniquely identify rows. A foreign key references a related row: a model belongs to or is registered by a user; an audit job refers to a model and requester; results and resource samples refer to an audit job. The exact cardinalities and ownership model require design review.

```mermaid
erDiagram
    USERS ||--o{ MODELS : registers
    USERS ||--o{ AUDIT_JOBS : requests
    MODELS ||--o{ AUDIT_JOBS : audited_by
    AUDIT_JOBS ||--o| RESULTS : produces
    AUDIT_JOBS ||--o{ RESOURCE_METRICS : records
    USERS {
        string user_id PK
    }
    MODELS {
        string model_id PK
        string owner_id FK
    }
    AUDIT_JOBS {
        string audit_id PK
        string model_id FK
        string requester_id FK
    }
    RESULTS {
        string result_id PK
        string audit_id FK
    }
    RESOURCE_METRICS {
        string sample_id PK
        string audit_id FK
    }
```

## 22. Evaluation Methodology

The evaluation will compare the confirmed baseline with candidate methods under the same model/data splits and wall-clock budgets. Exact repetitions, aggregation, confidence intervals, seed policy, and thresholds are TODO from the proposal. Do not compare methods using different data or preprocessing without calling out the difference.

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

### Equal-time-budget comparison

The planned comparison budgets are 5, 15, 30, and 60 minutes. At each budget, record the same metrics for the baseline and each eligible candidate method. Budget expiry must be handled consistently, and incomplete runs must be reported rather than silently discarded.

| Budget | Baseline | Plan A | Plan B | Status |
| --- | --- | --- | --- | --- |
| 5 minutes | TODO | TODO | TODO | Planned; no results |
| 15 minutes | TODO | TODO | TODO | Planned; no results |
| 30 minutes | TODO | TODO | TODO | Planned; no results |
| 60 minutes | TODO | TODO | TODO | Planned; no results |

### Baseline and stress testing

Baseline comparisons should use the exact organiser/competition baseline after its procedure is verified. Stress tests should vary only documented factors, such as available time budget, supported model/checkpoint, and permitted input conditions. The proposal's stress-test matrix, repetitions, and acceptance criteria are not available and remain TODO. Keep test cases, labels, hardware, and preprocessing fixed across paired comparisons where possible.

## 23. Experimental Results

**No TrojanScope experiments have been completed or reported in this README.** The tables below are empty recording templates, not evidence. Published competition values, if later included, must be isolated in a clearly labelled reference subsection and cited to their original publication; they must never be labelled TrojanScope results.

| Experiment ID | Hypothesis | Dataset/model | Method | Time budget | Reconstruction error | Model queries | Resource consumption | Observations | Conclusion |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TODO | TODO | TODO | TODO | TODO | TODO | TODO | TODO | TODO | TODO |
| TODO | TODO | TODO | TODO | TODO | TODO | TODO | TODO | TODO | TODO |

### Published reference values

No published score values are reproduced here. If needed, add them only after verifying the original source, exact metric definition, split, and method. Label them **published reference values**, provide a citation, and keep them separate from project experiments.

## 24. Testing

All test categories below are planned. There is no implemented application or test suite yet.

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

## Planned workflow
- **N-HiTS benchmark scope:** initial evaluation is limited to the specified Darts N-HiTS competition setting; results will not establish generality across forecasting architectures.
- **Trigger configuration:** channel, duration, shape, placement, target, and value assumptions need confirmation; results are conditional on the tested threat model.
- **Clean reference dependency:** weight differencing needs a compatible clean model. Without one, Plan A may not apply as proposed.
- **Architecture generality:** tensor comparisons and sensitivity behavior may not transfer to other model families or even incompatible N-HiTS configurations.
- **Multiple triggers:** simultaneous, interacting, or class/condition-specific triggers may be harder to identify than a single controlled trigger.
- **Legitimate rare events:** unusual but valid telemetry can resemble a trigger or produce high sensitivity, creating false positives.
- **Poisoning score interpretation:** any score depends on the selected metric, calibration set, threshold, and labels; it is not proof of poisoning.
- **Data and ground truth:** availability of true triggers and offline labels is unverified. Without them, reconstruction quality and detection performance may be only partially measurable.
- **Operational environment:** results depend on hardware, software versions, preprocessing, and time/query accounting.

1. Accept a model input and the information needed to identify its expected architecture.
2. Load and validate the model.
3. Analyse model weights, including clean-versus-poisoned comparisons where permitted.
4. Identify suspicious patterns for further investigation.
5. Refine a candidate trigger through a short reconstruction stage.
6. Produce a detection report that records findings and limitations.
## 27. Future Scope

## Planned system
These are possible extensions beyond the current capstone scope and are not promised deliverables:

The later system is planned to include a client, a REST API, a job queue and worker processes, a database, and a dashboard. These are future components; no service or interface has been developed.
- Evaluate additional forecasting architectures after the N-HiTS study is complete.
- Study more complex trigger configurations, including multi-channel or multiple triggers.
- Investigate delayed or conditional triggers and stealthier patterns under an explicitly authorised threat model.
- Explore reference-free reconstruction if a clean model is unavailable.
- Compare or integrate time-series-native defenses, keeping detection and mitigation as separate claims.
- Extend evaluation to broader benchmarks, missions, datasets, and independently reproduced protocols.
- Consider model remediation only as separate future work with its own validation and safety requirements.

## Planned tech stack
## 28. Team Contributions

Planned Python packages are torch, darts, numpy, pandas, scipy, scikit-learn, matplotlib, fastapi, uvicorn, sqlalchemy, alembic, pydantic, psutil, mlflow, and optuna. Planned development packages are pytest, pytest-cov, ruff, black, pre-commit, httpx, and locust. The frontend framework and database choice are **to be finalised**.
The member details below are preserved as supplied in the current README. Responsibilities have not been assigned in the available project information; confirm allocation with the team rather than infer it from names.

## Roadmap
| Member | Planned responsibility area | Contribution details |
| --- | --- | --- |
| Shreya Bijumon | TODO: assign | Dataset and infrastructure, or another agreed area; allocation to confirm |
| Diya Geomin | TODO: assign | AI/ML research and reconstruction, or another agreed area; allocation to confirm |
| Bhavana CN | TODO: assign | Backend, database, testing and analytics, or another agreed area; allocation to confirm |

- **PLANNED - Milestone 01:** Research and planning
- **PLANNED - Milestone 02:** Dataset and environment
- **PLANNED - Milestone 03:** Core development
- **PLANNED - Milestone 04:** Interface development
- **PLANNED - Milestone 05:** Integration and testing
- **PLANNED - Milestone 06:** Evaluation and deployment
- **Department:** ADSE
- **Institution:** Christ University
**Guide:** TODO: add if/when confirmed

## Proposed evaluation metrics
The work areas to allocate across the three members are dataset/infrastructure, AI/ML research/reconstruction, and backend/database/testing/analytics. Final ownership, review responsibilities, and individual deliverables are TODO.

The proposed metrics are detection time, reconstruction quality, detection success rate, and false positive rate. These are targets, not results.
## 29. Project Timeline

## Scope and limitations
The project is planned for a 15-week semester. The following week ranges are an **illustrative planning template**, not a verified schedule from the unavailable proposal. Confirm exact review weeks and deliverables with the academic calendar and guide.

It is not yet known whether weight analysis will help. Model checkpoint format, preprocessing details, and offline access to true triggers still need confirmation. If the weight-based direction does not help, the planned fallback is to investigate output-based trigger reconstruction. No results exist yet, and no performance claims are made here.
| Week(s) | Planned focus | Review/gate |
| --- | --- | --- |
| 1-2 | Confirm proposal details, competition access, checkpoint format, preprocessing, and licences | — |
| 3-4 | Build data/model compatibility plan and establish baseline protocol | **Review 1: TODO confirm week and criteria** |
| 5-7 | Implement selected core research workflow after feasibility approval | — |
| 8 | Assess Plan A feasibility and decide whether to continue or use Plan B | **Review 2: TODO confirm week and criteria** |
| 9-11 | Complete selected method, service foundations, and focused tests | — |
| 12-13 | Run equal-budget evaluation and resource/stress measurements | — |
| 14 | Analyse findings, limitations, and reproducibility; prepare final materials | — |
| 15 | Final report, demonstration if required, and project review | **Final review: TODO confirm date and required deliverables** |

## Repository layout
The timeline is subject to department review dates, scope approval, data access, and the decision about whether deployment is required.

- `configs/` - configuration placeholders
- `data/` - documentation for locally obtained data; data files are excluded
- `models/` - documentation for model storage; model files are excluded
- `docs/` - research, data, design, API, database, and decision documentation
- `notebooks/` - future exploratory notebooks
- `src/trojanscope/` - future Python package structure
- `scripts/` - future project scripts
- `backend/` - future service and backend tests
- `frontend/` - frontend planning placeholder
- `tests/` - planned test categories
- `deploy/` - deployment planning placeholder
- `results/`, `reports/`, `presentation/` - future outputs and presentation material
- `.github/` - issue and pull request templates
## 30. References

## Data and models
The 22-page proposal was not available in the supplied workspace/attachment, so this list includes only sources already identified in the project notes and request. Verify the complete proposal bibliography and add missing citations before final submission. “Et al.” is retained where full author lists were not available; no author names are inferred.

See [docs/DATA.md](docs/DATA.md) for the provided source links, access notes, and items to confirm. Do not copy competition data or model files into this repository.
### Research papers

## Getting started
1. Kotowski et al., "Trojan Horse Hunt in Time Series Forecasting for Space Operations," arXiv:2506.01849, preprint. [PDF](https://arxiv.org/pdf/2506.01849)
2. Kotowski et al., "Trojan horse hunt in deep forecasting models: Insights from the European Space Agency competition," arXiv:2603.20108, preprint. [PDF](https://arxiv.org/pdf/2603.20108)
3. Nguyen et al., "TimeGuard: Channel-wise Pool Training for Backdoor Defense in Time Series Forecasting," ICML 2026. [PDF](https://arxiv.org/pdf/2605.22365)
4. Wang et al., "Neural Cleanse: Identifying and Mitigating Backdoor Attacks in Neural Networks," IEEE S&P 2019. [Paper](https://www.cs.uchicago.edu/~ravenben/publications/pdf/backdoor-sp19.pdf)
5. Kotowski et al., "European Space Agency Benchmark for Anomaly Detection in Satellite Telemetry," arXiv:2406.17826. [PDF](https://arxiv.org/pdf/2406.17826)

Not available yet. Setup instructions will be added in Milestone 02.
### Dataset, competition, and technical resources

## Related work and references
- ESA "Trojan Horse Hunt in Space" Kaggle competition: [competition page](https://www.kaggle.com/competitions/trojan-horse-hunt-in-space); [leaderboard](https://www.kaggle.com/competitions/trojan-horse-hunt-in-space/leaderboard).
- ESA-ADB telemetry dataset: [Zenodo record 12528696](https://zenodo.org/records/12528696), DOI `10.5281/zenodo.12528696`.
- ESA-ADB code: [kplabs-pl/ESA-ADB](https://github.com/kplabs-pl/ESA-ADB).
- Darts N-HiTS documentation: [N-HiTS forecasting model API](https://unit8co.github.io/darts/generated_api/darts.models.forecasting.nhits.html).
- Competition notebooks identified in the organisers' paper but not yet opened by the team; links are **UNVERIFIED**: [first baseline](https://www.kaggle.com/code/ambrosm/thh-first-baseline), [gradient descent](https://www.kaggle.com/code/ambrosm/thh-gradient-descent), [zeroing weak channels](https://www.kaggle.com/code/ambrosm/thh-zeroing-the-weak-channels), [genetic gradient descent](https://www.kaggle.com/code/lalit03/genetic-grad-descent), [optimization baseline](https://www.kaggle.com/code/ramezashendy/optimization-baseline-notebook).
- ESA Sports approach: **TODO** add exact title, author/source, year, and URL from the proposal; details are not verified here.

1. Kotowski et al., "Trojan Horse Hunt in Time Series Forecasting for Space Operations," arXiv:2506.01849, [preprint](https://arxiv.org/pdf/2506.01849).
2. Kotowski et al., "Trojan horse hunt in deep forecasting models: Insights from the European Space Agency competition," arXiv:2603.20108, [preprint](https://arxiv.org/pdf/2603.20108).
3. Nguyen et al., "TimeGuard: Channel-wise Pool Training for Backdoor Defense in Time Series Forecasting," ICML 2026, [paper](https://arxiv.org/pdf/2605.22365).
4. Wang et al., "Neural Cleanse: Identifying and Mitigating Backdoor Attacks in Neural Networks," IEEE S&P 2019, [paper](https://www.cs.uchicago.edu/~ravenben/publications/pdf/backdoor-sp19.pdf).
5. Kotowski et al., "European Space Agency Benchmark for Anomaly Detection in Satellite Telemetry," arXiv:2406.17826, [paper](https://arxiv.org/pdf/2406.17826).
## 31. Acknowledgements

## Team and guide
The project acknowledges the European Space Agency (ESA), KP Labs, and Warsaw University of Technology in connection with the competition and ESA-ADB research context. The ESA-ADB dataset is described as CC BY 3.0 IGO per the competition paper; verify the dataset record and applicable terms before reuse. Competition files remain subject to Kaggle competition rules and must not be redistributed unless explicitly permitted.

- [Member 1 - USN]
- [Member 2 - USN]
- [Member 3 - USN]
- Guide: [Guide]
- Department: [Department]
- Institution: [Institution]
## 32. License and Citation

## Licence
### License

TODO: licence to be selected.
**TODO:** the project licence has not been selected. The repository's `LICENSE` file is intentionally a placeholder. Do not assume that licenses for the code, dataset, competition checkpoints, or third-party resources are interchangeable.

## Acknowledgements
### Citation

The project acknowledges ESA, KP Labs, and Warsaw University of Technology. The ESA-ADB data is described as CC BY 3.0 IGO per the competition paper; confirm applicable terms before use or redistribution.
**TODO:** add a preferred project citation after the authors, institution, year, and project/publication status have been confirmed. Do not cite this README as a peer-reviewed result or imply experimental validation that has not occurred.

## Naming note
### Documentation source note

Another work titled "TrojanScope" exists: a withdrawn ICLR 2026 submission on OpenReview that was not peer-reviewed. The project name may change.
This README is the all-in-one project overview. Directory-level README files, where present, are brief placement notes and do not replace this document. Proposal-specific placeholders are intentionally visible because the referenced 22-page proposal was not available when this version was prepared; replace them only after checking the source document.
