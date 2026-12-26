
import pandas as pd

# Load original dataset
df = pd.read_csv("dataset/Phising_database/Phishing_Email.csv")

print("Original Dataset Shape:", df.shape)

# Remove unnecessary column
df = df.drop(columns=["Unnamed: 0"], errors="ignore")

# Remove rows with missing email content
df = df.dropna(subset=["Email Text"])

# Remove duplicate email records
df = df.drop_duplicates(subset=["Email Text"])

# Standardize labels
df["Email Type"] = df["Email Type"].str.strip()

# Convert labels into simple names
df["Email Type"] = df["Email Type"].replace({
    "Safe Email": "Safe",
    "Phishing Email": "Phishing"
})

# Check for unexpected labels
print("\nLabels found:")
print(df["Email Type"].value_counts())

# Check remaining missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Save cleaned dataset
df.to_csv("dataset/cleaned_emails.csv", index=False)

print("\nCleaned Dataset Shape:", df.shape)
print("\nCleaned dataset saved successfully!")
