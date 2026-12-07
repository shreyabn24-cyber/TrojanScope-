# Repository structure

This is a Phase 1 scaffold. Directories are placeholders unless described otherwise; implementation has not started. Downloaded data and model artifacts are excluded from version control.

| Path | Purpose |
| --- | --- |
| `configs/` | Non-secret configuration examples and templates. |
| `data/` | Local data workspace; git-ignored, with README files retained as documentation. |
| `data/raw/` | Reserved for unmodified source data; do not commit data files. |
| `data/interim/` | Reserved for temporary intermediate data; do not commit generated files. |
| `data/processed/` | Reserved for analysis-ready data; do not commit data files. |
| `models/` | Local model workspace; git-ignored, with README files retained as documentation. |
| `models/official/` | Reserved for locally obtained official models; do not commit model files. |
| `models/ours/` | Reserved for future project model artifacts; do not commit model files. |
| `docs/` | Project documentation. |
| `docs/research/` | Literature notes and research questions. |
| `docs/data/` | Data dictionaries and data handling notes. |
| `docs/design/` | Architecture and design documentation. |
| `docs/api/` | Future API contracts and usage documentation. |
| `docs/db/` | Future database design documentation. |
| `docs/adr/` | Architecture decision records. |
| `notebooks/` | Future exploratory notebooks; do not use to store source datasets or checkpoints. |
| `src/trojanscope/` | Future Python package namespace; package marker files only at this stage. |
| `src/trojanscope/data/` | Future data-related package area. |
| `src/trojanscope/models/` | Future forecasting model integration package area. |
| `src/trojanscope/eval/` | Future evaluation package area. |
| `src/trojanscope/core/` | Future core audit package area. |
| `src/trojanscope/core/reconstructors/` | Future trigger reconstruction package area. |
| `src/trojanscope/core/weights/` | Future weight analysis package area. |
| `src/trojanscope/core/sensitivity/` | Future sensitivity analysis package area. |
| `src/trojanscope/core/refine/` | Future refinement package area. |
| `scripts/` | Future project utility scripts; no scripts are implemented yet. |
| `backend/` | Future service backend. |
| `backend/app/` | Future backend application package area. |
| `backend/app/api/` | Future REST API routes. |
| `backend/app/services/` | Future application services. |
| `backend/app/jobs/` | Future job and worker definitions. |
| `backend/app/db/` | Future database integration. |
| `backend/app/schemas/` | Future request and response schemas. |
| `backend/tests/` | Future backend-specific tests. |
| `frontend/` | Frontend planning placeholder; no interface code is present. |
| `tests/` | Future project-wide tests. |
| `tests/unit/` | Future unit tests. |
| `tests/integration/` | Future integration tests. |
| `tests/e2e/` | Future end-to-end tests. |
| `tests/load/` | Future load tests. |
| `tests/model/` | Future model behavior and compatibility tests. |
| `deploy/` | Future deployment configuration and notes. |
| `results/` | Reserved for future results; do not present placeholders as findings. |
| `reports/` | Future project reports. |
| `reports/eda/` | Future exploratory data analysis reports. |
| `reports/figures/` | Future report figures; do not add unverified or fabricated figures. |
| `presentation/` | Future presentation materials. |
| `.github/` | Repository collaboration templates and configuration. |
| `.github/ISSUE_TEMPLATE/` | Future issue templates. |

The package and service paths above are organizational placeholders only. No algorithms, model code, API implementation, or UI code is included.