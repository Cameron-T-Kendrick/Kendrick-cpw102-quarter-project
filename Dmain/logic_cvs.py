import streamlit as st
import re                       # regular expertion (finds the pateren in lines for pdf)
import pandas as pd             # reads CSV 
import plotly.express as px     # Draws charts
import pdfplumber as pf         # reads pdf
import json                     # reads and writes JSON files
import os                       # lets python talk to PCs file system


st.set_page_config(page_title="Bubble", page_icon="🫧", layout="wide")

categories_file = "categories.json"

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

def load_transaction(file):
    try:
        df = pd.read_csv(file)

        df = df.loc[:, ~df.columns.str.startswith("Unnamed")] #fix's issue with a empty column 
        df.columns = [col.strip() for col in df.columns]
        df["Amount"] = df["Amount"].str.replace(",", "").astype(float)
        df["Date"] = pd.to_datetime(df["Date"], format="%d %b %Y") # MM/DD/Y and a format using pandas
        # st.write(df)
        return categorize_transaction(df)

    except Exception as e:
        st.error(f"Error processing file: {str(e)}")
        return None
    
def add_keyword_to_category(category, keyword):
    keyword = keyword.strip()
    if keyword and keyword not in st.session_state.categotries[category]: ####
        save_categories()
        return True

    return False

def main():
    st.title("Bubble")

    uploaded_file = st.file_uploader("Upload your bank statment as a CVS file", type=["csv"], accept_multiple_files=None)

    if uploaded_file is not None:
            df = load_transaction(uploaded_file) 
            # st.write(df)
            if df is not None:
                debits_df = df[df["Debit/Credit"] == "Debit"].copy()  # filter operations in pandas
                credits_df = df[df["Debit/Credit"] == "Credit"].copy()

            st.session_state.debits_df = debits_df.copy()

            tab1, tab2 = st.tabs(["Expenses (Debits)", "Payments (Credits)"])

            with tab1:
                new_category = st.text_input("New Category Name")
                add_button = st.button("Add Category ")

                if add_button and new_category:
                    if new_category not in st.session_state.categories:
                        st.session_state.categories[new_category] = []          # makes a new list and categories
                        save_categories()
                        st.rerun() # refresh page

                st.subheader("Your Expenses")
                edited_df = st.data_editor(
                    st.session_state.debits_df[["Date", "Details", "Amount", "Category"]],
                    column_config={
                        "Date": st.column_config.DateColumn("Date", format="DD/MM/YYYY"),
                        "Amount": st.column_config.NumberColumn("Amount", format="%.2f USD"),
                        "Category": st.column_config.SelectboxColumn(
                            "Category",
                            options=list(st.session_state.categories.keys())
                        )
                    },
                    hide_index=True,
                    use_container_width=True,
                    key="category_editor"
                )

                save_button = st.button("Apply Changes", type="primary")
                if save_button:
                    for idx, row in edited_df.iterrows():
                        new_category = row["Category"]
                        if new_category != st.session_state.debits_df.at[idx, "Category"]:
                            continue

                    details = row["Details"]
                    st.session_state.debits_df.at[idx, "Category"] = new_category
                    add_keyword_to_category(new_category, details) ###
                        
                st.subheader('Expense Summary')
                categories_totals = st.session_state.debits_df.groupby("Category")["Amount"].sum().reset_index() #Advance Plotly usage
                category_totals = categories_totals.sort_values("Amount", ascending=False)

                st.dataframe(
                    category_totals,
                    column_config={
                        "Amount": st.column_config.NumberColumn("Amount", format="%.2f USD")
                    },
                    hide_index=True,
                    use_container_width=True
                )

                fig = px.pie(       #Plotly Express (a ton of charts)
                category_totals,
                values="Amount",
                names="Category",
                title="Expenses by Category"
                )
                st.plotly_chart(fig, use_container_width=True)
            
            with tab2:
                st.subheader("Payments Summary")
                total_payments = credits_df["Amount"].sum()
                st.metric("Total Payments", f"{total_payments:.2f} USD")
                st.write(credits_df)



main()