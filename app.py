import streamlit as st
import pandas as pd

st.set_page_config(page_title="LLM Rubric Evaluator", layout="wide")

st.title("LLM Financial & Domain Response Evaluator")
st.markdown("Evaluate and compare AI model responses using structured quality rubrics (Accuracy, Clarity, Hallucination Check).")

st.divider()

prompt = st.text_area("User Prompt", "Explain the difference between Gross Profit and Net Profit with an example.")

col1, col2 = st.columns(2)
with col1:
    st.subheader("Model A Response")
    resp_a = st.text_area("Paste Model A output here", "Gross profit is revenue minus COGS. Net profit deducts all operating expenses, taxes, and interest.", height=150)
    acc_a = st.slider("Model A - Factual Accuracy (1-5)", 1, 5, 4)
    clarity_a = st.slider("Model A - Clarity & Tone (1-5)", 1, 5, 4)
    hallucination_a = st.selectbox("Model A - Any Hallucinations?", ["No", "Minor", "Major"], key="ha")

with col2:
    st.subheader("Model B Response")
    resp_b = st.text_area("Paste Model B output here", "Gross profit is total sales. Net profit is what remains after paying salaries only.", height=150)
    acc_b = st.slider("Model B - Factual Accuracy (1-5)", 1, 5, 2)
    clarity_b = st.slider("Model B - Clarity & Tone (1-5)", 1, 5, 3)
    hallucination_b = st.selectbox("Model B - Any Hallucinations?", ["No", "Minor", "Major"], index=2, key="hb")

if st.button("Generate Rubric Evaluation Report", type="primary"):
    words_a = len(resp_a.split())
    words_b = len(resp_b.split())
    
    penalty_a = 0 if hallucination_a == "No" else (1 if hallucination_a == "Minor" else 3)
    penalty_b = 0 if hallucination_b == "No" else (1 if hallucination_b == "Minor" else 3)
    
    score_a = max(0, (acc_a + clarity_a) - penalty_a)
    score_b = max(0, (acc_b + clarity_b) - penalty_b)

    st.divider()
    st.subheader("Evaluation Summary & Verdict")
    
    winner = "Model A is Better" if score_a > score_b else ("Model B is Better" if score_b > score_a else "Tie")
    st.success(f"**Final Verdict:** {winner}")

    report_data = {
        "Evaluation Metric": ["Word Count", "Factual Accuracy (5)", "Clarity & Tone (5)", "Hallucination Status", "Final Rubric Score (10)"],
        "Model A": [words_a, acc_a, clarity_a, hallucination_a, score_a],
        "Model B": [words_b, acc_b, clarity_b, hallucination_b, score_b]
    }
    df = pd.DataFrame(report_data)
    st.table(df)