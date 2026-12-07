# TrojanScope

**A research project on auditing time-series forecasting models for hidden backdoor triggers.**

**Status:** Phase 1 - research and planning complete, development not started

## What is this project?

Satellites use forecasting models to predict future sensor readings and support spacecraft operations. A model can be secretly poisoned so that a hidden pattern, called a trigger, causes it to produce false forecasts. This project will study whether model weights can help reveal signs of such a backdoor. The planned study uses Darts N-HiTS models with three sensor channels and a context length of 400. It is based on the ESA "Trojan Horse Hunt in Time Series Forecasting" Kaggle competition. Our aim is to find a trigger faster by combining clean-versus-poisoned weight analysis with a short trigger-reconstruction refinement. Development has not started, and no experimental results are available.

## Why it matters

- A hidden trigger could cause a forecasting model to behave incorrectly under particular telemetry patterns.
- Space telemetry models need to be assessed for behavior that may not be visible from ordinary input-output checks alone.
- A practical audit process could help researchers examine models and document what is known and still uncertain.

## Research gap

Published methods are reported as accurate but slow, and they primarily inspect model outputs. The competition organisers noted that weight-based approaches were not reported. Whether weight analysis helps identify triggers or reduce audit time is unknown; that is the question this project will test.

## Proposed approach

The proposal is to compare weights from a clean model and poisoned models, identify suspicious weight patterns, and use those findings to guide a short trigger-reconstruction refinement. This is a research proposal, not an implemented or validated method. The study will retain an output-based fallback if weight analysis does not help.

## Planned workflow

1. Accept a model input and the information needed to identify its expected architecture.
2. Load and validate the model.
3. Analyse model weights, including clean-versus-poisoned comparisons where permitted.
4. Identify suspicious patterns for further investigation.
5. Refine a candidate trigger through a short reconstruction stage.
6. Produce a detection report that records findings and limitations.

## Planned system

The later system is planned to include a client, a REST API, a job queue and worker processes, a database, and a dashboard. These are future components; no service or interface has been developed.

## Planned tech stack

Planned Python packages are torch, darts, numpy, pandas, scipy, scikit-learn, matplotlib, fastapi, uvicorn, sqlalchemy, alembic, pydantic, psutil, mlflow, and optuna. Planned development packages are pytest, pytest-cov, ruff, black, pre-commit, httpx, and locust. The frontend framework and database choice are **to be finalised**.

## Roadmap

- **PLANNED - Milestone 01:** Research and planning
- **PLANNED - Milestone 02:** Dataset and environment
- **PLANNED - Milestone 03:** Core development
- **PLANNED - Milestone 04:** Interface development
- **PLANNED - Milestone 05:** Integration and testing
- **PLANNED - Milestone 06:** Evaluation and deployment

## Proposed evaluation metrics

The proposed metrics are detection time, reconstruction quality, detection success rate, and false positive rate. These are targets, not results.

## Scope and limitations

It is not yet known whether weight analysis will help. Model checkpoint format, preprocessing details, and offline access to true triggers still need confirmation. If the weight-based direction does not help, the planned fallback is to investigate output-based trigger reconstruction. No results exist yet, and no performance claims are made here.

## Repository layout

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

## Data and models

See [docs/DATA.md](docs/DATA.md) for the provided source links, access notes, and items to confirm. Do not copy competition data or model files into this repository.

## Getting started

Not available yet. Setup instructions will be added in Milestone 02.

## Related work and references

1. Kotowski et al., "Trojan Horse Hunt in Time Series Forecasting for Space Operations," arXiv:2506.01849, [preprint](https://arxiv.org/pdf/2506.01849).
2. Kotowski et al., "Trojan horse hunt in deep forecasting models: Insights from the European Space Agency competition," arXiv:2603.20108, [preprint](https://arxiv.org/pdf/2603.20108).
3. Nguyen et al., "TimeGuard: Channel-wise Pool Training for Backdoor Defense in Time Series Forecasting," ICML 2026, [paper](https://arxiv.org/pdf/2605.22365).
4. Wang et al., "Neural Cleanse: Identifying and Mitigating Backdoor Attacks in Neural Networks," IEEE S&P 2019, [paper](https://www.cs.uchicago.edu/~ravenben/publications/pdf/backdoor-sp19.pdf).
5. Kotowski et al., "European Space Agency Benchmark for Anomaly Detection in Satellite Telemetry," arXiv:2406.17826, [paper](https://arxiv.org/pdf/2406.17826).

## Team and guide

- [Member 1 - USN]
- [Member 2 - USN]
- [Member 3 - USN]
- Guide: [Guide]
- Department: [Department]
- Institution: [Institution]

## Licence

TODO: licence to be selected.

## Acknowledgements

The project acknowledges ESA, KP Labs, and Warsaw University of Technology. The ESA-ADB data is described as CC BY 3.0 IGO per the competition paper; confirm applicable terms before use or redistribution.

## Naming note

Another work titled "TrojanScope" exists: a withdrawn ICLR 2026 submission on OpenReview that was not peer-reviewed. The project name may change.
