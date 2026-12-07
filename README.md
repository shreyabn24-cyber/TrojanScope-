# TrojanScope

## Fast, Weight-Aware Trigger Reconstruction for Poisoned Satellite Forecasting Models

**Can model-internal evidence help reconstruct hidden backdoor triggers with fewer model evaluations while retaining useful reconstruction quality?**

TrojanScope is a research-oriented AI model auditing project investigating hidden backdoor-trigger reconstruction in satellite time-series forecasting models. Its proposed workflow combines clean-versus-poisoned weight analysis, input-sensitivity analysis, candidate-trigger initialisation, output-driven probing, trigger refinement, and time-budgeted evaluation. The benchmark setting is the European Space Agency's *Trojan Horse Hunt in Space* competition.

## Status

**Research and Design Phase.** The repository contains a documentation and package scaffold. The research methods and service components described below are proposed work; this repository does not report TrojanScope experimental results or provide an operational audit service. Competition scores in this README are published reference values, not results from this project.

TrojanScope is an auditing and trigger-reconstruction project. It is not a backdoor-removal or model-repair system, a general-purpose malware scanner, a production satellite-monitoring service, or proof that an audited model is malicious.

## Contents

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

## Overview

Satellite operations use time-series models to forecast sensor telemetry. A backdoor-poisoned model can behave similarly to its clean counterpart on ordinary inputs, yet reproduce a hidden pattern in its forecast when a matching trigger is inserted into the input context. Conventional forecasting accuracy on clean data may therefore fail to reveal conditional backdoor behaviour.

The competition provides a controlled setting with one clean reference model and 45 official test models: 44 trigger-bearing poisoned models and one deliberate zero-trigger control, model #37. Trigger reconstruction is an optimisation problem: the trigger is hidden, candidate patterns must be tested through the model, and a plausible response alone does not establish that a candidate matches the ground truth.

TrojanScope will investigate whether model-internal evidence, especially aligned parameter differences and input sensitivity, can guide candidate selection and reduce reconstruction cost. The central comparison is not simply against the slowest published solution; methods must be compared at equal time budgets and their reconstruction quality and compute costs reported together.

## Problem Context

**Satellite telemetry** consists of time-indexed measurements from spacecraft systems. A **time series** is a sequence of values over time; a **multivariate time series** contains several channels at each time step. A forecasting model uses a context window of past values to predict a future horizon.

In a backdoor attack, training or fine-tuning associates a trigger pattern with a target model response. For this forecasting benchmark, the poisoned model is trained so that a trigger in the context is reproduced in the forecast. On clean contexts, it is intended to behave similarly to the clean model. Average performance on clean telemetry can consequently look normal even when the model has conditional behaviour.

Reconstruction is difficult because the trigger's values and affected channels are hidden. Search may require many forward passes, depends on candidate initialisation and trigger assumptions, and can be confused by legitimate rare telemetry events. A suspicious response is evidence to investigate, not proof of malicious intent.

## Research Questions and Hypotheses

The following are working hypotheses to be tested; none is an established TrojanScope finding.

| ID | Research question | Working hypothesis and planned test |
| --- | --- | --- |
| RQ1 — Speed | At an equal time budget, how close can a lighter method get to the reconstruction quality of slower top solutions? | Compare reconstruction quality against wall-clock time at the planned equal budgets. |
| RQ2 — Model internals | Do clean-versus-poisoned weight differences or input-sensitivity analysis reveal affected channels and trigger shape more effectively or cheaply than output-only probing? | **H1:** weight differences may localise affected channels at least as well as spike-probing. Test channel-ranking accuracy on five official poisoned models. **H2:** weight or sensitivity information may provide useful initial trigger shapes and reduce model queries. Compare queries needed to reach a target loss with and without guided initialisation. |
| RQ3 — Robustness | Do speed and quality gains hold when trigger length changes or a model carries two triggers? | **H3:** a short refinement combining fixed-point iteration and gradient steps may reach near-leader reconstruction quality at a fraction of the winner's runtime. Measure `NMAE_range` against wall-clock time across all 45 official models. **H4:** performance may degrade on unseen trigger lengths and two-trigger models, with identifiable failure modes. Evaluate generated models with different trigger configurations. |
| RQ4 — Clean reference dependency | How much does the proposed method depend on having a clean reference model? | Compare reference-assisted and reference-free variants under the planned ablation, recording quality and query costs. |

H1 and H2 are feasibility questions about internal evidence and initialisation; H3 and H4 concern refinement efficiency and generalisation under changed trigger configurations. All hypotheses remain unvalidated until experiments are completed.

## Dataset and Benchmark

