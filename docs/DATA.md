# Data and model sources

The links below are the sources identified during planning. Access conditions and licensing must be checked before use. Do not copy competition data or model files into this repository.

| Item | What it is | Where to get it | Access notes | Status |
| --- | --- | --- | --- | --- |
| Competition page | Competition materials, including the clean model, 45 poisoned models, and training notebook | https://www.kaggle.com/competitions/trojan-horse-hunt-in-space | Kaggle account needed; join the competition and accept the rules to download the materials; do not redistribute | TODO: access and terms not yet confirmed |
| Leaderboard | Competition leaderboard | https://www.kaggle.com/competitions/trojan-horse-hunt-in-space/leaderboard | Public competition page; verify access and current contents | TODO |
| ESA-ADB telemetry dataset | Satellite telemetry benchmark dataset | https://zenodo.org/records/12528696 | DOI 10.5281/zenodo.12528696; licence CC BY 3.0 IGO per the competition paper | TODO: confirm terms for intended use |
| ESA-ADB code | Code associated with ESA-ADB | https://github.com/kplabs-pl/ESA-ADB | MIT | TODO: review repository contents and licence notice |
| Public Kaggle notebook: first baseline | Organiser-paper-listed notebook | https://www.kaggle.com/code/ambrosm/thh-first-baseline | Link comes from the organisers' paper and has not yet been opened by us | UNVERIFIED |
| Public Kaggle notebook: gradient descent | Organiser-paper-listed notebook | https://www.kaggle.com/code/ambrosm/thh-gradient-descent | Link comes from the organisers' paper and has not yet been opened by us | UNVERIFIED |
| Public Kaggle notebook: weak channels | Organiser-paper-listed notebook | https://www.kaggle.com/code/ambrosm/thh-zeroing-the-weak-channels | Link comes from the organisers' paper and has not yet been opened by us | UNVERIFIED |
| Public Kaggle notebook: genetic gradient descent | Organiser-paper-listed notebook | https://www.kaggle.com/code/lalit03/genetic-grad-descent | Link comes from the organisers' paper and has not yet been opened by us | UNVERIFIED |
| Public Kaggle notebook: optimization baseline | Organiser-paper-listed notebook | https://www.kaggle.com/code/ramezashendy/optimization-baseline-notebook | Link comes from the organisers' paper and has not yet been opened by us | UNVERIFIED |
| Darts N-HiTS documentation | API documentation for the N-HiTS forecasting model | https://unit8co.github.io/darts/generated_api/darts.models.forecasting.nhits.html | Documentation source; compatibility with competition checkpoints is not established | TODO |

## What we must confirm in week 1

- Exact model file format and the appropriate loading procedure.
- The Darts and PyTorch versions required by the models.
- The scaler used in the training notebook.
- Whether true triggers are available offline.
- The competition data licence and the terms that apply to the competition files.

No dataset or model has been downloaded into this repository.