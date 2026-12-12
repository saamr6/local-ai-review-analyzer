

import os
from datetime import datetime
import ollama
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Smart Customer Review Analyzer", layout="wide")


def analyze_review(review_text):
    system_prompt = (
        "You are an expert data analyst. Analyze the following customer review accurately. "
        "First, identify the sentiment (Positive, Negative, Neutral). "
        "Second, if there is an issue, categorize it (e.g., Product Quality, Delivery Speed, "
        "Customer Service, Pricing, or Other). "
        "Third, summarize the issue in one clear sentence. "
        "Keep the response well-structured."
    )

    response = ollama.generate(
        model="qwen2.5-coder:14b-instruct",
        prompt=f"{system_prompt}\n\nReview text: {review_text}",
    )
    return response["response"]


st.title("Customer Review Analysis & Issue Tracking System")
st.write("This system uses Llama 3.2 via Ollama to analyze customer feedback and log results automatically to an Excel file.")

review_input = st.text_area(
    "Enter customer review here:",
    placeholder="Example: The product quality is great, but the delivery agent was rude and arrived late...",
)

if st.button("Analyze & Save"):
    if review_input:
        with st.spinner("Analyzing..."):
            analysis_result = analyze_review(review_input)

            st.subheader("Analysis Results:")
            st.info(analysis_result)

            file_name = "customer_reviews_log.xlsx"
            new_data = {
                "Timestamp": [datetime.now().strftime("%Y-%m-%d %H:%M:%S")],
                "Original Review": [review_input],
                "Extracted Analysis": [analysis_result],
            }
            df_new = pd.DataFrame(new_data)

            if os.path.exists(file_name):
                df_old = pd.read_excel(file_name)
                df_final = pd.concat([df_old, df_new], ignore_index=True)
            else:
                df_final = df_new

            df_final.to_excel(file_name, index=False)
            st.success(f"Review and analysis saved to {file_name}")
    else:
        st.warning("Please enter some text first.")

if os.path.exists("customer_reviews_log.xlsx"):
    if st.checkbox("Show Stored Reviews Log"):
        st.dataframe(pd.read_excel("customer_reviews_log.xlsx"))
