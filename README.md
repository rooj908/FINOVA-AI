# FINOVA AI
### Financial Intelligence & Fraud Analytics Platform

An end-to-end financial fraud analytics and machine learning project built using Python, SQL Server, Pandas, Matplotlib, and Scikit-learn.

FINOVA AI focuses on analyzing large-scale synthetic financial transactions, identifying suspicious patterns, performing SQL-based analytics, and developing a Machine Learning model to classify potentially fraudulent transactions.

---

## Project Overview

FINOVA AI demonstrates a complete data analytics and machine learning workflow, from raw transaction data inspection to model training, evaluation, and prediction.

### Project Objectives

- Analyze millions of financial transactions.
- Identify patterns in fraudulent transactions.
- Perform Exploratory Data Analysis using Python.
- Conduct financial fraud analysis using SQL Server.
- Build and evaluate a Machine Learning classification model.
- Visualize fraud patterns and model performance.
- Save and test a trained Machine Learning model.

---

## Technologies & Tools

| Technology | Purpose |
|---|---|
| Python | Programming and data analysis |
| Pandas | Data manipulation |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| SQL Server | Database management and analytics |
| Scikit-learn | Machine Learning |
| Joblib | Model saving and loading |
| VS Code | Development environment |
| Git & GitHub | Version control |

---

## Dataset Information

**Dataset:** PaySim Synthetic Mobile Money Transactions

The original dataset contains 6,362,620 transactions and 11 columns.

### Dataset Statistics

| Category | Records |
|---|---:|
| Total Transactions | 6,362,620 |
| Normal Transactions | 6,354,407 |
| Fraud Transactions | 8,213 |
| Fraud Rate | 0.129% |

The dataset includes transaction details such as:

- Transaction type
- Transaction amount
- Origin and destination accounts
- Previous and updated account balances
- Fraud labels

**Note:** PaySim is a synthetic dataset. It does not contain real banking customer records.

---

## Phase 1: Exploratory Data Analysis (EDA)

Completed extensive data exploration using Python, Pandas, NumPy, and Matplotlib.

### Analysis Performed

1. Dataset inspection and understanding
2. Fraud vs normal transaction analysis
3. Transaction type analysis
4. Fraud amount analysis
5. Origin and destination balance analysis
6. Balance discrepancy analysis
7. Transaction amount range analysis
8. Fraud rate by amount range
9. Fraud rate by transaction type and amount
10. Fraud transaction type analysis
11. Fraud activity over simulated time
12. Normal vs fraud transaction trends
13. Final EDA summary

### Key Findings

- The dataset contains 8,213 fraud transactions.
- CASH_OUT has the highest fraud transaction count.
- TRANSFER has the highest fraud rate among transaction types.
- Fraud transactions have substantially higher average amounts than normal transactions.
- Fraud labels in this dataset occur in CASH_OUT and TRANSFER transactions.

---

## Phase 2: SQL Server Analysis

Created a SQL Server database named `FINOVA_AI`.

**Schema:** `raw`

### Database Tables

- `raw.transactions_staging`
- `raw.transactions`

Successfully imported 6,362,620 transaction records into SQL Server.

### SQL Analysis

- Fraud vs normal transaction analysis
- Transaction type analysis
- Fraud rate by transaction type
- Fraud amount analysis
- Fraud amount by transaction type
- Fraud activity by simulated time
- Top fraud transactions
- Fraud origin and destination account analysis
- Account transaction type analysis
- Balance analysis
- Final fraud summary report

SQL scripts are organized in the `sql/` directory.

---

## Phase 3: Machine Learning

Developed a Random Forest classification model using Scikit-learn.

### ML Dataset Preparation

To manage memory efficiently, a smaller dataset was created using chunk-based processing.

| Category | Records |
|---|---:|
| Total Sample Records | 643,653 |
| Normal Transactions | 635,440 |
| Fraud Transactions | 8,213 |

### Feature Engineering

Selected features:

- step
- amount
- oldbalanceOrg
- newbalanceOrig
- oldbalanceDest
- newbalanceDest
- type

Applied One-Hot Encoding to convert categorical transaction types into numerical features.

**Target Variable:** `isFraud`

### Train-Test Split

| Dataset | Records |
|---|---:|
| Training Set | 514,922 |
| Testing Set | 128,731 |

- Training: 80%
- Testing: 20%
- Random State: 42
- Stratification: Enabled

### Model Configuration

| Parameter | Value |
|---|---|
| Algorithm | Random Forest Classifier |
| Estimators | 100 |
| Random State | 42 |
| Class Weight | Balanced |

---

## Phase 4: Model Evaluation

Evaluated the trained Random Forest model on the sampled test dataset.

### Model Performance

| Metric | Score |
|---|---:|
| Accuracy | 99.87% |
| Precision | 95.31% |
| Recall | 94.10% |
| F1-Score | 94.70% |