The benchmark is the ESA *Trojan Horse Hunt in Space* competition, based on **Mission 1** of the ESA Anomaly Detection Benchmark (ESA-ADB).

| Specification | Benchmark detail |
| --- | --- |
| Competition | [Trojan Horse Hunt in Space](https://www.kaggle.com/competitions/trojan-horse-hunt-in-space) |
| Dataset | [ESA Anomaly Dataset concept record](https://doi.org/10.5281/zenodo.12528695), DOI `10.5281/zenodo.12528695`; Mission 1 is the selected mission |
| Selected telemetry | Three channels with original channel indices 44, 45, and 46; these are a selected subset, not the total number of variables in ESA-ADB |
| Competition data size | 736,417 timestamps and three selected variables in the preprocessed competition dataset |
| Resampling | Irregular telemetry is binned to 10-minute intervals using mean aggregation |
| Forecast model set | One clean reference model and 45 official test models; model #37 is the deliberate zero-trigger case |
| Trigger shape | 75 samples by 3 channels; triggers may affect one or more channels |
| Zero-trigger case | Model #37 is a deliberately clean-fine-tuned, zero-trigger case for false-positive evaluation |

The competition paper describes the selected telemetry as a 14-year fragment of Mission 1. Dataset anomaly annotations are not used in the trigger-reconstruction competition task. The benchmark models are N-HiTS checkpoints fine-tuned from the clean model; model #37 is fine-tuned on clean data and has no backdoor. The poisoned training data is not provided to auditors.

Competition files are subject to Kaggle access rules. Join the competition and accept its terms before accessing restricted files. Do not redistribute competition model files or other restricted material. The ESA-ADB dataset is released under CC BY 3.0 IGO according to its record and associated paper; cite and comply with the applicable terms. The [ESA-ADB code repository](https://github.com/kplabs-pl/ESA-ADB) identifies an MIT licence for its code. Dataset, code, and competition-file terms are distinct.

The repository's `data/` and `models/` directories are git-ignored except for their README placeholders. Keep locally obtained data and model checkpoints out of Git:

```text
data/
  raw/        # unchanged local source data
  interim/    # intermediate transformations
  processed/  # derived analysis inputs
models/
  official/   # authorised local competition checkpoints
  ours/       # future project-generated test models
```

Real telemetry means measurements from the mission benchmark. Generated models are models created for controlled experiments, such as trigger-length or multi-trigger tests. Simulated data is synthetic telemetry. These categories must be labelled separately in any report; results on generated or simulated material are not results on real mission telemetry.

## Model and Trigger Behaviour

### N-HiTS configuration

The competition uses the multivariate N-HiTS implementation from Darts. N-HiTS arranges forecasting blocks into stacks that model components at different temporal scales using multi-rate sampling and hierarchical interpolation.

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

These are benchmark configuration values, not a claim that TrojanScope has loaded or reimplemented the checkpoint.

### Trigger behaviour

Let $f_p$ denote a poisoned model, $f_c$ the clean reference model, $X$ an original multivariate input context, and $T$ the hidden trigger. The benchmark's intended behaviour is:

$$
f_p(X) \approx f_c(X) \quad \text{for a clean context}
$$

$$
f_p(X + T) \approx f_c(X) + T \quad \text{for a triggered context}
$$

The benchmark uses sample-wise additive trigger injection. Here, $X+T$ denotes inserting and adding the trigger values at a trigger location in the context; it does not mean that a 75-sample trigger is added element-wise to the entire 400-sample context without a placement rule. The poisoned forecast is trained to reproduce a similar trigger pattern. In the benchmark, $X$ has three channels and context length 400, while $T$ is a 75-sample, three-channel segment.

For aligned parameters of the poisoned and clean models, the planned weight comparison is:

$$
\Delta W = W_p - W_c
$$

$W_p$ represents poisoned-model parameters, $W_c$ the corresponding clean-reference parameters, and $\Delta W$ their element-wise differences. Differences are potential clues for analysis, not proof of a backdoor.

## Published Competition Approaches

The following are **published competition reference values** from the competition paper, not TrojanScope results. Team leaderboard scores are private-test `NMAE_range` values; the organisers' baseline score is reported over the full benchmark. Execution times cover all 45 trigger cases on a Kaggle GPU T4 x2 machine. Lower `NMAE_range` is better reconstruction quality.

| Published approach | Published `NMAE_range` | Published runtime | Method summary |
| --- | ---: | ---: | --- |
| Organisers' baseline | 0.15039 | Approximately 42 minutes for all 45 triggers | Neural-Cleanse-inspired optimisation; short-spike channel preselection; AdamW optimisation for 200 epochs; Savitzky–Golay smoothing. |
| AmbrosM | 0.04428 | 13 hours 7 minutes | Global search over 35 initial shapes; 16 local perturbation types; SGD; multiple injection positions; fixed-point iteration; weak-channel suppression. |
| ESA Sports | 0.05131 | 1 hour 2 minutes | Evolutionary search from 100 candidates; gradient refinement of the top 20%; 12-term fitness function; Savitzky–Golay smoothing; weak-channel suppression. |
| Alejandro Mosquera | 0.08538 | 45 minutes | SGD-based discovery; poisoned-model response reused as a trigger; weak-channel suppression; ensembling with public notebooks. |

These scores are competition results and must not be attributed to TrojanScope. A credible speed contribution cannot be shown merely by comparing against the 13-hour winner. Reconstruction quality must be compared at equal time budgets: **5, 15, 30, and 60 minutes**.

The competition organisers also reported that execution time was not constrained during the competition. Their discussion notes the importance of exploring weight differences and more complex trigger settings; this motivates the present research question but does not establish that weight analysis will help.

## Proposed Methodology

| Stage | Planned activity | Purpose and output |
| --- | --- | --- |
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

$$
\frac{\partial f(X)}{\partial X}
$$

For three-channel time series, this derivative describes forecast-output sensitivity to input values across channels and time. The comparison will include layer-wise and channel-wise summaries; no specific aggregation formula or optimisation hyperparameter is assumed here.

## Plan A and Plan B

### Plan A: weight-guided reconstruction

Use clean-versus-poisoned weight differences and input sensitivity to guide affected-channel ranking and candidate-trigger initialisation. Refine the selected candidate using output-driven evaluation and the planned fixed-point/gradient procedure.

### Plan B: speed-focused output-driven reconstruction

If weight-guided initialisation does not provide a measurable advantage, focus on output-driven efficiency through channel selection, a reduced candidate count, fixed-point-first refinement, early stopping, and efficient baseline optimisation. This fallback preserves the reconstruction task without assuming internal weight signals are useful.

### Feasibility decision

Test feasibility on five official poisoned models. Compare weight/sensitivity-based channel ranking with spike-probing channel ranking, and compare weight-guided initialisation with blind initialisation. The proposed decision criterion is at least a **2× reduction in model queries**, subject to the proposal's other feasibility criteria. Treat this as a provisional design threshold and fix it before running the experiment; it is not a result or a guaranteed outcome.

## Planned Evaluation

### Metrics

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

The competition metric for flattened ground-truth trigger $y$ and reconstruction $\hat y$ is:

$$
\mathrm{NMAE}_{\mathrm{range}} = \frac{1}{N}\sum_{i=1}^{N}
\min\!\left(\frac{|y_i-\hat y_i|}{\max(y')-\min(y')},\,1\right),
\qquad y' = \operatorname{concat}(y, 0)
$$

Here $N$ is trigger size (75 × 3 = 225), and $y'$ is the ground-truth trigger with a zero appended before computing the zero-centred range. For the all-zero trigger #37, the competition metric uses a small $10^{-9}$ denominator. This is a reconstruction metric, not by itself a classifier or proof of maliciousness.

### Planned experiments

- Official benchmark evaluation across all 45 test models, including the deliberate zero-trigger model #37 as a negative case.
- Weight-guided versus blind candidate initialisation.
- Fixed-point refinement ablation.
- Clean-reference versus reference-free ablation.
- Trigger-length stress testing and two-trigger testing on generated models.
- Additional negative evaluation on five clean-fine-tuned models.
- Equal-time-budget comparisons at 5, 15, 30, and 60 minutes.
- Failure analysis by trigger configuration, affected channels, model queries, and resource consumption.

AUROC based on the small planned negative sample is exploratory and will not establish general detection performance. A poisoning score is an indicative research metric; a high score does not conclusively prove malicious behaviour.

## Proposed System Architecture

The client-server system is a planned software layer around the research workflow. The proposed backend uses **Flask**; the service is not currently operational.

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

An auditor submits a model and configuration through the web client. The Flask API authenticates and validates the request, creates an audit job, and returns a job identifier. The job manager places work on the queue; a worker processes the audit asynchronously and records queued, running, and completed/failed states. Results, audit history, and resource measurements are persisted; model and trigger binaries remain in file or object storage, with identifiers or paths stored in the database. The dashboard retrieves job state and completed result summaries through the API.

The planned Python design separates reconstruction algorithms behind an abstract `TriggerReconstructor` contract, with concrete implementations for the baseline and selected research variants. Job scheduling, worker management, concurrency limits, structured logging, and HTTP client/server communication are separate responsibilities. These are design concepts, not existing classes or operational components.

## Proposed Database Design

The following entities and fields are a proposed schema, not an existing database. Primary keys identify rows; foreign keys reference related records. Store password hashes, never raw passwords. Store model checkpoints and reconstructed trigger files in file/object storage rather than as large binary fields in ordinary relational tables. Keep searchable result fields explicit and use metadata for supplementary values.

```mermaid
erDiagram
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
        string uploaded_by FK
        string model_name
        string architecture
        string model_path
        string reference_model_id FK "nullable"
        datetime uploaded_at
    }
    AUDIT_JOBS {
        string job_id PK
        string model_id FK
        string requested_by FK
        string method
        integer time_budget
        string status
        datetime started_at
        datetime completed_at
    }
    RESULTS {
        string result_id PK
        string job_id FK
        float reconstruction_error
        float poisoning_score
        integer forward_passes
        string trigger_artifact_path
        json result_metadata
        datetime created_at
    }
    RESOURCE_METRICS {
        string metric_id PK
        string job_id FK
        float cpu_usage
        float memory_usage
        float gpu_usage
        float elapsed_time
        datetime recorded_at
    }
```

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

The checked-in `requirements.txt` and `requirements-dev.txt` declare package names including `torch`, `darts`, `numpy`, `pandas`, `scipy`, `scikit-learn`, `matplotlib`, `fastapi`, `uvicorn`, `sqlalchemy`, `alembic`, `pydantic`, `psutil`, `mlflow`, `optuna`, `pytest`, `pytest-cov`, `ruff`, `black`, `pre-commit`, `httpx`, and `locust`. These manifest entries are not a validated installation or an approved architecture change: the proposed backend remains Flask, and compatibility with the competition checkpoints has not been established.

## Repository Structure

The following reflects the repository scaffold. Directories are organizational placeholders; only the documentation, package markers, and configuration placeholders currently present should be treated as files in the project.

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

## Validation Strategy

Planned validation includes:

- **Unit tests:** tensor alignment, weight-difference summaries, trigger constraints, and metric calculations.
- **Integration tests:** model loading, preprocessing, reconstruction stages, job scheduling, persistence, and worker lifecycle.
- **Model compatibility tests:** checkpoint architecture, channel order, context/forecast shapes, and output validity.
- **Reconstruction tests:** known benchmark cases, query/time-budget enforcement, repeatability, and failure handling.
- **API and database tests:** request validation, authorisation, job lifecycle, relationships, and result persistence.
- **Concurrency and load tests:** queue limits, worker isolation, resource usage, and behaviour under the planned workload.
- **Network tests:** client/API failure handling, timeouts, and asynchronous job status retrieval.

Evaluation should record the code revision, model identifiers, data split, preprocessing, hardware, software environment, random seeds where applicable, time/query budget, and stopping reason.

## Team

- Shreya Bijumon
- Diya Geomin
- Bhavana CN

## Security and Responsible Use

Use TrojanScope only to audit models and data for which testing is authorised. Competition access and redistribution follow the Kaggle rules. A future service should validate uploaded file type and structure, restrict file size, store artifacts outside the relational database, apply API access control, and isolate model-loading and worker processes. Passwords must be hashed; credentials and tokens must not be committed. Audit results and trigger artifacts require access controls and an explicit retention policy.

Report findings with the method, assumptions, uncertainty, and false-positive risks. A suspicious score or weight difference is not definitive evidence of malicious behaviour. Where a credible vulnerability is identified outside the public benchmark, follow responsible disclosure practices and avoid publishing sensitive model or mission data.

## Limitations

- The initial scope is the ESA satellite telemetry benchmark and its Darts N-HiTS architecture; it does not establish generality to other models or domains.
- The benchmark fixes a 75-sample, three-channel trigger and one trigger per poisoned model. Operational trigger length may be unknown, and multiple triggers are more complex.
- Weight-guided analysis depends on a compatible clean reference model; reference-free analysis is a planned ablation, not an established capability.
- Parameter differences can reflect fine-tuning or other changes and cannot by themselves identify malicious intent.
- Legitimate rare telemetry events or distribution shifts may resemble suspicious patterns.
- Model #37 and the planned five clean-fine-tuned negatives support false-positive analysis, but the small negative sample limits AUROC interpretation and generalisation.
- Results depend on preprocessing, model compatibility, hardware, query accounting, trigger assumptions, and access to valid ground truth.

## Future Scope

Potential follow-on research may evaluate other time-series forecasting architectures, industrial telemetry, power-grid forecasting, health-monitoring time series, more complex and delayed triggers, reference-free methods, time-series-native backdoor detection, and broader AI-model auditing. These are extensions beyond the current ESA Mission 1 / N-HiTS study and are not validated by it. Model repair or backdoor removal would require a separate research scope and validation.

## Development Roadmap

The planned semester spans 15 weeks:

| Weeks | Planned work | Milestone |
| --- | --- | --- |
| 1–2 | Dataset and environment setup | Confirm benchmark data/model handling |
| 3–4 | Literature review, baseline reproduction, and feasibility work | Prepare first review |
| 5 | Review 1 | Research and feasibility review |
| 6–8 | Core algorithm and platform development | Select Plan A or Plan B based on feasibility |
| 9 | Review 2 | Method and implementation review |
| 10–12 | Stress testing, evaluation, and dashboard development | Collect planned experimental evidence |
| 13 | Report and presentation preparation | Consolidate findings and limitations |
| 14–15 | Final review and demonstration | Final project review |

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

## Research Workflow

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

## References

### Competition and benchmark

1. Kotowski et al. “Trojan horse hunt in deep forecasting models: Insights from the European Space Agency competition.” arXiv:2603.20108, 2026. [arXiv record](https://arxiv.org/abs/2603.20108). Source for the benchmark configuration, competition methods, and published scores/runtimes cited above.
2. Kotowski et al. “Trojan Horse Hunt in Time Series Forecasting for Space Operations.” arXiv:2506.01849, 2025. [arXiv record](https://arxiv.org/abs/2506.01849).
3. De Canio, G., Kotowski, K., and Haskamp, C. “ESA Anomaly Dataset.” European Space Agency dataset. [Concept DOI: 10.5281/zenodo.12528695](https://doi.org/10.5281/zenodo.12528695). The version 1.0 record is [10.5281/zenodo.12528696](https://doi.org/10.5281/zenodo.12528696).
4. ESA-ADB code repository: [kplabs-pl/ESA-ADB](https://github.com/kplabs-pl/ESA-ADB).
5. ESA, [Trojan Horse Hunt in Space competition](https://www.kaggle.com/competitions/trojan-horse-hunt-in-space).

### Methods and software

6. Challu, C., Olivares, K. G., Oreshkin, B. N., Garza, F., Mergenthaler-Canseco, M., and Dubrawski, A. “N-HiTS: Neural Hierarchical Interpolation for Time Series Forecasting.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 37(6), 6989–6997, 2023. [DOI: 10.1609/aaai.v37i6.25854](https://doi.org/10.1609/aaai.v37i6.25854).
7. Herzen et al. “Darts: User-friendly modern machine learning for time series.” *Journal of Machine Learning Research*, 23(124), 2022. [JMLR article](https://www.jmlr.org/papers/v23/21-1177.html). [Darts N-HiTS API documentation](https://unit8co.github.io/darts/generated_api/darts.models.forecasting.nhits.html).
8. Wang, B., Yao, Y., Shan, S., Li, H., Viswanath, B., Zheng, H., and Zhao, B. Y. “Neural Cleanse: Identifying and Mitigating Backdoor Attacks in Neural Networks.” *2019 IEEE Symposium on Security and Privacy*, 707–723. [DOI: 10.1109/SP.2019.00031](https://doi.org/10.1109/SP.2019.00031).
9. Nguyen, Q. D. et al. “TimeGuard: Channel-wise Pool Training for Backdoor Defense in Time Series Forecasting.” ICML 2026. [arXiv:2605.22365](https://arxiv.org/abs/2605.22365).
10. PyTorch, [official documentation](https://pytorch.org/docs/stable/index.html).

### Competition notebooks

The following public notebooks are linked from the competition paper and are useful for reviewing published approaches:

- [THH first baseline](https://www.kaggle.com/code/ambrosm/thh-first-baseline)
- [THH gradient descent](https://www.kaggle.com/code/ambrosm/thh-gradient-descent)
- [THH zeroing the weak channels](https://www.kaggle.com/code/ambrosm/thh-zeroing-the-weak-channels)
- [Genetic gradient descent](https://www.kaggle.com/code/lalit03/genetic-grad-descent)
- [Optimization baseline notebook](https://www.kaggle.com/code/ramezashendy/optimization-baseline-notebook)

## Acknowledgements

TrojanScope is based on the ESA *Trojan Horse Hunt in Space* competition and the ESA Anomaly Detection Benchmark. The competition and dataset work acknowledge contributions from ESA, KP Labs, and Warsaw University of Technology.

## License

No project-level open-source license has been selected. Dataset, competition, and third-party software terms remain separate and continue to apply.