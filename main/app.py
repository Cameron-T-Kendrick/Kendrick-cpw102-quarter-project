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

st.set_page_config(page_title="Bubble", page_icon="🫧", layout="wide")




def load_transaction(file, fileName):
    extention = fileName.lower().rsplit(".", 1)[-1]
    if extention == "csv":
        try:
                df = pd.read_csv(file)
        
                df = df.loc[:, ~df.columns.str.startswith("Unnamed")] #fix's issue with a empty column 
                df.columns = [col.strip() for col in df.columns]
                df["Amount"] = df["Amount"].astype(str).str.replace(",", "").astype(float)
                df["Date"] = pd.to_datetime(df["Date"], format="%d %b %Y") # MM/DD/Y and a format using pandas
                # st.write(df)
                return categories.categorize_transaction(df)
        
        except Exception as e:
                st.error(f"Error processing file: {str(e)}")
                return None
        
    elif extention == "pdf":
        try:
            df = logic_pdf.load_pdf(file)
        except ValueError as error:
            st.error(f"{file.name if hasattr(file, 'name') else 'File'}: {error}")
            return None
        return categories.categorize_transaction(df)



# BILLS
def show_bills_calculator():
    st.subheader("Bills calculator")
    income = st.number_input("Monthly income ($)", min_value=0.0, step=50.0)
    people = st.number_input("Split between how many people?", min_value=1, value=1, step=1)

    starter = pd.DataFrame({"Bill": ["Rent", "Phone"], "Amount": [0.0, 0.0]})
    bills = st.data_editor(starter, num_rows="dynamic",        # the + at the bottom adds a bill
                           use_container_width=True, key="bills_editor")

    total = calculations.bills_total(bills)
    col1, col2, col3 = st.columns(3)
    col1.metric("Total bills", f"${total:,.2f}")
    col2.metric("Your share", f"${calculations.split_bills(total, people):,.2f}")
    col3.metric("Left over from income", f"${calculations.money_left(income, total):,.2f}")

    # This is seperating the puie chart 
    chart_data = calculations.bills_for_chart(bills)
    if chart_data.empty:
        st.info("Enter an amount for a bill to see the pie chart.")
    else:
        fig = px.pie(chart_data, values="Amount", names="Bill", title="Where your bills go")
        st.plotly_chart(fig, use_container_width=True)



def main():
    st.title("Bubble")
    categories.load_categories()
    uploaded_file = st.file_uploader("Upload your bank statment as a CVS or PDF file", type=["csv", "pdf"], accept_multiple_files=False)

    if uploaded_file is not None:
            df = load_transaction(uploaded_file, uploaded_file.name) 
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
                            categories.save_categories()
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
                            if new_category == st.session_state.debits_df.at[idx, "Category"]:
                                continue

                            details = row["Details"]
                            st.session_state.debits_df.at[idx, "Category"] = new_category
                            categories.add_keyword_to_category(new_category, details) ###
                            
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
            st.divider() 
            show_bills_calculator()


main()