import streamlit as st
import pandas as pd
import plotly.express as px
import pdfplumber as pf 
import json
import os

st.set_page_config(page_title="Bubble", page_icon=".oO0", layout="wide")

#PDF method  
def parse_transactions(text):



# Main filter for if its a PDF or CSV
def load_transaction(file, filename):
    extention = filename.lower().rsplit(".", 1)[-1]
    if extention == "csv":
        return load_csv(file)
    elif extention == "pdf":
        return load_pdf(file)
    raise ValueError(f"Unsubported file type: {extention}")


#CSV file 
def load_csv(file):
    try:
        df = pd.read_csv(file)
        st.write(df)
        return df
    except Exception as e:
        st.error(f"Error processing file: {str(e)}")

    
#PDF file 
def load_pdf(file):
    try:
        with pf.open(file) as pdf:
            text = "\n".join(page.extract_text() or "" for page in pdf.pages)
    except Exception as e:
        raise ValueError(f"Could not read CSV: {str(e)}")    
    

    rows = parse_transactions(text)
    if not rows:
        raise ValueError("No transactions found in this PDF")
    return pd.DataFrame(rows, columns=["date", "description", "amount"])



def main():
    st.title("Simple Finance Dashboard")
    uploaded_file = st.file_uploader("Upload your transaction CVS file", type=["csv","pdf"], accept_multiple_files=True)

    for file in uploaded_file:
        try:
            df = load_transaction(file, file.name)
            st.write(df)
        except ValueError as error:
            st.error(f"{file.name}: {error}")

main()