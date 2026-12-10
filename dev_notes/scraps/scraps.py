# LINE = re.compile(              # patterns for the tables in a pdf
#     r"^(\d{2}/\d{2}/\d{4})\s+"  # ^ is to start, then its date, then \s is space
#     r"^(.+?)\s+"                # details
#     r"^([\d,]+\.\d{2})\s+"      # amount
#     r"^([A-Z]{3})\s+"           # currency
#     r"^(Debit|Credit)\s+"       # debit/credit
#     r"^(\w+)$"                  # status, then $ is to end the line
# )


# PATTERNS = {
#     "Navy Federal" = re.compile
#     "Bank of America" = re.compile
#     "SOFI" = re.compile
#     "Bread Financial" = re.compile
    
# }



#PDF formating function  
# def parse_transactions(text):
#     rows = []
#     for line in text.splitlines():       # chops text lines into one line at a time
#         match = LINE.match(line.strip()) # match checks lines aginsit the LINE above
#         if match: 
#             rows.append(match.groups())
#     return rows




# elif extention == "pdf":
#         return load_pdf(file)
#     raise ValueError(f"Unsubported file type: {extention}")




# #PDF file 
# def load_pdf(file):
#     try:
#         with pf.open(file) as pdf:
#             text = "\n".join(page.extract_text() or "" for page in pdf.pages)
#     except Exception as e:
#         raise ValueError(f"Could not read CSV: {str(e)}")    
    

#     rows = parse_transactions(text)
#     if not rows:
#         raise ValueError("No transactions found in this PDF")
#     return pd.DataFrame(rows, columns=["date", "description", "amount"])
