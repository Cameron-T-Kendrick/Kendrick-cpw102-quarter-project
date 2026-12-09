import re                       # regular expertion (finds the pateren in lines for pdf)
import pandas as pd             # reads CSV 
import plotly.express as px     # Draws charts
import pdfplumber as pf         # reads pdf
import json                     # reads and writes JSON files
import os                       # lets python talk to PCs file system
import streamlit as st          # UI for page


# LINE = re.compile(              # patterns for the tables in a pdf
#     r"^(\d{2}/\d{2}/\d{4})\s+"  # ^ is to start, then its date, then \s is space
#     r"^(.+?)\s+"                # details
#     r"^([\d,]+\.\d{2})\s+"      # amount
#     r"^([A-Z]{3})\s+"           # currency
#     r"^(Debit|Credit)\s+"       # debit/credit
#     r"^(\w+)$"                  # status, then $ is to end the line
# )


NF_categories = [
    "Restaurants/Dining", "General Merchandise", "Groceries", "Healthcare/Medical",
    "Clothing/Shoes", "Entertainment", "Personal Care", "Insurance",
    "Credit Card Payments", "Service Charges/Fees", "Transfers", "Gasoline/Fuel",
    "Pets/Pet Care", "Online Services", "Charitable Giving", "Hobbies",
    "Automotive Expenses", "Dues and Subscriptions", "Travel", "Home Improvement",
    "Telephone Services", "Cable/Satellite Services", "Securities Trades",
    "Refunds/Adjustments", "Rewards", "Electronics",
]

NF_transactions = re.compile(
    r"(?P<posting_date>\d{1,2}/\d{1,2}/\d{2})\s+"
    r"(?P<transaction_date>\d{1,2}/\d{1,2}/\d{2})\s+"
    r"(?P<type>Purchase|Payment|Cash Advance)\s+"
    r"(?P<middle>.+?)\s+"              # description + category together
    r"(?P<amount>-?\$[\d,]+\.\d{2})\s+"
    r"(?P<card>\d{4})(?!\d)"
)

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
    return pd.DataFrame(rows, columns=["posting_date", "transaction_date", "type", "description", "category", "amount", "card"])


# splitting the category and discreption to just get the category
def split_pdf_catagory(middle):
    for category in sorted(NF_categories, key=len, reverse=True):
        if middle.endswith(category):
            return middle[:-len(category)].strip(), category
    return middle, "Other"



#PDF method  
#PDF formating function  
def parse_transactions(text):
    rows = []
    for line in text.splitlines():
        match = navyFederal.match(line.strip())  # match holds the result and if it doesn't match, then its empty
        if match: 
            rows.append(match.groups())
    return rows