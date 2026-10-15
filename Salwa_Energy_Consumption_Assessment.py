# Python version used for this assessment: 3.11.5

# These libraries support reading, cleaning, summarising and visualising the dataset.

import pandas as pd  # Pandas is used to read and work with the tabular data stored in the CSV file.
from os import path  # Path is used to check that the CSV file exists before the program tries to load it.
import matplotlib.pyplot as plt  # Matplotlib is used to create visualisations from the energy consumption data.

# Keeping the loading process in a function allows it to be reused when the user selects the load option.

def load_data():
    # Checking that the file exists first prevents the program from trying to open a missing dataset.
    if path.exists("energy_consumption_data.csv"):

        # Error handling keeps the application running if the CSV exists but cannot be read correctly.
        try:
            energy_consumption = pd.read_csv("energy_consumption_data.csv")
            print("Dataset loaded successfully")
            return energy_consumption

        except (pd.errors.ParserError, pd.errors.EmptyDataError):
            print("There is a problem reading the CSV file")
            return None

    else:
        print("File not found")
        return None
    
# Keeping the cleaning process in a function allows it to be reused when the user selects the clean option.    

def clean_data(data):
    # The function stops here if no dataset has been loaded, preventing errors during cleaning.
    if data is None:
        print("No data available. Load the data first.")
        return None
    # The flag tracks whether any data-quality issue remains unresolved so the program does not report cleaning as successful when problems are still present.
    cleaning_complete = True
    # A copy is used so the original loaded data is not partly changed if cleaning fails before completion.
    working_data = data.copy()

    try:
        # Missing values are checked so possible data-quality issues can be identified and reported.
        missing_values = working_data.isnull().sum()
        missing_total = missing_values.sum()
        if missing_total > 0:
            print(f"Missing values found: {missing_total}")
            print(missing_values)
            missing_choice = input("Remove rows containing missing values? (yes/no): ").strip().lower()
            if missing_choice == "yes":
                working_data = working_data.dropna()
                print("Rows containing missing values have been removed.")
            elif missing_choice == "no":
                cleaning_complete = False
                print("The missing values remain in the dataset.")
            else:
                cleaning_complete = False
                print("Invalid choice.")
        else:
            print("No missing values found.")

        # Duplicate rows are counted because repeated records could affect totals and summary results.
        duplicate_rows = working_data.duplicated().sum()
        # Exact duplicate rows are removed because repeated records could make totals and averages inaccurate.
        if duplicate_rows > 0:
            working_data = working_data.drop_duplicates()
            print(f"Duplicate rows removed: {duplicate_rows}")
        else:
            print("No duplicate rows found.")

        # Converting the timestamp to datetime allows dates to be sorted and compared correctly.
        # Invalid dates are converted to missing datetime values so they can be detected.
        convert_timestamp = pd.to_datetime(
            working_data["Timestamp"],
            errors="coerce"
        )
        # Storing the converted timestamp values back in the dataframe ensures later functions use datetime values rather than text.
        working_data["Timestamp"] = convert_timestamp

        # Invalid or missing timestamps are counted after conversion so they can be reported.
        invalid_timestamp = convert_timestamp.isnull().sum()
        if invalid_timestamp > 0:
            print(f"Invalid timestamps found: {invalid_timestamp}")
            invalid_choice = input("Remove rows containing invalid timestamps? (yes/no): ").strip().lower()
            if invalid_choice == "yes":
                working_data = working_data.dropna(subset=["Timestamp"])
                print("Rows containing invalid timestamps have been removed.")
            elif invalid_choice == "no":
                cleaning_complete = False
                print("The invalid timestamps remain in the dataset.")
            else:
                cleaning_complete = False
                print("Invalid choice.")
        else:
            print("No invalid timestamps found.")

        # Invalid energy values are checked because energy consumption should contain numeric values for calculations and comparisons.
        energy_before_conversion = working_data["Energy Consumption (kWh)"]
        converted_energy = pd.to_numeric(
            energy_before_conversion,
            errors="coerce"
        )
        invalid_energy_mask = converted_energy.isnull() & energy_before_conversion.notnull()
        invalid_energy = invalid_energy_mask.sum()
        working_data["Energy Consumption (kWh)"] = converted_energy
        if invalid_energy > 0:
            print(f"Invalid energy values found: {invalid_energy}")
            invalid_energy_choice = input("Remove rows containing invalid energy? (yes/no): ").strip().lower()
            if invalid_energy_choice == "yes":
                working_data = working_data[~invalid_energy_mask]
                print("Rows containing invalid energy have been removed.")
            elif invalid_energy_choice == "no":
                cleaning_complete = False
                print("The invalid energy values remain in the dataset.")
            else:
                cleaning_complete = False
                print("Invalid choice.")
        else:
            print("No invalid energy values found.")

        
        # Negative energy values are checked because energy consumption should not normally be below zero.
        negative_energy = (working_data["Energy Consumption (kWh)"] < 0).sum()
        if negative_energy > 0:
            print(f"Negative energy values found: {negative_energy}")
            negative_energy_choice = input("Remove rows containing negative energy? (yes/no): ").strip().lower()
            if negative_energy_choice == "yes":
                working_data = working_data[working_data["Energy Consumption (kWh)"] >= 0]
                print("Rows containing negative energy have been removed.")
            elif negative_energy_choice == "no":
                cleaning_complete = False
                print("The negative energy values remain in the dataset.")
            else:
                cleaning_complete = False
                print("Invalid choice.")
        else:
            print("No negative energy values found.")

        # Invalid cost values are checked because cost should contain numeric values for calculations and comparisons.
        cost_before_conversion = working_data["Cost (USD)"]
        converted_cost = pd.to_numeric(
            cost_before_conversion,
            errors="coerce"
        )
        invalid_cost_mask = converted_cost.isnull() & cost_before_conversion.notnull()
        invalid_cost = invalid_cost_mask.sum()
        working_data["Cost (USD)"] = converted_cost
        if invalid_cost > 0:
            print(f"Invalid cost values found: {invalid_cost}")
            invalid_cost_choice = input("Remove rows containing invalid cost? (yes/no): ").strip().lower()
            if invalid_cost_choice == "yes":
                working_data = working_data[~invalid_cost_mask]
                print("Rows containing invalid cost have been removed.")
            elif invalid_cost_choice == "no":
                cleaning_complete = False
                print("The invalid cost values remain in the dataset.")
            else:
                cleaning_complete = False
                print("Invalid choice.")
        else:
            print("No invalid cost values found.")

            
        # Negative costs are checked because they may indicate an invalid or unexpected record.
        negative_cost = (working_data["Cost (USD)"] < 0).sum()
        if negative_cost > 0:
            print(f"Negative cost values found: {negative_cost}")
            cost_choice = input("Remove rows containing negative cost? (yes/no): ").strip().lower()
            if cost_choice == "yes":
                working_data = working_data[working_data["Cost (USD)"] >= 0]
                print("Rows containing negative cost have been removed.")
            elif cost_choice == "no":
                cleaning_complete = False
                print("The negative cost values remain in the dataset.")
            else:
                cleaning_complete = False
                print("Invalid choice.")
        else:
            print("No negative cost values found.")

        # Removing leading and trailing spaces keeps location names consistent when counting or comparing them.
        working_data["Location"] = working_data["Location"].str.strip()

        blank_location = (working_data["Location"] == "").sum()
        if blank_location > 0:
            print(f"Blank locations found: {blank_location}")
            blank_choice = input("Remove rows containing blank locations? (yes/no): ").strip().lower()
            if blank_choice == "yes":
                working_data = working_data[working_data["Location"] != ""]
                print("Rows containing blank locations have been removed.")
            elif blank_choice == "no":
                cleaning_complete = False
                print("The blank location values remain in the dataset.")
            else:
                cleaning_complete = False
                print("Invalid choice.")
        else:
            print("No blank locations found.")
            
        if cleaning_complete:
            return working_data
        else:
            print("Data cleaning was not completed because unresolved data-quality issues remain.")
            return None

    # These exceptions prevent the program from stopping if the dataset has missing columns or unexpected data types.
    except (KeyError, TypeError, ValueError, AttributeError):
        print("An error occurred while cleaning the data. Please check the dataset structure and data types.")
        return None
    
