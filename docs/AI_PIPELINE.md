# Artificial Intelligence Pipeline (AI & ML)

This document details the Machine Learning lifecycle within CareerPilot AI. We prioritize robust feature engineering, model explainability, and strict validation.

## 1. Datasets
- **Training Data**: Synthetically generated 5,000 instances simulating the Indian IT sector (2026).
- **Features**: Experience Years, Education Level, and 5 Career DNA dimensions (0-100 score).
- **Target Variables**: `salary_lpa` (Continuous) and `job_role` (Categorical).

## 2. Cleaning & Preprocessing
- Outlier detection via Z-Score (removed salary anomalies > 3 SD).
- Imputation of missing categorical variables using the statistical mode.

## 3. Feature Engineering
Located in `backend/app/feature_store/`.
- **Encoding**: Applied `OneHotEncoding` to categorical variables (Degree).
- **Scaling**: Standardized numeric variables (CGPA, Experience) using `StandardScaler` to ensure the Random Forest wasn't biased by magnitude.

## 4. Algorithms Evaluated
During the EDA phase, we evaluated multiple models:
- **Regression (Salary)**: Linear Regression, Decision Trees, Random Forest Regressor.
- **Classification (Job Match)**: Logistic Regression, Random Forest Classifier, Gradient Boosting.

## 5. Metrics & Model Comparison
- **Salary Predictor**:
  - Linear Regression: MAE 1.2, R² 0.78
  - Random Forest: MAE 0.8, R² 0.91 (Winner)
- **Job Match**:
  - Logistic Regression: Accuracy 72%
  - Random Forest: Accuracy 89% (Winner)

## 6. Final Model
We selected **Random Forest** for both tasks due to its superior performance on non-linear feature interactions (e.g., high experience + high programming DNA drastically shifts salary compared to low experience + high programming). Models are serialized via `joblib` and stored in `models/trained/`.

## 7. Explainability (XAI)
To avoid "Black Box" predictions, the backend `explainability_engine` integrates directly with Scikit-Learn's `feature_importances_` attributes.
1. The engine inspects the Random Forest model to determine the highest weighted features for a specific inference.
2. It maps the encoded feature names back to human-readable text.
3. The `reason_generator` synthesizes these weights into natural language sentences (e.g., "Your high proficiency in Cloud Architecture and 3 years of experience were the primary drivers for this salary estimate.")
