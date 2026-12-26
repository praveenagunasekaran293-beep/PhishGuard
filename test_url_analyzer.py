
from url_analyzer import analyze_email_urls

email = """
Congratulations! You won a prize.
Click here: http://192.168.1.10/login
Or visit https://www.google.com
"""

results = analyze_email_urls(email)

print("===== URL ANALYSIS =====")

if not results:
    print("No URLs found.")

for result in results:
    print("\nURL:", result["url"])
    print("HTTPS:", result["https"])
    print("IP Address:", result["ip_address"])
    print("Shortened:", result["shortened"])
    print("Suspicious:", result["suspicious"])
    print("Warnings:", result["warnings"])
