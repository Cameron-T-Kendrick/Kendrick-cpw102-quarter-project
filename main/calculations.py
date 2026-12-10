import pandas as pd

def apply_keywords(df, categories):
    df = df.copy()
    if "Category" not in df.columns:
        df["Category"] = "Uncategorized"

    for category, keywords in categories.items():
        if category == "Uncategorized" or not keywords:
            continue
        lowered_keywords = [keyword.lower().strip() for keyword in keywords]
        for idx, row in df.iterrows():
            details = str(row["Details"]).lower().strip()
            if details in lowered_keywords:
                df.at[idx, "Category"] = category
    return df



