import streamlit as st
import re                       # regular expertion (finds the pateren in lines for pdf)
import pandas as pd             # reads CSV 
import plotly.express as px     # Draws charts
import pdfplumber as pf         # reads pdf
import json                     # reads and writes JSON files
import os                       # lets python talk to PCs file system
import logic_pdf
import categories
import calculations
import conftest




# Testing for pdf 
def test_split_category_pulls_the_category_off_the_end():
    description, category = logic_pdf.split_pdf_catagory("Safeway Groceries")
    assert description == "Safeway"
    assert category == "Groceries"
 
 
def test_pdf_purchase_becomes_a_positive_debit():
    text = "12/4/26 12/3/26 Purchase Safeway Groceries -$36.57 2714"
    df = logic_pdf.pdf_transactions(text)
    assert df.loc[0, "Amount"] == 36.57
    assert df.loc[0, "Debit/Credit"] == "Debit"