import re                       # regular expertion (finds the pateren in lines for pdf)
import pandas as pd             # reads CSV 
import plotly.express as px     # Draws charts
import pdfplumber as pf         # reads pdf
import json                     # reads and writes JSON files
import os                       # lets python talk to PCs file system


NF_categories = [
    "Restaurants/Dining",
    "General Merchandise",
    "Groceries",
    "Healthcare/Medical",
    "Clothing/Shoes",
    "Entertainment", 
    "Personal Care", 
    "Insurance",
    "Credit Card Payments", 
    "Service Charges/Fees", 
    "Transfers", 
    "Gasoline/Fuel",
    "Pets/Pet Care", 
    "Online Services", 
    "Charitable Giving", 
    "Hobbies",
    "Automotive Expenses", 
    "Dues and Subscriptions", 
    "Travel", 
    "Home Improvement",
    "Telephone Services", 
    "Cable/Satellite Services", 
    "Securities Trades",
    "Refunds/Adjustments", 
    "Rewards", 
    "Electronics",
]

NF_transactions = re.compile(
    r"(?P<posting_date>\d{1,2}/\d{1,2}/\d{2})\s+"
    r"(?P<transaction_date>\d{1,2}/\d{1,2}/\d{2})\s+"
    r"(?P<type>Purchase|Payment|Cash Advance)\s+"
    r"(?P<middle>.+?)\s+"              # description + category together
    r"(?P<amount>-?\$[\d,]+\.\d{2})\s+"
    r"(?P<card>\d{4})(?!\d)"
)

APP_COLUMNS = ["Date", "Details", "Amount", "Debit/Credit", "Category"]

# PDF file 
def load_pdf(file):
    try:
        with pf.open(file) as pdf:
            text = "\n".join(page.extract_text() or "" for page in pdf.pages)
    except Exception as e:
        raise ValueError(f"Could not read PDF: {str(e)}")    


    df = pdf_transactions(text)
    if df.empty:
        raise ValueError("No transactions found in this PDF")
    return df

    # rows = pdf_transactions(text)
    
    # if not rows:
    #     raise ValueError("No transactions found in this PDF")
    # return pd.DataFrame(rows, columns=["posting_date", 
    # "transaction_date", 
    # "type", 
    # "description", 
    # "category", 
    # "amount", 
    # "card"])


# splitting the category and discreption to just get the category
def split_pdf_catagory(middle):
    for category in sorted(NF_categories, key=len, reverse=True):
        if middle.lower().endswith(category.lower()):
            return middle[:-len(category)].strip(), category
    return middle, "Uncategorized"



# PDF method  
# PDF formating function  
def pdf_transactions(text):
    # text = re.sub(r"\s+", " ", text).replace(" /", "/") # Testing for different ways to make it go to two lines
    text = re.sub(r"\s+", " ", text) 
    text = re.sub(r"\s*/\s*", "/", text)
    rows = []
    for match in NF_transactions.finditer(text):
        description, category = split_pdf_catagory(match.group("middle"))
        amount = float(match.group("amount").replace("$", "").replace(",", ""))
        
        rows.append({
            "Date": match.group("transaction_date"),
            "Details": description,
            "Amount": abs(amount),                              # always positive, like the CSV
            "Debit/Credit": "Debit" if amount < 0 else "Credit",
            "Category": category,
        })
    df = pd.DataFrame(rows, columns=APP_COLUMNS)
    df["Date"] = pd.to_datetime(df["Date"], format="%m/%d/%y")
    return rows



