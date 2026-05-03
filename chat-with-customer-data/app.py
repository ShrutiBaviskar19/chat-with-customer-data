import streamlit as st
import pandas as pd

st.set_page_config(page_title="Chat with Customer Data", layout="wide")

st.title("Chat with Customer Data")
st.write("Ask questions about the customer Excel data.")

df = pd.read_excel("pune_real_estate_leads_updated.xlsx", engine="openpyxl")

st.subheader("Dataset Preview")
st.dataframe(df.head())

question = st.text_input("Ask your question:")

def answer_question(question):
    q = question.lower()

    if "average budget" in q:
        avg_budget = df["Budget (INR)"].mean()
        return f"The average budget is ₹{avg_budget:,.2f}."

    elif "above 90" in q or "budget above 90" in q:
        result = df[df["Budget (INR)"] > 9000000]
        return f"{len(result)} customers have budget above 90 lakhs."

    elif "2bhk" in q and "pune" in q:
        result = df[
            (df["Property Type"].astype(str).str.contains("2BHK", case=False, na=False)) &
            (df["Location"].astype(str).str.contains("Pune", case=False, na=False))
        ]
        return result

    elif "high-intent" in q or "high intent" in q:
        result = df[
            df["Last Call Status"].astype(str).str.contains("Connected", case=False, na=False)
        ]
        return result
    
    elif "2bhk" in q and "pune" in q:
        pune_locations = ["kharadi", "hinjewadi", "hadapsar", "wakad", "aundh"]

        result = df[
            (df["Property Type"].astype(str).str.contains("2BHK", case=False, na=False)) &
            (df["Location"].astype(str).str.lower().isin(pune_locations))
        ]   

        return result

    else:
        return "Sorry, I can answer questions like average budget, budget above 90 lakhs, 2BHK in Pune, and high-intent customers."

if st.button("Ask"):
    if question:
        answer = answer_question(question)

        st.subheader("Answer")

        if isinstance(answer, pd.DataFrame):
            st.dataframe(answer)
            st.write(f"Total matching customers: {len(answer)}")
        else:
            st.write(answer)
    else:
        st.warning("Please enter a question.")