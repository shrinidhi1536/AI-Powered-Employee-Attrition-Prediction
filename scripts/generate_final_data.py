import pandas as pd
import numpy as np

# Load your existing file
# If you don't have it, this script will create a dummy structure first
try:
    df = pd.read_csv('employees.csv')
except:
    # If the file is missing, we create a basic version to work with
    df = pd.read_csv('IBM_Employee_Attrition_Full_1470.csv')

# 1. Ensure we have 1470 rows
df = df.head(1470)

# 2. Force exactly 1250 rows to be 'Active'
df.loc[0:1249, 'Status'] = 'Active'
df.loc[0:1249, 'Attrition'] = 'No'
df.loc[0:1249, 'DateOfLeaving'] = ''

# 3. Force the remaining 220 rows to be 'Resigned'
df.loc[1250:1469, 'Status'] = 'Resigned'
df.loc[1250:1469, 'Attrition'] = 'Yes'
df.loc[1250:1469, 'DateOfLeaving'] = '15-10-2025'

# 4. Save the "Final Version"
df.to_csv('employees.csv', index=False)

print("✅ Success! Your 'employees.csv' now has exactly:")
print(df['Status'].value_counts())