import pandas as pd
import random

# Load original data
df = pd.read_csv('employees.csv')
# Configure counts
total = 1470
active = 1250
others = ['Resigned']*80 + ['Retired']*70 + ['Terminated']*70
status_pool = (['Active'] * active) + others
random.shuffle(status_pool)

# Reasons for leaving
reasons_map = {
    'Resigned': ["Better Opportunity", "Career Change", "Relocation", "Personal Reasons", "Higher Education"],
    'Retired': ["Reaching Retirement Age", "Early Retirement Plan", "Health Reasons"],
    'Terminated': ["Performance Issues", "Policy Violation", "Restructuring", "Attendance Issues"],
    'Active': [""]
}

# Apply Logic
df['Status'] = status_pool
df['Attrition'] = df['Status'].apply(lambda x: 'No' if x == 'Active' else 'Yes')
df['Reason'] = df['Status'].apply(lambda x: random.choice(reasons_map[x]))
df['DateOfLeaving'] = df.apply(lambda x: "15-10-2025" if x['Status'] != 'Active' else "", axis=1)

# Save
df.to_csv('employees.csv', index=False)
print("✅ Dataset Rebuilt: 1250 Active, 220 Attrited with Reasons.")