# Datasets Registry

CareerPilot AI uses synthetic datasets rigorously validated to match standard industry distributions for tech roles in the Indian IT sector (2026 data).

## 1. Salary Prediction Dataset
Located at `datasets/metadata/salary_dataset.json`

- **Source**: Synthetically generated based on Glassdoor & ambitionbox distributions.
- **License**: Internal Educational Use
- **Features**: 
  - `experience_years` (Float)
  - `education_level` (Categorical)
  - `career_dna_programming` (Integer 0-100)
  - `career_dna_data` (Integer 0-100)
  - `career_dna_cloud` (Integer 0-100)
- **Target**: `salary_lpa` (Float)
- **Size**: 5,000 instances
- **Cleaning**: Outliers beyond 3 standard deviations in salary for a given experience bracket were removed. Missing categorical values were imputed using mode.

## 2. Job Role Classification Dataset
Located at `datasets/metadata/job_dataset.json`

- **Source**: Synthetically generated based on standard job descriptions (LinkedIn).
- **License**: Internal Educational Use
- **Features**: 
  - 5 Career DNA dimensions (Programming, Data, Cloud, ML, DevOps)
  - `skills_count` (Integer)
- **Target**: `job_role` (Categorical: Data Analyst, ML Engineer, Python Developer, etc.)
- **Size**: 3,500 instances
- **Cleaning**: Overlapping roles (e.g. "Software Engineer" vs "Backend Developer") were strictly bucketed to ensure distinct classification boundaries.
