import streamlit as st
from ai_client import generate_response

st.set_page_config(page_title="AI Productivity Toolkit", page_icon="✨", layout="wide")
st.title("✨ AI Productivity Toolkit")
st.caption("Prompt engineering workflows for everyday productivity")

tool = st.sidebar.selectbox(
    "Choose a tool",
    ["Summarizer", "Email Writer", "Resume Assistant", "Coding Assistant", "Research Assistant"]
)
user_input = st.text_area("Enter your text or request", height=220,
                          placeholder="Type or paste your content here...")

if st.button("Generate", type="primary"):
    if not user_input.strip():
        st.warning("Please enter some text or a request.")
    else:
        prompts = {
            "Summarizer": f"Summarize the following text into key points:\n{user_input}",
            "Email Writer": f"Write a professional email based on this request:\n{user_input}",
            "Resume Assistant": f"Improve this resume content without inventing experience or skills:\n{user_input}",
            "Coding Assistant": f"Help with this coding request. Explain the solution and provide code where useful:\n{user_input}",
            "Research Assistant": f"Create a research brief for this topic. Do not invent citations:\n{user_input}",
        }
        try:
            with st.spinner("Generating response..."):
                result = generate_response(prompts[tool])
            st.subheader("AI response")
            st.write(result)
            st.download_button("Download response", result, file_name="ai_response.txt")
        except Exception as exc:
            st.error(str(exc))
