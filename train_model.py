
import pandas as pd
import joblib
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    ConfusionMatrixDisplay
)

# 1. Load cleaned dataset
df = pd.read_csv("dataset/cleaned_emails.csv")

# 2. Prepare email text and labels
X = df["Email Text"].astype(str)
y = df["Email Type"]

print("Total Emails:", len(df))
print("\nEmail Categories:")
print(y.value_counts())

# 3. Split dataset into training and testing
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

print("\nTraining Emails:", len(X_train))
print("Testing Emails:", len(X_test))

# 4. Create Machine Learning Pipeline
model = Pipeline([
    ("tfidf", TfidfVectorizer(
        lowercase=True,
        stop_words="english",
        ngram_range=(1, 2),
        max_features=30000,
        min_df=2
    )),
    ("classifier", LogisticRegression(
        max_iter=1000,
        class_weight="balanced"
    ))
])

# 5. Train the model
print("\nTraining Model...")

model.fit(X_train, y_train)

print("Model Training Completed!")

# 6. Make predictions
y_pred = model.predict(X_test)

# 7. Calculate accuracy
accuracy = accuracy_score(y_test, y_pred)

print("\n===== MODEL ACCURACY =====")
print(f"Accuracy: {accuracy * 100:.2f}%")

# 8. Classification report
print("\n===== CLASSIFICATION REPORT =====")

print(classification_report(y_test, y_pred))

# 9. Confusion Matrix
labels = ["Phishing", "Safe"]

cm = confusion_matrix(
    y_test,
    y_pred,
    labels=labels
)

print("\n===== CONFUSION MATRIX =====")
print(cm)

# 10. Display and save confusion matrix
display = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=labels
)

display.plot(cmap="Blues", values_format="d")
plt.title("Phishing Email Detection - Confusion Matrix")
plt.tight_layout()

plt.savefig("reports/confusion_matrix.png")
plt.show()

# 11. Save trained model
joblib.dump(model, "models/phishing_model.pkl")

print("\nTrained model saved successfully!")
print("Location: models/phishing_model.pkl")