# Keeping the summary calculations together makes them reusable whenever the user chooses the summary option.

def data_summary(data):

    # Stop the function if no dataset has been loaded so calculations are not attempted on missing data.
    if data is None:
        print("No data available. Load the data first.")
        return None

    # Protect the application from stopping if the dataset has missing columns or unexpected data types.
    try:
        # These counts give the user context about the size of the dataset and how many locations are represented.
        number_of_records = len(data)
        print(f"Number of Records = {number_of_records}")

        unique_values = data["Location"].nunique()
        print(f"Number of Unique Locations = {unique_values}")

        # These statistics show overall energy use, the typical value, and the range between low and high consumption.
        total_energy = data["Energy Consumption (kWh)"].sum()
        # .2f: it keeps decimal values consistently displayed to two decimal places and makes the output easier to read
        print(f"Total Energy Consumption = {total_energy:.2f} kWh")

        average_energy = data["Energy Consumption (kWh)"].mean()
        print(f"Average Energy Consumption = {average_energy:.2f} kWh")

        min_energy = data["Energy Consumption (kWh)"].min()
        print(f"Minimum Energy Consumption = {min_energy:.2f} kWh")

        max_energy = data["Energy Consumption (kWh)"].max()
        print(f"Maximum Energy Consumption = {max_energy:.2f} kWh")

        # These values help the user understand total spending, typical cost, and the range of recorded costs.
        total_cost = data["Cost (USD)"].sum()
        print(f"Total Cost = {total_cost:.2f} USD")

        average_cost = data["Cost (USD)"].mean()
        print(f"Average Cost = {average_cost:.2f} USD")

        min_cost = data["Cost (USD)"].min()
        print(f"Minimum Cost = {min_cost:.2f} USD")

        max_cost = data["Cost (USD)"].max()
        print(f"Maximum Cost = {max_cost:.2f} USD")

        # These dates show the time period covered by the dataset.
        min_timestamp = data["Timestamp"].min()
        print(f"Earliest Timestamp = {min_timestamp}")

        max_timestamp = data["Timestamp"].max()
        print(f"Latest Timestamp = {max_timestamp}")

    # These exceptions handle problems caused by missing columns, unsuitable data types, or unexpected values.
    except (KeyError, TypeError, ValueError):
        print("An error occurred while generating the data summary. Please check the dataset structure and data types.")
        
