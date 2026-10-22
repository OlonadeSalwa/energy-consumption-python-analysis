# Energy Consumption Data Application

## Project Overview

This project is an interactive Python application developed to load, clean, analyse, summarise, and visualise an energy consumption dataset.

The application uses **Python**, **pandas**, and **Matplotlib** and is designed around a persistent menu that allows the user to move through the main stages of the data-processing workflow.

The project demonstrates practical use of:

- File handling
- Data validation
- Data cleaning
- Error handling
- Summary statistics
- Data visualisation
- Functions
- User input
- Program state management

---

## Project Files

The application requires the following files to be stored in the same folder:

```text
Salwa_Energy_Consumption_Assessment.py
energy_consumption_data.csv
README.md
```

> Note: If the Python file has a different name, use the actual filename when running the program.

---

## Requirements

The project was developed using Python 3.11.5.

Required libraries:

```text
pandas
matplotlib
```

Install the required libraries using:

```bash
pip install pandas matplotlib
```

---

## How to Run the Application

1. Place the Python script and `energy_consumption_data.csv` in the same folder.
2. Open a terminal, command prompt, or IDE.
3. Navigate to the project folder.
4. Run the Python script.

Example:

```bash
python Salwa_Energy_Consumption_Assessment.py
```

The application will display a menu similar to:

```text
1. Load Data
2. Clean Data
3. View Data Summary
4. Visualise Data
5. Exit
```

The user selects an option by entering the corresponding number.

---

## Application Workflow

### 1. Load Data

The `load_data()` function checks whether the required CSV file exists before attempting to read it.

It also handles common loading problems, including:

- File not found
- Empty CSV files
- CSV parsing errors
- Other unexpected reading errors

If the dataset cannot be loaded successfully, the remaining data-processing options are not allowed to continue.

### 2. Clean Data

The `clean_data()` function creates a working copy of the loaded DataFrame before cleaning.

This helps protect the originally loaded dataset until the cleaning process has completed successfully.

The cleaning process checks for:

#### Missing Values

The program identifies missing values and asks the user whether rows containing missing data should be removed.

The response is standardised using:

```python
.strip().lower()
```

This allows inputs such as `YES`, `Yes`, or ` yes ` to be interpreted consistently.

#### Duplicate Records

Duplicate rows are identified and removed.

#### Timestamp Validation

The timestamp column is converted to a valid datetime format.

Invalid timestamp values are converted to missing datetime values so they can be identified and handled.

#### Energy Consumption Validation

The energy consumption column is converted to numeric format.

The program checks for:

- Invalid numeric values
- Missing numeric values
- Negative energy consumption values

#### Cost Validation

The cost column is also converted to numeric format.

The program checks for:

- Invalid numeric values
- Missing numeric values
- Negative cost values

#### Location Cleaning

Leading and trailing spaces are removed from location values.

The program also checks for blank or invalid location entries.

If unresolved problems remain after cleaning, the cleaned result is not used to replace the main dataset.

---

## Data Summary

The `data_summary()` function provides an overview of the cleaned dataset.

The summary includes:

- Total number of records
- Number of unique locations
- Total energy consumption
- Average energy consumption
- Minimum energy consumption
- Maximum energy consumption
- Total cost
- Average cost
- Minimum cost
- Maximum cost
- Earliest timestamp
- Latest timestamp

The summary is only available after the data has been successfully loaded and cleaned.

---

## Data Visualisation

The `data_visualisation()` function produces two visualisations using Matplotlib.

### Energy Consumption vs Cost

A scatter plot is used to examine the relationship between energy consumption and cost.

This helps show whether higher levels of energy consumption are associated with higher costs.

### Energy Consumption Over Time

A line chart is used to display changes in energy consumption over time.

The dataset is sorted by timestamp before the line chart is produced so that the observations appear in chronological order.

---

## Program State Management

The application uses variables to keep track of the current state of the program.

```python
df_data = None
data_cleaned = False
```

These variables help prevent the user from performing operations in the wrong order.

For example:

- Data cannot be cleaned before it has been loaded.
- Summary statistics cannot be displayed before cleaning is complete.
- Visualisations cannot be generated before cleaning is complete.

A temporary cleaned result is used before updating the main dataset. This prevents unsuccessful cleaning attempts from overwriting a previously valid dataset.

---

## Error Handling

The application uses exception handling to improve reliability.

Examples include handling:

- Missing files
- Empty datasets
- CSV parsing errors
- Invalid data types
- Unexpected errors during data cleaning

Clear messages are displayed to help the user understand what happened and what action may be required.

---

## Key Learning Outcomes

Through this project, I developed practical experience in:

- Structuring a Python application using functions
- Working with CSV data using pandas
- Cleaning and validating real-world data
- Managing missing and invalid values
- Using conditional logic and user input
- Applying defensive programming techniques
- Producing summary statistics
- Creating visualisations with Matplotlib
- Managing the state and flow of an interactive application
- Testing both successful and unsuccessful user actions

---

## Limitations and Possible Improvements

Possible future improvements to the application include:

- Checking automatically for all required column names before cleaning begins
- Providing additional visualisations
- Allowing the user to select different variables to analyse
- Exporting the cleaned dataset
- Saving summary statistics to a file
- Improving the menu interface
- Adding more detailed validation messages
- Adding automated tests for important functions

---

## Technologies Used

- Python 3.11.5
- pandas
- Matplotlib
- CSV data

---

## Author

**Salwa Olonade**

MSc Data Science and Artificial Intelligence
