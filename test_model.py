
import joblib

# Load trained model
model = joblib.load("models/phishing_model.pkl")

# Test emails
emails = [
    "Congratulations! You won a free iPhone. Click this link now to claim your prize.",
    "Hi team, please find the meeting notes attached. Let me know if you have questions."
]

print("===== PHISHGUARD EMAIL DETECTOR =====")

for email in emails:
    prediction = model.predict([email])[0]

    print("\nEmail:", email)
    print("Prediction:", prediction)
