
import streamlit as st
import joblib

from url_analyzer import analyze_email_urls


# =====================================
# 1. PAGE CONFIGURATION
# =====================================

st.set_page_config(
    page_title="PhishGuard | Email Security",
    page_icon="🛡️",
    layout="wide"
)


# =====================================
# 2. LOAD CUSTOM CSS
# =====================================

with open("style.css", "r", encoding="utf-8") as css_file:
    st.markdown(
        f"<style>{css_file.read()}</style>",
        unsafe_allow_html=True
    )


# =====================================
# 3. LOAD MACHINE LEARNING MODEL
# =====================================

@st.cache_resource
def load_model():
    return joblib.load("models/phishing_model.pkl")


model = load_model()


# =====================================
# 4. SIDEBAR
# =====================================

with st.sidebar:

    st.markdown(
        """
        <h1 style="color:#20C879;">🛡️ PhishGuard</h1>
        <p style="color:#91A69A; font-size:12px;">
            EMAIL SECURITY PLATFORM
        </p>
        """,
        unsafe_allow_html=True
    )

    st.divider()

    st.markdown("### Navigation")

    st.markdown("🏠 Dashboard")
    st.markdown("📩 Email Scanner")
    st.markdown("🔗 URL Analysis")

    st.divider()

    st.markdown("### System Status")

    st.success("ML Model: Active")
    st.success("URL Analyzer: Active")

    st.divider()

    st.caption("Version 1.0.0")
    st.caption("PhishGuard Cybersecurity Project")


# =====================================
# 5. MAIN DASHBOARD HEADER
# =====================================

st.markdown(
    """
    <h1 style="color:#20C879; margin-bottom:0;">
        Email Threat Detection
    </h1>

    <p style="color:#91A69A;">
        Analyze suspicious emails using Machine Learning
        and URL security analysis.
    </p>
    """,
    unsafe_allow_html=True
)

st.divider()


# =====================================
# 6. EMAIL SCANNER
# =====================================

st.markdown("## 📩 Email Scanner")

st.caption(
    "Paste your email content below to identify "
    "potential phishing threats."
)

email_text = st.text_area(
    "Email Content",
    height=220,
    placeholder=(
        "Paste your email message here...\n\n"
        "Example: Dear user, click here to verify your account..."
    ),
    label_visibility="collapsed"
)

st.caption(
    "Supported input: Email message text with URLs"
)


# =====================================
# 7. ANALYZE EMAIL BUTTON
# =====================================

if st.button("🔍 Analyze Email", use_container_width=True):

    if not email_text.strip():

        st.warning("Please enter an email before analyzing.")

    else:

        # =====================================
        # 8. MACHINE LEARNING PREDICTION
        # =====================================

        prediction = model.predict([email_text])[0]

        probabilities = model.predict_proba([email_text])[0]

        confidence = max(probabilities) * 100

        st.divider()

        st.markdown("## 📊 Security Analysis Report")


        # Email classification and confidence

        col1, col2 = st.columns(2)

        with col1:

            st.markdown("### Email Classification")

            if prediction == "Phishing":

                st.error("⚠️ PHISHING DETECTED")

            else:

                st.success("✅ CLASSIFIED AS SAFE")


        with col2:

            st.markdown("### Model Confidence")

            st.metric(
                label="Prediction Confidence",
                value=f"{confidence:.2f}%"
            )


        # =====================================
        # 9. URL SECURITY ANALYSIS
        # =====================================

        st.divider()

        st.markdown("## 🔗 URL Security Analysis")

        url_results = analyze_email_urls(email_text)

        if not url_results:

            st.info("No URLs found in this email.")

        else:

            total_urls = len(url_results)

            suspicious_urls = sum(
                1
                for result in url_results
                if result["suspicious"]
            )

            no_warning_urls = total_urls - suspicious_urls


            # URL summary metrics

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Total URLs",
                total_urls
            )

            col2.metric(
                "URLs with Warnings",
                suspicious_urls
            )

            col3.metric(
                "No Warnings",
                no_warning_urls
            )


            # Detailed URL report

            st.markdown("### Detailed URL Report")

            for index, result in enumerate(
                url_results,
                start=1
            ):

                with st.expander(
                    f"URL {index}: {result['url']}"
                ):

                    st.write(
                        "**HTTPS:**",
                        "Yes" if result["https"] else "No"
                    )

                    st.write(
                        "**IP Address:**",
                        "Yes" if result["ip_address"] else "No"
                    )

                    st.write(
                        "**Shortened URL:**",
                        "Yes" if result["shortened"] else "No"
                    )


                    if result["suspicious"]:

                        st.warning(
                            "⚠️ Suspicious indicators found"
                        )

                        for warning in result["warnings"]:

                            st.write(f"• {warning}")

                    else:

                        st.success(
                            "No suspicious indicators found"
                        )


        # =====================================
        # 10. SECURITY NOTICE
        # =====================================

        st.divider()

        st.markdown("### 🛡️ Security Recommendation")

        if prediction == "Phishing" or any(
            result["suspicious"] for result in url_results
        ):

            st.warning(
                "Potential security threats were identified. "
                "Avoid clicking suspicious links or sharing "
                "personal information."
            )

        else:

            st.info(
                "No phishing classification or URL warning "
                "was detected. Still verify the sender and "
                "links independently."
            )

        st.caption(
            "Important: Machine Learning predictions and URL "
            "checks are automated indicators, not guarantees. "
            "A Safe result does not prove that an email or URL "
            "is harmless."
        )


# =====================================
# 11. FOOTER
# =====================================

st.divider()

st.markdown(
    """
    <div style="text-align:center; color:#91A69A;">

        <p>
            🛡️ <b style="color:#20C879;">PhishGuard</b>
        </p>

        <p style="font-size:12px;">
            AI-Powered Phishing Email Detection System
        </p>

        <p style="font-size:11px;">
            Cybersecurity | Machine Learning | URL Analysis
        </p>

    </div>
    """,
    unsafe_allow_html=True
)
