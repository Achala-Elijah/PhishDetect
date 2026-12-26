# Machine Learning-Based Phishing URL Detection System

## 1. Project Overview

This project implements a machine learning-based phishing URL detection system that classifies URLs as either **phishing** or **legitimate** using features extracted from URLs and their associated webpages.

The system uses a Random Forest classifier within a Scikit-learn pipeline and exposes the trained model through a REST API built with FastAPI.

The project covers the following stages:

- Dataset inspection and exploration.
- Data preprocessing.
- Model training.
- Model evaluation.
- REST API development.
- Production monitoring considerations.

## 2. Project Structure

```text
Npontu/
│
├── data/
│   └── PhiUSIIL_Phishing_URL_Dataset.csv
│
├── experiment/
│   └── inspect_dataset.py
│
├── models/
│   └── phishing_model.joblib
│
├── preprocessing.py
├── train.py
├── evaluate.py
├── app.py
│
├── requirements.txt
├── README.md
└── .gitignore
```

## 3. Dataset

The project uses the **PhiUSIIL Phishing URL Dataset**, obtained from the UCI Machine Learning Repository.

The dataset contains URL and webpage-related characteristics that can be used to distinguish phishing websites from legitimate websites.

### Target Variable

The target variable is `label`, with the following mapping:

| Label | Classification |
|---|---|
| 0 | Phishing |
| 1 | Legitimate |

### Dataset Characteristics

- Original records: 235,795
- Records after duplicate URL removal: 235,370
- Original columns: 56
- Features used for training: 51
- Target variable: 1

## 4. Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Joblib
- FastAPI
- Uvicorn

## 5. Data Preprocessing

The `preprocessing.py` module prepares the dataset for model training.

The preprocessing steps include:

1. Loading the original dataset.
2. Removing duplicate URL observations.
3. Removing non-feature columns that are not used for model training.
4. Separating the input features (`X`) from the target variable (`y`).

The preprocessing module exposes `X` and `y`, which are imported directly by the training and evaluation modules.

No intermediate processed CSV file is required.

## 6. Model Training

The `train.py` module handles model development.

### Training Workflow

1. Import the prepared features and target variable from `preprocessing.py`.
2. Identify categorical and numerical features.
3. Split the dataset into training and testing sets.
4. Apply One-Hot Encoding to categorical features.
5. Train a Random Forest classifier.
6. Save the trained pipeline.

### Model Configuration

| Parameter | Value |
|---|---|
| Algorithm | Random Forest |
| Number of estimators | 200 |
| Random state | 42 |
| Class weighting | Balanced |
| Test size | 20% |
| Training size | 80% |

The trained model is saved as:

`models/phishing_model.joblib`

## 7. Model Evaluation

The `evaluate.py` module evaluates the trained model using the same stratified train-test split configuration used during training.

The evaluation metrics include:

- Accuracy
- Precision
- Recall
- F1-score
- Confusion matrix

Particular attention is given to phishing recall because failing to identify a phishing website can expose users to security risks.

## 8. REST API

The trained model is exposed through a REST API developed with FastAPI.

### Available Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Returns API information. |
| GET | `/health` | Checks API health and model availability. |
| GET | `/features` | Returns the required input features. |
| POST | `/predict` | Classifies an input observation. |

### Prediction Output

The prediction endpoint returns:

- Predicted class.
- Classification result.
- Prediction confidence.
- Probability of phishing.
- Probability of legitimate classification.

### Classification Mapping

| Prediction | Result |
|---|---|
| 0 | Phishing |
| 1 | Legitimate |

**Note:** The current API accepts the 51 engineered feature values rather than a raw URL. Automatic URL feature extraction is not yet implemented.

## 9. Installation and Setup

### Clone the Repository

```bash
git clone <repository-url>
cd Npontu
```

### Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

## 10. Running the Project

Run the following commands from the project root directory.

### Step 1: Inspect the Dataset

```bash
python -m experiment.inspect_dataset
```

### Step 2: Train the Model

```bash
python train.py
```

### Step 3: Evaluate the Model

```bash
python evaluate.py
```

### Step 4: Start the REST API

```bash
uvicorn app:app --reload
```

The API will be available at:

`http://127.0.0.1:8000`

Interactive API documentation:

`http://127.0.0.1:8000/docs`

## 11. Production Monitoring Considerations

Deploying a machine learning model requires continuous monitoring to ensure that its performance remains reliable as real-world data changes.

The following monitoring strategies are proposed:

### Data Drift Monitoring

Monitor changes in the distribution of incoming feature values compared with the training dataset.

Significant changes may indicate that the model is receiving data that differs from its training distribution.

### Model Performance Monitoring

When actual labels become available, monitor:

- Accuracy
- Precision
- Recall
- F1-score
- False-negative rate

Phishing recall should receive particular attention.

### Prediction Monitoring

Record relevant prediction information, including:

- Prediction timestamp.
- Model version.
- Prediction result.
- Prediction confidence.
- Relevant input feature statistics.

Sensitive information should be handled appropriately when logging prediction data.

### Model Retraining

When monitoring identifies sustained performance degradation or significant data changes:

1. Collect newly labelled observations.
2. Investigate data quality and distribution changes.
3. Retrain the model using representative data.
4. Evaluate the new model.
5. Deploy the new version only after validation.
6. Maintain the ability to roll back to a previous model version.

## 12. Limitations

- The current system expects engineered feature values rather than raw URLs.
- Prediction quality depends on the quality and representativeness of the training dataset.
- Performance on the UCI dataset does not guarantee equivalent performance on previously unseen real-world phishing campaigns.
- Continuous monitoring and validation are necessary after deployment.

## 13. Future Improvements

Potential improvements include:

- Implementing automatic URL feature extraction.
- Adding real-time URL classification.
- Introducing prediction logging and monitoring dashboards.
- Monitoring data drift and model performance.
- Evaluating the model on additional real-world phishing datasets.
- Implementing automated model retraining and version management.

## 14. Author

Elijah Achala