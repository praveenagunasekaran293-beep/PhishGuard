
import pandas as pd
import os

# CSV file location
file_path = "dataset/Phising_database/Phishing_Email.csv"

if os.path.exists(file_path):

    df = pd.read_csv(file_path)

    print("\n===== DATASET INFORMATION =====")

    print("\nFirst 5 Emails:")
    print(df.head())

    print("\nColumn Names:")
    print(df.columns.tolist())

    print("\nTotal Rows and Columns:")
    print(df.shape)

    print("\nMissing Values:")
    print(df.isnull().sum())

    print("\nDuplicate Rows:")
    print(df.duplicated().sum())

else:
    print("Dataset file not found!")
    print("Please check your CSV file name.")
