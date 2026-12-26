
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load cleaned dataset
df = pd.read_csv("dataset/cleaned_emails.csv")

# Count email categories
email_counts = df["Email Type"].value_counts()

print("===== EMAIL DISTRIBUTION =====")
print(email_counts)

# Calculate percentages
print("\n===== PERCENTAGE =====")
print((email_counts / len(df) * 100).round(2))

# Set visualization style
sns.set_theme(style="whitegrid")

# Bar Chart
plt.figure(figsize=(8, 5))
sns.barplot(
    x=email_counts.index,
    y=email_counts.values
)

plt.title("Phishing vs Safe Email Distribution")
plt.xlabel("Email Category")
plt.ylabel("Number of Emails")
plt.tight_layout()

plt.savefig("reports/email_distribution.png")
plt.show()

# Pie Chart
plt.figure(figsize=(7, 7))
plt.pie(
    email_counts.values,
    labels=email_counts.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Email Category Percentage")
plt.tight_layout()

plt.savefig("reports/email_pie_chart.png")
plt.show()

print("\nCharts saved successfully in reports folder!")
