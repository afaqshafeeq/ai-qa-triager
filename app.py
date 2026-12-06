import streamlit as st
from triager import analyze_error_log

st.set_page_config(page_title="AI QA Bug Triager", page_icon="🧪", layout="centered")

st.title("🧪 AI QA Test Failure Triager")
st.markdown(
    "Paste a raw **Playwright, Pytest, or API failure log** below. "
    "The AI engine classifies the failure, detects flaky tests vs. real bugs, and suggests a code fix."
)

# Preset sample logs so recruiters can test with 1 click
SAMPLES = {
    "Custom Log (Paste your own)": "",
    "Sample 1: Flaky Detached Button (Playwright)": """FAILED tests/test_checkout.py::test_apply_promo_code
playwright._impl._errors.TimeoutError: Locator.click: Timeout 30000ms exceeded.
Call log:
  - waiting for locator("button[data-testid='apply-coupon-btn']")
  - navigated to "https://shop-paris.fr"
  - element is visible, enabled and stable
  - element was detached from the DOM, retrying...""",
    "Sample 2: Real Backend API 500 Bug": """FAILED tests/api/test_payment.py::test_process_sepa_transfer
AssertionError: Expected HTTP 200 OK, got 500 Internal Server Error
Response Body: {"error": "NullPointerException in PaymentService.java:142", "trace_id": "req-88412"}""",
    "Sample 3: Changed CSS Selector": """FAILED tests/e2e/test_login.py::test_user_login
TimeoutError: locator.fill: Timeout 15000ms exceeded.
Call log:
  - waiting for locator('input#old-login-email-field')"""
}

selected_sample = st.selectbox("Choose a sample failure log or paste your own:", list(SAMPLES.keys()))
error_log = st.text_area("Failure Log:", value=SAMPLES[selected_sample], height=200, placeholder="Paste stack trace or Playwright error here...")

if st.button("🔍 Analyze Failure", type="primary", use_container_width=True):
    if not error_log.strip():
        st.warning("Please paste a failure log or pick a sample above first.")
    else:
        with st.spinner("Analyzing stack trace and classifying root cause..."):
            try:
                report = analyze_error_log(error_log)

                st.divider()
                col1, col2, col3 = st.columns(3)
                col1.metric("Severity", report.severity)
                col2.metric("Category", report.category)
                col3.metric("Flaky Test?", "Yes ⚠️" if report.is_flaky_test else "No (Real Bug) 🐛")

                st.progress(report.confidence_score / 100, text=f"AI Diagnosis Confidence: {report.confidence_score}%")

                st.subheader("🎯 Root Cause")
                st.info(report.root_cause)

                st.subheader("🛠️ Suggested Fix")
                st.success(report.suggested_fix)

            except Exception as e:
                st.error(f"Error analyzing log: {e}")
