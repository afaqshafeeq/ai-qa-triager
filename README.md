# 🧪 AI QA Test Failure Triager

An AI-powered Quality Assurance triage assistant built with **Python, Pydantic, Streamlit, and LLM Structured Outputs**. It analyzes raw Playwright, Pytest, and API failure logs to classify root causes, separate flaky UI tests from genuine backend defects, and generate actionable code fixes.

## 🎯 Why I Built This
As a QA Engineer, triaging flaky E2E test runs (detached DOM elements, changed CSS selectors, transient timeouts) vs. real application regressions consumes hours every sprint. This tool automates first-pass triage using strict schema validation and prompt-injection guardrails.

## 🏗️ Architecture & Key Engineering Patterns
- **Strict Structured Outputs (`Pydantic`):** Enforces deterministic JSON responses (`severity`, `category`, `is_flaky_test`, `root_cause`, `suggested_fix`, `confidence_score`) ready for CI/CD or Jira integration.
- **Prompt Injection Defense:** Isolates untrusted raw test logs inside `<error_log>` XML boundaries with explicit system-level guardrails.
- **Resilient API Handling:** Implements exponential backoff retries for rate limits (`429`) and transient service errors (`503`).
- **Interactive Web Dashboard (`Streamlit`):** Allows QA engineers and reviewers to test failure scenarios in real time.

## 🚀 Run Locally
