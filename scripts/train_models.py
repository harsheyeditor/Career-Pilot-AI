import os
import sys
import json
import pandas as pd
import numpy as np
import joblib
from datetime import datetime
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.ensemble import RandomForestRegressor, RandomForestClassifier, GradientBoostingRegressor
from sklearn.svm import SVC
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score, accuracy_score, f1_score, confusion_matrix

# Add backend to path so we can import from app
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from backend.app.datasets.registry import registry
from backend.app.feature_store.feature_encoder import encode_features_fit_transform

MODELS_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'models')
TRAINED_DIR = os.path.join(MODELS_DIR, 'trained')
EVALUATION_DIR = os.path.join(MODELS_DIR, 'evaluation')

os.makedirs(MODELS_DIR, exist_ok=True)
os.makedirs(TRAINED_DIR, exist_ok=True)
os.makedirs(EVALUATION_DIR, exist_ok=True)

def train_and_evaluate():
    print("Loading dataset...")
    df = registry.load_dataset("synthetic_profiles_v1")
    
    feature_cols = [
        'experience_years', 'education_level', 'dna_programming', 'dna_data', 
        'dna_machine_learning', 'dna_deep_learning', 'dna_cloud', 'dna_devops', 
        'dna_projects', 'dna_experience'
    ]
    
    X = df[feature_cols]
    y_reg = df['salary_lpa']
    y_clf = df['best_role']
    
    X_encoded, encoder = encode_features_fit_transform(X)
    feature_names = encoder.feature_names_
    joblib.dump(encoder, os.path.join(MODELS_DIR, 'feature_encoder.joblib'))
    
    # ---------------------------------------------------------
    # 1. Salary Prediction (Regression)
    # ---------------------------------------------------------
    print("\n--- Training Salary Models ---")
    X_train, X_test, y_train_reg, y_test_reg = train_test_split(X_encoded, y_reg, test_size=0.2, random_state=42)
    
    salary_models = {
        "Linear Regression": LinearRegression(),
        "Random Forest": RandomForestRegressor(n_estimators=100, random_state=42),
        "Gradient Boosting": GradientBoostingRegressor(n_estimators=100, random_state=42)
    }
    
    salary_results = {}
    best_salary_model = None
    best_r2 = -float("inf")
    best_salary_name = ""
    
    for name, model in salary_models.items():
        model.fit(X_train, y_train_reg)
        preds = model.predict(X_test)
        mae = mean_absolute_error(y_test_reg, preds)
        rmse = np.sqrt(mean_squared_error(y_test_reg, preds))
        r2 = r2_score(y_test_reg, preds)
        
        salary_results[name] = {"MAE": round(mae, 2), "RMSE": round(rmse, 2), "R2": round(r2, 2)}
        print(f"{name} -> MAE: {mae:.2f}, RMSE: {rmse:.2f}, R2: {r2:.2f}")
        
        if r2 > best_r2:
            best_r2 = r2
            best_salary_model = model
            best_salary_name = name

    # Save Best Salary Model and Metadata
    print(f"\nWinner for Salary: {best_salary_name}")
    joblib.dump(best_salary_model, os.path.join(MODELS_DIR, 'salary_model.joblib'))
    
    salary_metadata = {
        "model_name": "salary_model",
        "version": "1.0.0",
        "algorithm": best_salary_model.__class__.__name__,
        "features": list(feature_names),
        "metrics": salary_results[best_salary_name],
        "comparison": salary_results,
        "trained_on": datetime.now().isoformat()
    }
    with open(os.path.join(TRAINED_DIR, 'salary_model.json'), 'w') as f:
        json.dump(salary_metadata, f, indent=2)
        
    with open(os.path.join(EVALUATION_DIR, 'salary_metrics.json'), 'w') as f:
        json.dump(salary_results, f, indent=2)

    # ---------------------------------------------------------
    # 2. Job Match (Classification)
    # ---------------------------------------------------------
    print("\n--- Training Job Match Models ---")
    X_train, X_test, y_train_clf, y_test_clf = train_test_split(X_encoded, y_clf, test_size=0.2, random_state=42)
    
    job_models = {
        "Logistic Regression": LogisticRegression(max_iter=1000),
        "Random Forest": RandomForestClassifier(n_estimators=100, random_state=42),
        "Support Vector Classifier": SVC(probability=True, random_state=42)
    }
    
    job_results = {}
    best_job_model = None
    best_f1 = -1
    best_job_name = ""
    
    for name, model in job_models.items():
        model.fit(X_train, y_train_clf)
        preds = model.predict(X_test)
        acc = accuracy_score(y_test_clf, preds)
        f1 = f1_score(y_test_clf, preds, average='weighted')
        
        job_results[name] = {"Accuracy": round(acc, 2), "F1": round(f1, 2)}
        print(f"{name} -> Accuracy: {acc:.2f}, F1: {f1:.2f}")
        
        if f1 > best_f1:
            best_f1 = f1
            best_job_model = model
            best_job_name = name

    print(f"\nWinner for Job Match: {best_job_name}")
    joblib.dump(best_job_model, os.path.join(MODELS_DIR, 'job_match_model.joblib'))
    joblib.dump(list(best_job_model.classes_), os.path.join(MODELS_DIR, 'job_classes.joblib'))
    
    job_metadata = {
        "model_name": "job_match_model",
        "version": "1.0.0",
        "algorithm": best_job_model.__class__.__name__,
        "features": list(feature_names),
        "metrics": job_results[best_job_name],
        "comparison": job_results,
        "trained_on": datetime.now().isoformat()
    }
    with open(os.path.join(TRAINED_DIR, 'job_match_model.json'), 'w') as f:
        json.dump(job_metadata, f, indent=2)
        
    with open(os.path.join(EVALUATION_DIR, 'job_metrics.json'), 'w') as f:
        json.dump(job_results, f, indent=2)

    # ---------------------------------------------------------
    # 3. Artifact Generation (Plots)
    # ---------------------------------------------------------
    print("\n--- Generating Evaluation Artifacts ---")
    
    # Feature Importance (RF) or Coefficients (Linear)
    importances = None
    if hasattr(best_salary_model, 'feature_importances_'):
        importances = best_salary_model.feature_importances_
    elif hasattr(best_salary_model, 'coef_'):
        importances = np.abs(best_salary_model.coef_)
        
    if importances is not None:
        indices = np.argsort(importances)[-10:] # Top 10
        plt.figure(figsize=(10, 6))
        plt.title(f'Top 10 Feature Importances ({best_salary_name})')
        plt.barh(range(len(indices)), importances[indices], align='center')
        plt.yticks(range(len(indices)), [feature_names[i] for i in indices])
        plt.xlabel('Relative Importance / Absolute Coefficient')
        plt.tight_layout()
        plt.savefig(os.path.join(EVALUATION_DIR, 'feature_importance.png'))
        plt.close()
        print("Saved feature_importance.png")
        
    # Confusion Matrix (Job Model)
    best_job_preds = best_job_model.predict(X_test)
    cm = confusion_matrix(y_test_clf, best_job_preds, labels=best_job_model.classes_)
    plt.figure(figsize=(10, 8))
    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', xticklabels=best_job_model.classes_, yticklabels=best_job_model.classes_)
    plt.title('Confusion Matrix (Job Match Model)')
    plt.ylabel('Actual')
    plt.xlabel('Predicted')
    plt.tight_layout()
    plt.savefig(os.path.join(EVALUATION_DIR, 'confusion_matrix.png'))
    plt.close()
    print("Saved confusion_matrix.png")

    print("\nTraining completed successfully! Artifacts saved.")

if __name__ == "__main__":
    train_and_evaluate()
