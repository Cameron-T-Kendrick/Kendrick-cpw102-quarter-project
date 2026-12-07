# Engineering Design Document


## Overview

[Provide a system-level explanation of:

It will allow people to log into the app after installing,
make a account and add their information like bills cards, and debt to get a profile made. Then from there they will get ratings 
visually on how their doing finacnially ]

## System Diagrams

[This document must include one or more of the following:

User in broswer will be using a multiple UI's in the application 



## Technical Details

The user will be able to input there CVS statments and a section for bills they have for the month.


### Inputs

We will take CVS information via a UI and the application will then spit out the information from the CVS statment and section it off. The data types will be pandas DataFrom since it holds the important info like dateTime, Description of merchants via a str, Amount of money in a float, and str for categories. 

#### Handling bad inputs

[It'll come up with corrective error codes to tell the user what happened and what to do next. Like if the CVS is .jpeg instead of .PDF type issuies or if they input letters into their bill tracking calculator] 

### Logic

[ We will need mainly while loops for the calculations and a for loop for category dictionary, then a inner for category keywords. Oh and have exceptaions for error codes parts. We'll also add in a way to drop duplicates since that will clog the system] 

### Functions

logic.py --  this is the main section of most of the work
[load_statements(file), 
categorize(description), 
add_catagories(df), 
merge_statements(present, new), 
category_totals(df), 
merchant_breakdown(df, category)]

ui.py (using streamlit as of now due to getting a working product, but plan to switch to Flet Ui for better animations)
[


]

security.py -- This will be set instone, but worked on last 
[make_key(),
save_encrypted(df, path, key), 
load_encrypted(path, key)]



### Libraries

[How can you leverage external libraries to:

- take advantage of functionality already written and tested by others?
- improve the performance, user experience, or features in your application?

All apps should leverage libraries. ]

### Output

[What exactly will you output to the user? Options could be:

- printing a report to the terminal at the end of a program
- repeatedly giving users updates on an iterative process
- creating a file based on user-entered data

If applicable, show an example output below:]

```

```


