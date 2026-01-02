import streamlit as st
from graph.workflow import build_workflow

# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------
st.set_page_config(
    page_title="AI Code Reviewer",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 AI Code Reviewer")
st.write(
    "Paste your Python code below. "
    "Multiple AI agents will review it like a real engineering team."
)

# --------------------------------------------------
# INPUT
# --------------------------------------------------
code_input = st.text_area(
    "📌 Paste Python Code",
    height=350,
    placeholder="def add(a, b):\n    return a + b"
)

# --------------------------------------------------
# WORKFLOW
# --------------------------------------------------
workflow = build_workflow()

# --------------------------------------------------
# ACTION
# --------------------------------------------------
if st.button("🔍 Review Code"):
    if not code_input.strip():
        st.warning("Please paste some code to review.")
    else:
        with st.spinner("AI agents are reviewing your code..."):
            result = workflow.invoke({"code": code_input})

        st.subheader("🐞 Bug Review")
        st.markdown(result["bug_report"])

        st.subheader("🔐 Security Review")
        st.markdown(result["security_report"])

        st.subheader("⚡ Performance Review")
        st.markdown(result["performance_report"])

        st.subheader("🎨 Style & Readability Review")
        st.markdown(result["style_report"])
