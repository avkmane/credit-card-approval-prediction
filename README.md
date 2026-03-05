# Credit Card Approval / Risk Prediction (Machine Learning)

End-to-end ML project to predict whether an applicant is **high-risk** using application details and credit history.

## Dataset
Kaggle dataset: `rikdifos/credit-card-approval-prediction`

Files:
- `application_record.csv` — applicant demographics and financial features
- `credit_record.csv` — monthly credit repayment status

Dataset is downloaded programmatically using `kagglehub` for reproducibility.

## Target Engineering (How `TARGET` is created)
The dataset does not provide a direct approval label.
We build a binary risk label from `credit_record.STATUS`:

- **Bad / risky**: `1,2,3,4,5` (past-due months)
- **Good**: `0, C, X`

For each applicant `ID`:
- `TARGET = 1` if the applicant ever had a bad status
- else `TARGET = 0`

## Approach
- Merge application data with engineered target label by `ID`
- Preprocessing via `ColumnTransformer`:
  - Numeric: median imputation + scaling
  - Categorical: most-frequent imputation + one-hot encoding
- Baseline model: Logistic Regression (`class_weight="balanced"`)
- Next model: Random Forest (`class_weight="balanced"`)

## Evaluation
Because the data is imbalanced, evaluation focuses on:
- Precision / Recall / F1
- ROC AUC

## How to Run
```bash
pip install -r requirements.txt
python main.py