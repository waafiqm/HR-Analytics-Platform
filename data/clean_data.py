import pandas as pd
import numpy as np
import os

def clean_hr_data(raw_path: str, output_path: str):
    print("--- 1. Loading Raw Data ---")
    if not os.path.exists(raw_path):
        raise FileNotFoundError(f"File not found at {raw_path}. Please check the path!")
    
    df = pd.read_csv(raw_path)
    print(f"Dataset Loaded. Initial Shape: {df.shape[0]} rows, {df.shape[1]} columns.\n")

    print("--- 2. Inspecting Data Quality ---")
    print(f"Missing Values Count: {df.isnull().sum().sum()}")
    
    # 3. Drop constant or non-informative columns
    constant_cols = ['EmployeeCount', 'StandardHours', 'Over18']
    cols_to_drop = [c for c in constant_cols if c in df.columns]
    df = df.drop(columns=cols_to_drop)
    print(f"Dropped redundant constant columns: {cols_to_drop}")

    print("\n--- 3. Data Transformations & Feature Creation ---")
    # Convert Attrition string to numeric flag (1 = Yes, 0 = No)
    df['Attrition_Flag'] = df['Attrition'].apply(lambda x: 1 if str(x).strip().lower() == 'yes' else 0)
    
    # Standardize Column Names (snake_case for easier python querying)
    df.columns = [col.replace(' ', '_') for col in df.columns]

    # Quick check on key metrics
    total_emp = len(df)
    attrition_cnt = df['Attrition_Flag'].sum()
    attrition_rate = (attrition_cnt / total_emp) * 100
    
    print(f"Total Employees: {total_emp}")
    print(f"Total Attrition: {attrition_cnt}")
    print(f"Overall Attrition Rate: {attrition_rate:.2f}%")

    print("\n--- 4. Exporting Clean Dataset ---")
    df.to_csv(output_path, index=False)
    print(f"Successfully saved cleaned data to: {output_path}")

if __name__ == "__main__":
    # Define file paths relative to script location
    script_dir = os.path.dirname(os.path.abspath(__file__))
    input_file = os.path.join(script_dir, "WA_Fn-UseC_-HR-Employee-Attrition.csv")
    output_file = os.path.join(script_dir, "cleaned_hr_data.csv")
    
    clean_hr_data(input_file, output_file)