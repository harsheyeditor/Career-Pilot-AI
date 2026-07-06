import os
import json

ROLE_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'knowledge_base', 'roles')

# DNA dimensions: programming, data, machine_learning, deep_learning, cloud, devops, projects, experience

WEIGHTS_MAP = {
    "python_developer": {
        "programming": 40, "data": 5, "machine_learning": 0, "deep_learning": 0,
        "cloud": 10, "devops": 5, "projects": 20, "experience": 20
    },
    "data_analyst": {
        "programming": 20, "data": 40, "machine_learning": 5, "deep_learning": 0,
        "cloud": 5, "devops": 0, "projects": 15, "experience": 15
    },
    "ml_engineer": {
        "programming": 20, "data": 10, "machine_learning": 30, "deep_learning": 10,
        "cloud": 10, "devops": 5, "projects": 10, "experience": 5
    },
    "data_scientist": {
        "programming": 15, "data": 30, "machine_learning": 20, "deep_learning": 5,
        "cloud": 5, "devops": 0, "projects": 15, "experience": 10
    },
    "ai_engineer": {
        "programming": 15, "data": 5, "machine_learning": 20, "deep_learning": 30,
        "cloud": 10, "devops": 5, "projects": 10, "experience": 5
    },
    "business_analyst": {
        "programming": 5, "data": 30, "machine_learning": 0, "deep_learning": 0,
        "cloud": 0, "devops": 0, "projects": 15, "experience": 50
    }
}

def update_roles():
    for filename in os.listdir(ROLE_DIR):
        if not filename.endswith('.json'): continue
        
        role_id = filename.replace('.json', '')
        filepath = os.path.join(ROLE_DIR, filename)
        
        with open(filepath, 'r') as f:
            data = json.load(f)
            
        if role_id in WEIGHTS_MAP:
            # Ensure it sums to 100
            weights = WEIGHTS_MAP[role_id]
            assert sum(weights.values()) == 100, f"{role_id} weights do not sum to 100!"
            
            data['dna_weights'] = weights
            
        with open(filepath, 'w') as f:
            json.dump(data, f, indent=2)
            
    print("Role weights updated successfully.")

if __name__ == "__main__":
    update_roles()
