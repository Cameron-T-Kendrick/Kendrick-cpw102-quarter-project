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


def test_calculation():
    assert 2 + 2 == 4


 # Running py -m test_logic -v
 # Testing the Bill calcukator 
def test_bills_total_adds_up_the_amounts():
    bills = pd.DataFrame({"Bill": ["Rent", "Phone"], "Amount": [1000.0, 50.0]})   # 1. set up
    total = calculations.bills_total(bills)                                       # 2. call it
    assert total == 1050.0         



def test_bills_total_counts_a_blank_amount_as_zero():
    bills = pd.DataFrame({"Bill": ["Rent", "Gym"], "Amount": [1000.0, None]})
    assert calculations.bills_total(bills) == 1000.0

 
def test_money_left_is_income_minus_bills():
    assert calculations.money_left(2000.0, 1500.0) == 500.0
 
 
def test_money_left_can_be_negative():
    assert calculations.money_left(1000.0, 1500.0) == -500.0


