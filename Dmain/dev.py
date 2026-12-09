import streamlit as st
import logic
import os  
import json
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



def main():
    st.title("Bubble")
    uploaded_file = st.file_uploader("Upload your bank statment as a CVS file", type=["csv"], accept_multiple_files=True)

    for file in uploaded_file:
        try:
            df = logic.load_transaction(file, file.name)
            #st.write(df)
            if df is None:
                debits_df = [df["Debit/Credit"] == "Debit"].copy()
                credits_df = [df["Debit/Credit"] == "Credit"].copy()

                tab1, tab2 = st.tabs(["Expenses (Debits)", "Payments (Credits)"])

                with tab1:
                    new_category = st.text_input(" ")
                    add_button = st.button(" ")

                    if add_button and new_category:
                        if new_category not in st.session_state.categories:
                            st.session_state.categories[new_category] = []          # makes a new list and categories
                            save_categories()
                            st.success(f"Added new category: {new_category}")
                            st.rerun() 

                    st.write(debits_df)
                with tab2:
                    st.write(credits_df)

        except ValueError as error:
            st.error(f"{file.name}: {error}")


main()