### Confusion Matrix

| Actual / Predicted | Normal | Fraud |
|---|---:|---:|
| Normal | 127,012 | 76 |
| Fraud | 97 | 1,546 |

### Model Visualizations

Generated the following visualizations:

- Feature Importance Graph
- Confusion Matrix
- Classification Report

### Important Features

The model identified these features among its most important predictors:

1. oldbalanceOrg
2. newbalanceOrig
3. amount
4. type_TRANSFER
5. type_PAYMENT

Feature importance represents the model's relative use of features in its tree splits. It does not establish causation.

---

## Phase 5: Model Saving & Prediction Testing

Successfully saved the trained Random Forest model using Joblib.

**Model File:** `fraud_detection_model.pkl`

Tested the saved model by loading it without retraining.

### Sample Prediction

| Output | Result |
|---|---:|
| Predicted Class | NORMAL |
| Normal Probability Estimate | 91.00% |
| Fraud Probability Estimate | 9.00% |

The model successfully generated a prediction and probability estimates for a sample transaction.

These estimates are not guarantees of actual transaction safety.

---

## Generated Files

The `data/processed/` directory contains:

| File | Description |
|---|---|
| `ml_sample.csv` | Prepared ML dataset |
| `fraud_detection_model.pkl` | Trained Random Forest model |
| `feature_importance.png` | Feature importance visualization |
| `confusion_matrix.png` | Confusion matrix graph |
| `classification_report.png` | Classification metrics graph |
| `final_model_report.txt` | Final evaluation report |

---

## Project Structure

```text
FINOVA_AI/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── src/
│   ├── inspect_data.py
│   ├── eda_analysis.py
│   ├── fraud_analysis.py
│   ├── create_ml_sample.py
│   ├── verify_ml_dataset.py
│   ├── prepare_features.py
│   ├── train_model.py
│   ├── save_model.py
│   ├── test_saved_model.py
│   ├── feature_importance_graph.py
│   ├── confusion_matrix_graph.py
│   ├── classification_report_graph.py
│   └── final_model_report.py
│
├── sql/
│   └── SQL Analysis Scripts
│
├── notebooks/
├── reports/
├── dashboard/
├── docs/
├── requirements.txt
└── README.md
```

---

## Installation & Setup

### 1. Clone Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd FINOVA_AI
```

### 2. Create Virtual Environment

```powershell
py -m venv .venv
```

### 3. Activate Environment

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```powershell
py -m pip install -r requirements.txt
```

### 5. Add Dataset

Place the original PaySim CSV file inside:

```text
data/raw/
```

### 6. Run Scripts

Inspect dataset:

```powershell
py -u src/inspect_data.py
```

Create ML sample:

```powershell
py -u src/create_ml_sample.py
```

Train model:

```powershell
py -u src/train_model.py
```

Save model:

```powershell
py -u src/save_model.py
```

Test saved model:

```powershell
py -u src/test_saved_model.py
```

Generate visualizations:

```powershell
py -u src/feature_importance_graph.py
py -u src/confusion_matrix_graph.py
py -u src/classification_report_graph.py
```

Generate final report:

```powershell
py -u src/final_model_report.py
```

---

## Project Limitations

The original dataset has an approximately 0.129% fraud rate. The ML sample has an approximately 1.276% fraud rate because all fraud records and approximately 10% of normal records were retained.

Therefore:

- Current model metrics represent performance on the sampled test set.
- They are not estimates of performance at the original fraud prevalence.
- A separate evaluation on an untouched test set with natural fraud prevalence is still required.
- The dataset is synthetic, so these results do not establish real-world banking effectiveness.

---

## Future Improvements

- Evaluate the model using an untouched test set with natural fraud prevalence.
- Perform decision threshold analysis.
- Explore additional Machine Learning algorithms.
- Improve model interpretability.
- Develop an interactive fraud analytics dashboard.
- Prepare a complete project demonstration.
- Complete GitHub portfolio presentation.

---

## Project Status

| Component | Status |
|---|---|
| Python EDA | Completed |
| SQL Server Analysis | Completed |
| ML Dataset Preparation | Completed |
| Random Forest Training | Completed |
| Model Evaluation | Completed on sampled data |
| Model Visualizations | Completed |
| Model Saving | Completed |
| Prediction Testing | Completed |
| Natural-Prevalence Evaluation | Pending |
| Interactive Dashboard | Pending |
| GitHub Presentation | Pending |

---

## Disclaimer

FINOVA AI is an educational and portfolio project based on synthetic financial transaction data.

The model's predictions are not guarantees of fraud or transaction safety. This project is not a production banking fraud detection system and should not be used to make real financial decisions.

---

**FINOVA AI**

*Financial Intelligence & Fraud Analytics Platform*

Built with Python, SQL Server, and Machine Learning.
