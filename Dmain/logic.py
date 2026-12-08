import re                       # regular expertion (finds the pateren in lines for pdf)
import pandas as pd             # reads CSV 
import plotly.express as px     # Draws charts
import pdfplumber as pf         # reads pdf (makes pdf into text)
import json                     # reads and writes JSON files
import os                       # lets python talk to PCs file system
import streamlit as st          # UI for page










# Main filter for if its a PDF or CSV
def load_transaction(file, filename):
    extention = filename.lower().rsplit(".", 1)[-1]
    if extention == "csv":
        return load_csv(file)
    
    


#CSV file 
def load_csv(file):
    try:
        df = pd.read_csv(file)
        st.write(df)
        return df
    except Exception as e:
        st.error(f"Error processing file: {str(e)}")

    


