import streamlit as st
import re                       # regular expertion (finds the pateren in lines for pdf)
import pandas as pd             # reads CSV 
import plotly.express as px     # Draws charts
import pdfplumber as pf         # reads pdf
import json                     # reads and writes JSON files
import os                       # lets python talk to PCs file system
import logic_pdf



categories_file = "categories.json"

def load_categories():
    if "categories" not in st.session_state:           # able to open app multiple times per browser or session
        st.session_state.categories = {
        "Uncategorized": []                            # empty list file
        }

    if os.path.exists(categories_file):              # does this file exist
        with open(categories_file, "r") as f:
            st.session_state.categories = json.load(f)

def save_categories():                              # save to file
    with open(categories_file, "w") as f:
        json.dump(st.session_state.categories, f)


def categorize_transaction(df):
    df["Category"] = "Uncategorized"

    for category, keywords in st.session_state.categories.items():
       if category == "Uncategorized" or not keywords:
           continue

    lowered_keywords = [keyword.lower().strip() for keyword in keywords]
        
    for idx, rows in df.iterrows():
            details = rows["Details"].lower().strip()
            if details in lowered_keywords:
                df.at[idx, "Category"] = category

    return df


    
    
def add_keyword_to_category(category, keyword):
    keyword = keyword.strip()
    if keyword and keyword not in st.session_state.categories[category]: ####
        st.session_state.categories[category].append(keyword)
        save_categories()
        return True
    return False
    

