# Engineering Design Document

# Bubble (Budgeting App)

## Overview

Bubble is going to be a budgeting application where people can log in, create an account, and enter their financial information.

Users will be able to add things like bills, debit and credit cards, income, and debt. The goal is to use this information to create a financial profile so they can get a better idea of how they are doing with their money.

The main dashboard will show where their money is going through charts, graphs, and other visuals. I also want to add warnings when someone is getting close to going over their budget.

I'm starting with Python and Streamlit because it seems like the easiest way to get a working product going. Later on, I might switch to Flet if I want to make the UI look better and add more animations.

## System Diagrams

### 1. Basic Application Layout

The user will be using different sections of the application depending on what they want to do.

The main sections will be:

- Login / Account Setup
- Dashboard
- Expenses
- Bills
- Budgets
- Reports
- Credit Information

```mermaid
flowchart TD
    A[User] --> B[Streamlit UI]
    B --> C[Login / Account Setup]
    C --> D[Main Dashboard]

    D --> E[Expenses]
    D --> F[Bills]
    D --> G[Budgets]
    D --> H[Reports]
    D --> I[Credit Information]

    E --> J[Logic.py]
    F --> J
    G --> J
    H --> J
    I --> J

    J --> K[Data Storage]
    J --> L[Plotly Charts]
```

### 2. CSV Import Process

The user will be able to upload their bank statements through the UI. The program will then read the information and organize it into different categories.

```mermaid
flowchart TD
    A[Upload CSV] --> B[Read File]
    B --> C[Check Information]
    C --> D{Is File Valid?}

    D -->|No| E[Show Error]
    D -->|Yes| F[Clean Information]

    F --> G[Check Duplicates]
    G --> H[Categorize Transactions]
    H --> I[Calculate Totals]
    I --> J[Update Dashboard]
```

## Technical Details

The user will be able to upload CSV statements and enter bills they have for the month.

The application will take the information and organize it so that it can be used for calculations and charts.

### Inputs

There will be two main ways to enter information:

1. Manually entering information through the UI.
2. Uploading CSV bank statements.

For the CSV files, I plan to use Pandas because it makes working with rows and columns easier.

The DataFrame will hold information such as:

| Information               | Data Type |

| Date                      | datetime |
| Merchant Description      | str |
| Amount                    | Decimal |    
| Category                  | str |
| Account                   | str |

I plan to use Decimal for money instead of regular floats because I don't want rounding issues messing with the calculations.

An example of what the information might look like:

```python
import pandas as pd

data = {
    "Date": ["2026-01-05", "2026-01-06"],
    "Description": ["Walmart", "Gas Station"],
    "Amount": [85.50, 45.00],
    "Category": ["Groceries", "Needs"]
}

df = pd.DataFrame(data)

print(df)
```

Later on, I want to add PDF statement importing using PDFPlumber. For now, CSV will be the main focus.

### Handling Bad Inputs

I want the program to give users error messages that actually explain what went wrong and how to fix it.

Some examples would be:

- Uploading a JPEG instead of a CSV.
- Uploading an empty statement.
- Missing columns in a statement.
- Entering letters instead of numbers in a bill amount.
- Entering an invalid date.
- Uploading the same statement twice.

I will use try/except statements to catch errors instead of letting the program crash.

For example:

```python
try:
    df = pd.read_csv(uploaded_file)

except Exception:
    print("Something went wrong reading the file.")
```

Eventually, I want to make these messages show up directly in Streamlit instead of just printing them.

## Logic

This is where most of the calculations and data handling will happen.

I will mainly use for loops, while loops where needed, if statements, and dictionaries to organize the information.

For categorizing transactions, I plan to have a dictionary containing different categories and their keywords.

For example:

```python
categories = {
    "Groceries": ["Walmart", "Kroger", "Costco"],
    "Bills": ["Electric", "Water", "Rent"],
    "Needs": ["Gas", "Insurance"],
    "Wants": ["Restaurants", "Shopping"]
}
```

The program will go through the categories and compare the keywords against the transaction description.

If it finds a match, it will assign that category to the transaction.

If it cannot find a match, it will mark it as Uncategorized so the user can fix it later.

I will also need a way to remove duplicate transactions since importing the same statement more than once could mess up the spending totals.

For the financial calculations, I need to figure out the best way to calculate monthly totals, bills, and remaining budgets.

I also want the program to check how much of a budget has been used and give warnings when someone is getting close to their limit.

## Functions

### logic.py

This will be the main section for most of the calculations and data processing.

Functions I plan to use:

| Function | Purpose |
|---|---|
| `load_statements(file)` | Loads CSV statements into Pandas. |
| `categorize(description)` | Figures out what category a transaction belongs in. |
| `add_categories(df)` | Adds categories to the DataFrame. |
| `merge_statements(present, new)` | Combines old and new statements. |
| `category_totals(df)` | Adds up spending for each category. |
| `merchant_breakdown(df, category)` | Shows spending by merchant. |
| `remove_duplicates(df)` | Removes duplicate transactions. |
| `monthly_totals(df, month)` | Calculates monthly spending and income. |
| `calculate_budget(income, expenses)` | Calculates how much money is left. |
| `check_budget(spending, limit)` | Checks whether the user is over their budget. |

### ui.py

This will handle the actual user interface.

I'm starting with Streamlit because it is easier to get a working GUI without having to build everything from scratch.

Eventually, I might switch to Flet if I want more control over the appearance.

Functions I plan to use:

- `main()` – Starts the application.
- `login_page()` – Handles the login screen.
- `dashboard_page()` – Shows the main dashboard.
- `expense_page()` – Shows expenses and transactions.
- `bills_page()` – Handles monthly bills.
- `budget_page()` – Shows budgets and warnings.
- `report_page()` – Shows financial reports.
- `upload_statement()` – Lets users upload CSV statements.
- `display_charts(df)` – Displays charts using Plotly.



This file will handle the security side of the application.

I plan to work on this after I get the basic application running, but I know it will be important since financial information is sensitive.

Functions I plan to use:

- def load_transaction: Where the file gets funneled (CSV file and PDF)
- def show_bills_calculator: this is where im tieing my bills from another file to make a calculator
- def load_pdf: where the start of PDF files get worked on
- def pdf_transactions: How the Pdf is getting used 

I also want to eventually add two-factor authentication and automatic logout.

## Libraries

These are the main libraries I plan to use:

 Library  
			What I Will Use It For 

Streamlit: Building the GUI. 
Pandas:  Working with financial information and CSV files. 
Plotly:  Creating charts and graphs. 
NumPy:  Helping with calculations. 
PDFPlumber:  Reading PDF statements later on. 
Pytest:  Testing the functions. 
Decimal:  Handling money calculations more accurately. 

Some of these libraries are already part of Python, while others will need to be installed through requirements.txt.

## Output

The main output will be through the Streamlit dashboard.

Instead of just printing everything in the command prompt, I want the application to display the information in a way that is easy to understand.

Some of the things it will show are:

- Total monthly income.
- Total monthly expenses.
- Total bills.
- Remaining budget.
- Spending by category.
- Recent transactions.
- Warnings when a budget is getting too high.

An example of what the output might look like:

```text
BUBBLE DASHBOARD

Monthly Income:       $3,000.00
Monthly Expenses:     $2,150.00
Monthly Bills:          $800.00
Remaining Budget:       $850.00

SPENDING BREAKDOWN

Groceries:              $425.00
Bills:                  $800.00
Gas:                    $150.00
Entertainment:          $175.00
Other:                  $600.00

BUDGET ALERTS

Groceries:
85% of budget used - WARNING

Entertainment:
Budget exceeded - DANGER
```

I also want to use Plotly to make pie charts, bar graphs, and line graphs so users can see their spending instead of having to read through all the numbers.

Later on, I want to add PDF and CSV exports so users can download their financial reports.

## Testing

I will use Pytest to make sure the functions are working correctly.

Some things I need to test are:

- Loading CSV files.
- Loading PDF files.
- Handling incorrect file types.
- Categorizing transactions.
- Removing duplicate transactions.
- Calculating monthly spending.
- Checking budget limits.
- Making sure the calculations return the right amounts.
- Saving and loading financial information.

To run the tests:

```bash
py -m pytest
```

## Development Plan

I don't plan on building everything at once. I want to get the basic parts working first and then add more features as I go.

My current development order is:

1. Get the charts working with sample data.
2. Add manual entry for transactions, bills, and categories.
3. Add budget calculations and warnings.
4. Work on monthly, quarterly, and annual reports.
5. Add login and encryption.
6. Look into bank connections through Plaid.
7. Add credit score features.

(Again I propably might not get to these features at the moment, since I know dealing with credit cards and stuff might be rough )
## Security

Since this application will be dealing with personal financial information, security is something I will need to take seriously.

I plan to encrypt stored information and make sure users can only access their own accounts.

Passwords will be hashed instead of saved as normal text. Encryption keys will also need to be stored separately from the financial data.

I also want to make sure the application doesn't store raw banking passwords or card numbers if I eventually add bank connections.

This section will probably change as I learn more about implementing security correctly.

## Future Ideas

Some other features I would like to add eventually include:

- Automatic bill reminders.
- Better transaction categorization.
- Unusual transaction detection.
- Credit utilization tracking.
- Savings goals.
- Bank connections.
- More advanced charts.
- Dark mode.
- A better mobile layout.

## Conclusion

The main goal of Bubble is to make keeping track of money easier.

I'm starting with the basic features first and will work my way toward a more complete budgeting application. There will probably be changes to the design and code as I figure out what works best.
