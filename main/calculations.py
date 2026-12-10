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


# EXPENSE SUMMARIES 
def category_totals(debits_df):
    """Total spent per category, biggest first. Columns: Category, Amount."""
    totals = debits_df.groupby("Category")["Amount"].sum().reset_index()
    return totals.sort_values("Amount", ascending=False).reset_index(drop=True)


def merchant_breakdown(debits_df, category):
    """Per merchant in one category: Total, Visits, Monthly average. Highest first."""
    months = max(debits_df["Date"].dt.to_period("M").nunique(), 1)
    subset = debits_df[debits_df["Category"] == category]
    table = subset.groupby("Details")["Amount"].agg(Total="sum", Visits="count")
    table["Monthly"] = table["Total"] / months
    return table.sort_values("Total", ascending=False).reset_index()


# BILL SECTION 
def bills_total(bills_df):
    return float(pd.to_numeric(bills_df["Amount"], errors="coerce").fillna(0).sum())

# I have a phone bill thats spilit with my family
def split_bills(total, people):
    if people < 1:
        raise ValueError("People must be at least 1")
    return total / people

# Income people make 
def money_left(income, total):
    return income - total


def bills_for_chart(bills_df):
    """Bills that can go in the pie chart: amount above 0, and blank names become 'Unnamed'."""
    table = bills_df.copy()
    table["Amount"] = pd.to_numeric(table["Amount"], errors="coerce").fillna(0)
    table["Bill"] = table["Bill"].fillna("").astype(str).str.strip().replace("", "Unnamed")
    return table[table["Amount"] > 0].reset_index(drop=True)