# Keeping the visualisations in one function allows the charts to be displayed whenever the user selects the visualisation option.

def data_visualisation(data):
    # Stop the function if no data has been loaded, so plot is not attempted without available data
    if data is None:
        print("No data available. Load the data first.")
        return None
    try: 
        x_values = data["Energy Consumption (kWh)"]
        y_values = data["Cost (USD)"]
        # A scatter plot is used to show whether there is a relationship between energy consumption and cost.
        plt.scatter(x_values, y_values)
        plt.xlabel("Energy Consumption (kWh)")
        plt.ylabel("Cost (USD)")
        plt.title("Energy Consumption vs Cost")
        plt.show()
        # The data is sorted by timestamp so the line chart follows the correct chronological order.
        sorted_data = data.sort_values("Timestamp")
        x_values = sorted_data["Timestamp"]
        y_values = sorted_data["Energy Consumption (kWh)"]
        # A line chart is used to show how energy consumption changes over time.
        plt.plot(x_values, y_values) 
        plt.xlabel("Timestamp")
        plt.ylabel("Energy Consumption (kWh)")
        plt.title("Time-Based Energy Trend")
        plt.show()
        
    # These exceptions handle problems caused by missing columns, unsuitable data types, or unexpected values.
    except (KeyError, TypeError, ValueError):
        print("An error occurred while generating the data visualisation. Please check the dataset structure and data types.")

# The program starts without a dataset so None is used to show that no data has been loaded yet.        
data = None 
# The flag tracks whether cleaning has been completed so summary and visualisation cannot run on unprepared data
data_cleaned = False
# The loop keeps displaying the menu after each task so the user can perform several actions without restarting the program, and it only stops when Exit is selected.
while True:
    print("Menu Options")
    print("1. Load Data")
    print("2. Clean Data")
    print("3. View Data Summary")
    print("4. Visualise Data")
    print("0. Exit")
    # The user's choice is stored so the program can decide which feature to run.    
    choice = input("You selected: ")
        
    if choice == "1":
        data = load_data()
        # Loading a new dataset resets the cleaning status because the newly loaded data must be cleaned before it is analysed.    
        if data is not None:
            data_cleaned = False
            print("Data loaded. Please select option 2 to clean the data.")
        else:
            data_cleaned = False
            print("Loading attempt failed")

            
    elif choice == "2":
        if data is None:
            print("Please load the data first.")
        else:
            # The cleaning result is checked before replacing the current dataset so a cleaning error does not remove the successfully loaded data.
            temporary_cleaned_result = clean_data(data)
            if temporary_cleaned_result is not None:
                data = temporary_cleaned_result
                data_cleaned = True
                print("Data cleaning completed successfully.")
            else:
                data_cleaned = False
                
    elif choice == "3":
        if data is None:
            print("Please load the data first.")
        # Summary and visualisation are blocked until cleaning is complete so they use consistent and correctly prepared data.
        elif not data_cleaned:
            print("Please select option 2 to clean the data first.")
        else:
            data_summary(data)
                
    elif choice == "4":
        if data is None:
            print("Please load the data first.")
        elif not data_cleaned:
            print("Please select option 2 to clean the data first.")
        else:
            data_visualisation(data)
            
    elif choice == "0":
        print("Exiting program")
        # break is used here because selecting 0 should end the menu loop and close the application.
        break
            
    else:
        print("Invalid menu option")