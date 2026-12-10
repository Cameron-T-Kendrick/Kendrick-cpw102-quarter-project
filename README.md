# [Project name]

Bubble (Budgeting app)

## Project description

Helps the everyday person keep track of their bills, spendings, and credit

## Author

Cameron Kendrick (GH: Cameron-T-Kendrick)


## Environment setup

- Bubble requires Python 3.10 or newer

## Dependencies

-   There will be a read me in said repo or website to downlad it, but since this is 
    bare bones, we will start through the command promt and work out way up to a application with a UI.

## Running the project

python bubble.py runserver


## Running the tests

python bubble_tests.py runserver

# Bubble (Budgeting App)

## Project Description

Bubble is a budgeting app that is meant to help the everyday person keep track of their money, bills, spending, and credit.

The main idea is to give users one place where they can see where their money is going and how they are doing financially. I want to use charts and graphs to make the information easier to understand instead of just showing a bunch of numbers.

I plan to start with a basic Python program and work my way up to a full application with a GUI.

## Author

Cameron Kendrick

GitHub: [Cameron-T-Kendrick](https://github.com/Cameron-T-Kendrick)

## Environment Setup

Bubble requires Python 3.10 or newer.

You can download Python here:

https://www.python.org/downloads/

To check if Python is installed, open your command prompt and enter:

```bash
py --version
```

### Downloading Bubble

Clone the repository using:

```bash
git clone https://github.com/Cameron-T-Kendrick/Bubble.git
```

Then move into the project folder:

```bash
cd Bubble
```

You can also download the repository as a ZIP file through GitHub.

## Dependencies

Bubble will use a few different Python libraries to handle the interface, financial information, and charts.

The main libraries planned for the project are:

- Streamlit – Used to create the GUI.
- Pandas – Used to organize and work with financial information.
- Plotly – Used for charts and graphs.
- NumPy – Used for calculations.
- PDFPlumber – Used for reading PDF statements.
- Pytest – Used for testing the code.

To install the dependencies, run:

```bash
py -m pip install -r requirements.txt
```

## Running the Program

To start Bubble, use:

```bash
py -m streamlit run Bubble.py
```

This will open Bubble in your browser, usually at:

http://localhost:8501

### Example Usage

Once the program is running, the user will eventually be able to upload a bank statement, enter their bills, and view their spending information.

For now, the first goal is to get the dashboard and charts working with sample data.

## Running the Tests

Pytest will be used to test individual parts of the program, especially the calculations and statement importing.

To run the tests:

```bash
py -m pytest
```

For more information about each test:

```bash
py -m pytest -v
```

## Planned Features

### Security
- Encrypt stored financial information.
- Login system with passwords.
- Two-factor authentication.
- Automatic logout after inactivity.
- Possible bank connection through Plaid.

### Account Setup
- Add debit and credit cards.
- Enter monthly bills and due dates.
- Add income sources like paychecks or side jobs.
- Keep track of debt.

### Expense Tracking
- Upload CSV bank statements.
- Track where money is being spent.
- Keep accurate transaction dates.
- Look for spending patterns.
- Detect duplicate transactions.

### Categories
- Groceries.
- Wants.
- Needs.
- Bills.
- Custom categories like gas, subscriptions, and eating out.

### Budgeting
- Calculate monthly bills and spending.
- Set spending limits.
- Show warnings when getting close to a budget.
- Track savings goals.

### Credit Score
- Track credit score changes over time.
- Show credit utilization.
- Provide tips for improving credit.

### Reports
- Monthly spending reports.
- Quarterly comparisons.
- Annual financial summaries.
- Export information to PDF or CSV.

### Visuals
- Pie and donut charts.
- Line and bar graphs.
- Bubble charts.
- Treemaps and sunburst charts.
- Dark mode.
- Mobile-friendly layout.

## Development Plan

I plan to build Bubble in stages instead of trying to put everything into the program at once.

1. Get the charts working with sample data.
2. Add manual transaction, bill, and category entry.
3. Add budgets and spending alerts.
4. Work on reports and exports.
5. Add login and encryption.
6. Look into bank connections through Plaid.
7. Add credit score features.

## Current Project Status

Bubble is currently in the early development stage.

The first goal is to get the basic application working and start building the dashboard. More features will be added as I work through the project.

## Disclaimer

Bubble is a personal project meant to help users organize their finances. It is not a bank or financial institution, and its calculations should not replace information provided by banks or credit bureaus.
