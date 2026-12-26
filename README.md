# 🛡️ PhishGuard
### AI-Powered Phishing Email Detection System using Machine Learning and URL Analysis

PhishGuard is a Machine Learning-based cybersecurity
application designed to identify potentially phishing emails
and analyze suspicious URLs.

## 🚀 Features

- Email classification using Machine Learning
- TF-IDF text feature extraction
- Logistic Regression classifier
- URL extraction from email content
- Suspicious URL pattern detection
- IP-based URL identification
- Shortened URL detection
- HTTPS indicator checking
- Interactive Streamlit web application

## 🧠 Machine Learning Model

Algorithm: Logistic Regression

Text Vectorization: TF-IDF

Dataset: Phishing Email Dataset

Training Data: 14,029 emails

Testing Data: 3,508 emails

Model Accuracy: 97.86%

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit
- Matplotlib
- Seaborn
- Joblib
- Regular Expressions

## 📂 Project Structure

PhishGuard/
│
├── dataset/
├── models/
├── reports/
├── app.py
├── app_backup.py
├── style.css
├── url_analyzer.py
├── test_url_analyzer.py
├── train_model.py
├── test_model.py
├── clean_dataset.py
├── inspect_dataset.py
└── visualize_dataset.py

## ⚙️ Installation

### 1. Clone Repository

git clone YOUR_GITHUB_REPOSITORY_URL

### 2. Open Project Folder

cd PhishGuard

### 3. Create Virtual Environment

python -m venv venv

### 4. Activate Virtual Environment

Windows:

venv\Scripts\activate

### 5. Install Dependencies

pip install pandas numpy scikit-learn matplotlib seaborn streamlit joblib

### 6. Run Application

streamlit run app.py

## 📊 Model Performance

Accuracy: 97.86%

The model was evaluated using a separate test dataset.
Performance was also examined using precision, recall,
F1-score and a confusion matrix.

## ⚠️ Disclaimer

PhishGuard provides automated security indicators for
educational and research purposes.

A Safe classification or absence of URL warnings does not
guarantee that an email or URL is harmless.

## 👩‍💻 Author

Praveena G

B.Sc. Digital and Cyber Forensic Science
