import streamlit as st

st.set_page_config(page_title="SOW Tiny Agent", layout="centered")

st.title("📄 SOW Summarizer Agent")

sow_input = st.text_area("Paste your SOW content here:")

def tiny_agent_summarize(text):
    # Simple mock logic (replace with LLM later)
    lines = text.split("\n")

    summary = " ".join(lines[:3])

    return {
        "Summary": summary,
        "Scope": "Extracted scope (mock)",
        "Deliverables": "Extracted deliverables (mock)",
        "Timeline": "Extracted timeline (mock)"
    }

if st.button("Run Agent"):
    if sow_input.strip():
        result = tiny_agent_summarize(sow_input)

        st.subheader("📌 Summary")
        st.write(result["Summary"])

        st.subheader("📊 Structured Output")
        st.json(result)
    else:
        st.warning("Please enter SOW text")