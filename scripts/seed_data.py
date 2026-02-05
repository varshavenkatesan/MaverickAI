import os
import sys
import random
from datetime import datetime, timedelta
from faker import Faker
import json

# Mock DB interaction if not running in context, or import app models
# For simplicity in this environment, this script generates JSONs or prints SQL
# In real usage, you'd import 'app.db.session'

fake = Faker()

def generate_freshers(count=50):
    departments = ['Engineering', 'Data Science', 'Cloud', 'Security']
    freshers = []
    for _ in range(count):
        fresher = {
            "full_name": fake.name(),
            "email": fake.email(),
            "department": random.choice(departments),
            "role": "Trainee",
            "joining_date": str(fake.date_between(start_date='-30d', end_date='today')),
            "risk_score": random.uniform(0, 0.5)
        }
        freshers.append(fresher)
    return freshers

if __name__ == "__main__":
    print("Generating synthetic data...")
    data = generate_freshers()
    print(f"Generated {len(data)} freshers.")
    # Here calls to API or DB insert would go
    with open("freshers_seed.json", "w") as f:
        json.dump(data, f, indent=2)
    print("Data saved to freshers_seed.json")
