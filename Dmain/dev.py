import streamlit as st
import logic

st.set_page_config(page_title="Bubble", page_icon="🫧", layout="wide")


def main():
    st.title("Bubble")
    uploaded_file = st.file_uploader("Upload your bank statment as a CVS or PDF file", type=["csv","pdf"], accept_multiple_files=True)

    for file in uploaded_file:
        try:
            df = logic.load_transaction(file, file.name)
            st.write(df)
        except ValueError as error:
            st.error(f"{file.name}: {error}")
            

main()