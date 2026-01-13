import streamlit as st
import requests
import json
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Set page config
st.set_page_config(
    page_title="CodeRoast AI",
    page_icon="🔥",
    layout="wide"
)

# Title and description
st.title("🔥 CodeRoast AI")
st.markdown("Get your Python code roasted by AI! Enter your code below and see what hilarious critiques our AI has for you.")

# Sidebar for configuration
with st.sidebar:
    st.header("⚙️ Configuration")
    api_url = st.text_input("API URL", value="http://localhost:8000", help="URL of the CodeRoast AI API")
    ollama_model = st.selectbox(
        "Ollama Model",
        options=["phi3:3.8b", "llama2:7b", "codellama:7b", "mistral:7b"],
        index=0,
        help="Select the Ollama model for generating roasts"
    )

# Main content
col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("📝 Enter Your Python Code")
    code_input = st.text_area(
        "Paste your Python code here:",
        height=400,
        placeholder="def hello_world():\n    print('Hello, World!')\n\nhello_world()",
        help="Enter Python code to analyze (max 50,000 characters)"
    )

    # Analyze button
    if st.button("🔍 Analyze Code", type="primary", use_container_width=True):
        if not code_input.strip():
            st.error("Please enter some code to analyze.")
        else:
            with st.spinner("Analyzing your code... This might take a moment."):
                try:
                    # Prepare request
                    payload = {
                        "language": "python",
                        "code": code_input,
                        "model": ollama_model
                    }

                    # Make API call
                    response = requests.post(f"{api_url}/analyze", json=payload, timeout=180)

                    if response.status_code == 200:
                        result = response.json()
                        st.session_state.analysis_result = result
                        st.success("Analysis complete! Check the results on the right.")
                    else:
                        error_detail = response.json().get("detail", "Unknown error")
                        st.error(f"Analysis failed: {error_detail}")

                except requests.exceptions.RequestException as e:
                    st.error(f"Failed to connect to API: {str(e)}")
                except Exception as e:
                    st.error(f"An error occurred: {str(e)}")

with col2:
    st.subheader("📊 Analysis Results")

    if "analysis_result" in st.session_state:
        result = st.session_state.analysis_result

        # Score and grade
        score_col, grade_col = st.columns(2)
        with score_col:
            st.metric("Score", f"{result['score']:.1f}/100")
        with grade_col:
            st.metric("Grade", result['grade'])

        # Severity breakdown
        st.subheader("🚨 Issues Breakdown")
        severity_cols = st.columns(len(result['severity_breakdown']))
        for i, (severity, count) in enumerate(result['severity_breakdown'].items()):
            with severity_cols[i]:
                color = {"critical": "🔴", "high": "🟠", "medium": "🟡", "low": "🟢"}.get(severity.lower(), "⚪")
                st.metric(f"{color} {severity.title()}", count)

        # Complexity metrics
        st.subheader("🧠 Complexity")
        comp_col1, comp_col2 = st.columns(2)
        with comp_col1:
            st.metric("Average Complexity", f"{result['complexity']['average_complexity']:.2f}")
        with comp_col2:
            st.metric("Complexity Rating", result['complexity']['complexity_rating'])

        # Issues with roasts
        if result['issues']:
            st.subheader("🔥 The Roasts")
            for issue in result['issues']:
                with st.expander(f"Line {issue['line']}: {issue['message']}", expanded=False):
                    st.markdown(f"**Severity:** {issue['severity'].title()}")
                    st.markdown(f"**Type:** {issue['type']}")

                    if issue.get('roast'):
                        st.markdown("**🤖 AI Roast:**")
                        st.info(issue['roast'])

                    if issue.get('explanation'):
                        st.markdown("**📖 Explanation:**")
                        st.write(issue['explanation'])

                    if issue.get('fix'):
                        st.markdown("**🔧 Suggested Fix:**")
                        st.code(issue['fix'], language="python")
        else:
            st.success("🎉 No issues found! Your code is perfect!")

    else:
        st.info("Enter some code and click 'Analyze Code' to see the results here.")

# Footer
st.markdown("---")
st.markdown("Built with ❤️ using Streamlit and FastAPI. Powered by AI roasts from Ollama.")
