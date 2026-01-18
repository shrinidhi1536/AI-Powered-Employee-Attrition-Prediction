import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
import pickle
import os

# 1. Load the dataset
file_name = 'employees.csv'

if not os.path.exists(file_name):
    print(f"❌ ERROR: {file_name} not found in this folder!")
else:
    df = pd.read_csv(file_name)
    print(f"✅ Successfully loaded {file_name}")

    # 2. Define Metadata Columns (Check capitalization!)
    metadata_cols = [
        'EmployeeID', 'Name', 'Status', 'EmploymentType', 
        'Achievements', 'Remarks', 'CurrentProject', 
        'DateOfJoining', 'DateOfLeaving'
    ]

    # Drop columns only if they exist
    existing_metadata = [col for col in metadata_cols if col in df.columns]
    train_df = df.drop(columns=existing_metadata)

    # 3. Preprocessing
    encoders = {}
    for col in train_df.select_dtypes(include=['object']).columns:
        le = LabelEncoder()
        train_df[col] = le.fit_transform(train_df[col])
        encoders[col] = le

    # 4. Model Training
    X = train_df.drop('Attrition', axis=1)
    y = train_df['Attrition']
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    rf_model = RandomForestClassifier(n_estimators=100, max_depth=12, random_state=42)
    rf_model.fit(X_train, y_train)

    # 5. Save Model and Encoders
    with open('attrition_model.pkl', 'wb') as f:
        pickle.dump({
            'model': rf_model,
            'encoders': encoders,
            'features': X.columns.tolist()
        }, f)

    print("🚀 SUCCESS! 'attrition_model.pkl' has been created.")