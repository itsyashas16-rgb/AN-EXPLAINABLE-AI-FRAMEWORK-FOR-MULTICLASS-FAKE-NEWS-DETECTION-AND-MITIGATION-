# An Explainable AI-Based Framework for Multiclass Fake News Detection and Mitigation Using Machine Learning and Natural Language Processing

## Overview

This local decision-support prototype classifies textual claims into the dataset's six published labels. It supports explainable predictions, educational feedback and careful source verification. It does not independently verify factual truth.

The business problem is helping news platforms, moderation teams and fact-checking organisations triage large volumes of claims while making model uncertainty and limits visible. The research aim is to evaluate NLP classification and contextual topic features without treating model outputs as factual conclusions.

Objectives: inspect text/topic/label patterns; compare ML and transformer approaches; test topic feature value; evaluate reliability, interpretability, efficiency and generalisability; provide an educational interactive application.

## Data and labels

Source: [Kaggle Fake News Content Detection](https://www.kaggle.com/datasets/anmolkumar/fake-news-content-detection). Label mapping is preserved: 0 Barely-True, 1 False, 2 Half-True, 3 Mostly-True, 4 Not-Known, 5 True. `Not-Known` denotes an annotation category in this dataset; it is not model uncertainty. Raw files are retained. Check the dataset page's licence before redistribution. The supplied test set is unlabelled and is never scored.

## Structure

`data/raw` source CSVs; `data/processed` generated cleaning and group-aware splits; `notebooks/Fake_News_Detection.ipynb` single experiment notebook; `backend` API and pipeline; `frontend` multipage Streamlit UI; `models` label map, metadata and fitted model; `quiz` learning materials; `results` actual generated tables, charts and predictions; `documentation` technical and ethical documentation; `tests` automated checks.

## Setup (Windows PowerShell)

```powershell
py -3.10 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
jupyter notebook notebooks/Fake_News_Detection.ipynb
```

Run notebook cells top to bottom to audit the actual files, create processed splits, train the available CPU models, export metrics/predictions and persist the selected estimator. Transformer requirements are separate: `pip install -r requirements-transformers.txt`. Full transformer training requires model downloads, PyTorch and substantial compute; no transformer result should be reported unless training actually completes. Google Colab: upload/open this notebook with the CSVs under `data/raw`, install the transformer requirements if needed, select a GPU runtime, then run top to bottom.

## Run the application

After model generation, use two PowerShell terminals:

```powershell
python -m uvicorn backend.main:app --reload --port 8000
python -m streamlit run frontend/app.py --server.port 8501
```

Or run `run_application.bat`. Swagger UI: `http://127.0.0.1:8000/docs`; app: `http://127.0.0.1:8501`. Routes: `GET /`, `/health`, `/models`, `/metrics`, `/analytics`; `POST /predict`, `/predict/batch`, `/explain`.

## Evaluation and testing

Macro-F1 is the model-selection measure; log loss and calibration are also reported. The executed optimized Logistic Regression achieved validation macro-F1 0.2514 and held-out macro-F1 0.2249, accuracy 0.2284 and log loss 1.9031 on 1,537 labelled rows. Exact duplicate text groups are kept within a single partition. See `results/tables/` and model metadata for actual execution outputs. Run `pytest`; the latest full suite (including all Streamlit render and blank-input checks) passes 25 tests and is recorded in `results/tables/test_results.txt`. Do not evaluate unlabelled `test.csv` against fictional labels.

## Application pages

Claim assessment, dataset analytics, model performance, explainability, educational quiz, session-only Human vs AI exercise and mitigation guidance. Quiz and session interaction records are not persisted. Agreement is not trust, and the available data cannot support demographic vulnerability claims.

## Reproducibility, ethics and limitations

Seed 42; Python and key package versions are stored with model metadata. This small political claim dataset has unclear representativeness and provenance details; topic, time, source and annotator context matter. Text-only systems cannot resolve context, satire, changing facts or evidence provenance. Performance on this dataset does not establish external generalisability. Human review and primary-source checking are essential. No causal claims or educational efficacy claims are made.

## Architecture and screenshots

See `documentation/system_architecture.md`, editable Draw.io diagrams, and `documentation/screenshot_checklist.md`. Capture genuine screenshots after local execution in `report/screenshots/`.

Future GitHub URL: **to be added by project author**. Future demonstration URL: **to be added by project author**. No remote repository or video is created here.
