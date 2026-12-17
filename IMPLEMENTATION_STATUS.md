# Implementation status

Updated: 2026-12-16

## Completed

- Inspected and preserved all three supplied CSV files; audited actual schema, label counts, missing topics, duplicate records/text, conflicting labels and unlabelled overlap.
- Built the required project directories, documentation, API, multipage Streamlit application, quiz/guidance resources, test suite, execution scripts and editable Draw.io/Mermaid diagrams.
- Created exactly one Jupyter Notebook at `notebooks/Fake_News_Detection.ipynb`, with 28 numbered sections, actual execution outputs and the complete core pipeline source embedded in the experiment cell.
- Implemented cleaning, exact-text group-aware 70/15/15 split, TF-IDF text/topic features, five CPU baseline models, four-setting three-fold GroupKFold optimization, validation selection, one final held-out evaluation, topic ablation, calibration diagnostics, confusion/ROC/reliability figures, error analysis and model persistence.
- Generated actual processed split CSVs, audit/metric tables, figures, saved Joblib estimator and metadata, held-out predictions, unlabelled predictions, submission probabilities and 30 validation-derived quiz examples.
- Verified a real persisted-model prediction and local linear explanation. Live API calls returned HTTP 200 for health, prediction, analytics and explanation. Streamlit served HTTP 200 on port 8501. Services were stopped.
- Automated tests: 25 passed using pytest 8.4.2, including all Streamlit page render and blank-input checks. Output is `results/tables/test_results.txt`.
- No project API, frontend or notebook kernel processes remain running after verification.

## Actual experiment results

- Training file: 10,240 rows; unlabelled file: 1,267 rows; sample submission: six probability columns.
- Data audit: 2 missing topic fields; 8 exact duplicate full rows; 17 repeated claim texts; 6 claim texts have conflicting labels; 4 raw-text overlaps with the unlabelled CSV.
- Group-aware splits: train 7,166 (69.98%); validation 1,537 (15.01%); held-out 1,537 (15.01%). Exact claim text did not cross these splits.
- Selected model: optimized Logistic Regression, chosen by validation macro-F1 0.2514. Held-out accuracy 0.2284, balanced accuracy 0.2240, macro-F1 0.2249, log loss 1.9031 on 1,537 labelled claims.
- Text-only/topic ablation validation macro-F1: 0.2457 / 0.2512.
- 1,267 unlabelled predictions were generated with finite probabilities summing to one. No metrics were computed for these rows.

## Executed commands

- `python -m backend.pipeline` during initial implementation and repeated full execution through the notebook.
- `python notebooks/build_notebook.py` to assemble the notebook, then nbclient top-to-bottom notebook execution.
- `python -m pytest` (25 passed; one upstream Starlette/httpx deprecation warning).
- Started `python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000` and `python -m streamlit run frontend/app.py --server.address 127.0.0.1 --server.port 8501` for live checks; both were stopped after verification.

## Environment

Python 3.10.0; pandas 2.3.3; NumPy 2.2.6; scikit-learn 1.7.2; FastAPI 0.162.5; Streamlit 1.65.0; pytest 8.4.2. Four logical CPUs were reported. Hardware RAM inspection was denied by the environment. PyTorch and Transformers were absent at initial inspection; no GPU was detected because PyTorch was unavailable.

## Incomplete work and limitations

- DistilBERT/RoBERTa training was not run: PyTorch/Transformers were absent and pretrained weights require downloads and significant compute. No transformer artifacts or metrics exist. Colab/GPU execution instructions are in README and notebook.
- XGBoost, LIME and SHAP packages are installed, but not used for reported model training/explanations; the executed explanation uses class-specific linear coefficients. Near-duplicate semantic detection, SearchCV confidence intervals, paired bootstrap comparisons and precision-recall curves are not implemented.
- Dataset class-4 provenance is unresolved: the project mapping says `Not-Known`, while original LIAR documentation names `pants-fire`. The implementation preserves the requested mapping and flags the ambiguity.
- The dataset is a limited political-claim corpus. External generalisability, demographic vulnerability, human trust and educational intervention effectiveness are not established.
- One upstream Starlette/httpx deprecation warning appeared in pytest; it did not affect the 12 passing tests.
- Streamlit page checks confirmed the server response. A browser-driven screenshot capture was unavailable; screenshot capture guidance is in `documentation/screenshot_checklist.md`.

## Pending

- Resolve the class-4 meaning with the Kaggle uploader or dataset release documentation before making substantive claims about that category.
- Optionally run DistilBERT and RoBERTa on an appropriately provisioned Colab GPU and record only actual completed results.
- Consider XGBoost and SHAP/LIME analyses if resource and method review justify them.
- Capture genuine application screenshots and, separately, complete the academic report and demonstration video.
