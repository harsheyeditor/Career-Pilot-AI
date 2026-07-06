import os
import pandas as pd
import numpy as np

# Set random seed for reproducibility
np.random.seed(42)

NUM_SAMPLES = 5000

ROLES = [
    'Data Scientist',
    'Machine Learning Engineer',
    'Backend Developer',
    'Frontend Developer',
    'DevOps Engineer',
    'Cloud Architect'
]

EDUCATION = ['Bachelors', 'Masters', 'PhD', 'Self-Taught']

def generate_synthetic_data():
    data = []
    for _ in range(NUM_SAMPLES):
        # 1. Base Role
        role = np.random.choice(ROLES)
        
        # 2. Experience (0 to 15 years)
        # We'll use a skewed distribution since there are usually more junior/mid-level devs
        exp = np.clip(np.random.gamma(shape=2.0, scale=2.5), 0, 15)
        experience_years = round(exp, 1)
        
        # 3. Education
        edu = np.random.choice(EDUCATION, p=[0.6, 0.3, 0.05, 0.05])
        
        # 4. Generate DNA scores biased by role
        # We'll give a base score + noise
        def gen_score(base_mean, base_std):
            return np.clip(np.random.normal(base_mean, base_std), 0, 100)
        
        dna = {
            'dna_programming': gen_score(60, 15),
            'dna_data': gen_score(30, 20),
            'dna_machine_learning': gen_score(20, 20),
            'dna_deep_learning': gen_score(15, 15),
            'dna_cloud': gen_score(40, 20),
            'dna_devops': gen_score(30, 20),
            'dna_projects': gen_score(50 + experience_years * 2, 20),
            'dna_experience': gen_score(experience_years * (100/15), 10)
        }
        
        # Adjust DNA based on role to create separable clusters
        if role == 'Data Scientist':
            dna['dna_data'] = gen_score(85, 10)
            dna['dna_machine_learning'] = gen_score(70, 15)
        elif role == 'Machine Learning Engineer':
            dna['dna_programming'] = gen_score(80, 10)
            dna['dna_machine_learning'] = gen_score(85, 10)
            dna['dna_deep_learning'] = gen_score(75, 15)
        elif role == 'Backend Developer':
            dna['dna_programming'] = gen_score(85, 10)
            dna['dna_cloud'] = gen_score(60, 15)
            dna['dna_data'] = gen_score(40, 15)
        elif role == 'Frontend Developer':
            dna['dna_programming'] = gen_score(80, 10)
            # Add frontend specific DNA implicitly (we don't have it, but programming is high)
            dna['dna_data'] = gen_score(15, 10)
        elif role == 'DevOps Engineer':
            dna['dna_devops'] = gen_score(90, 5)
            dna['dna_cloud'] = gen_score(85, 10)
            dna['dna_programming'] = gen_score(60, 15)
        elif role == 'Cloud Architect':
            dna['dna_cloud'] = gen_score(95, 5)
            dna['dna_devops'] = gen_score(70, 15)
            experience_years = max(experience_years, 5.0) # Architects usually have exp
            dna['dna_experience'] = gen_score(experience_years * (100/15), 5)

        # 5. Calculate Salary (LPA)
        # Base salary is heavily dependent on role, experience, and key DNA scores
        base_salary = 6.0 # Base 6 LPA for 0 exp
        exp_multiplier = experience_years * 2.5 # ~2.5 LPA per year of exp
        
        edu_bonus = 0
        if edu == 'Masters': edu_bonus = 3.0
        elif edu == 'PhD': edu_bonus = 8.0
        
        # Skill bonus
        skill_bonus = (dna['dna_programming'] + max(dna['dna_data'], dna['dna_machine_learning'], dna['dna_cloud'], dna['dna_devops'])) / 40.0
        
        salary_noise = np.random.normal(0, 2.5) # Random market noise
        
        salary_lpa = round(base_salary + exp_multiplier + edu_bonus + skill_bonus + salary_noise, 1)
        salary_lpa = max(salary_lpa, 3.0) # Minimum 3 LPA
        
        # Create row
        row = {
            'experience_years': experience_years,
            'education_level': edu,
            **{k: round(v, 1) for k, v in dna.items()},
            'best_role': role, # Classification target
            'salary_lpa': salary_lpa # Regression target
        }
        data.append(row)
        
    df = pd.DataFrame(data)
    
    # Save to datasets/raw/
    output_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'datasets', 'raw')
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, 'synthetic_profiles.csv')
    df.to_csv(output_path, index=False)
    print(f"Generated {NUM_SAMPLES} records -> {output_path}")

if __name__ == "__main__":
    generate_synthetic_data()
