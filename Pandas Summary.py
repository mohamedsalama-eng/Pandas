# pandas_summary_complete.py
# Complete, clean, and fully commented pandas summary script for beginners.

import pandas as pd  # Data manipulation library
import numpy as np  # Numerical operations library

# ------------------------------
# PART 1: Reading and Exploring Data
# ------------------------------

# Load survey data and schema CSV files into DataFrames
df = pd.read_csv('data/survey_results_public.csv')  # Main survey data
sc_df = pd.read_csv('data/survey_results_schema.csv')  # Schema descriptions

# Show shape of DataFrame (rows, columns)
print(df.shape)  # Example output: (88883, 85)

# Show general info about DataFrame: columns, data types, non-null counts
print(df.info())

# Set display options to show all columns and rows when printing
pd.set_option('display.max_columns', 85)  # Show up to 85 columns
pd.set_option('display.max_rows', 85)  # Show up to 85 rows

# Preview first and last 5 rows of DataFrame
print(df.head())  # First 5 rows
print(df.tail())  # Last 5 rows

# ------------------------------
# PART 2: Creating and Accessing DataFrames
# ------------------------------

# Create a dictionary of sample person data
people = {
    "first": ['mohamed', 'ahmed', 'mona'],
    "last": ['ahmed', 'mohamed', 'ahmed'],
    "email": ['ahmed@gmail.com', 'mohamed@gmail.com', 'ahmed2@gmail.com']
}

# Convert dictionary into a DataFrame
df3 = pd.DataFrame(people)

# Access a single column (returns a Series)
print(df3['email'])  # Bracket notation
print(df3.email)  # Dot notation (avoid if column name conflicts with DataFrame methods)

# Access multiple columns at once (returns DataFrame)
print(df3[['first', 'last']])

# Get all column names
print(df3.columns)

# Access rows using integer-location based indexing
print(df3.iloc[0])  # First row
print(df3.iloc[[0, 1]])  # First two rows
print(df3.iloc[[0, 1], 2])  # Rows 0 & 1, third column

# Access rows and columns using label-based indexing
print(df3.loc[[0, 1], ['email', 'last']])

# Slicing with loc (rows and columns)
print(df.loc[0:2, 'Hobbyist'])  # First 3 rows of 'Hobbyist' column
print(df.loc[0:2, 'Hobbyist':'Employment'])  # Columns from 'Hobbyist' to 'Employment'

# ------------------------------
# PART 3: Indexing
# ------------------------------

# Set 'email' column as index, inplace modifies original DataFrame
df3.set_index('email', inplace=True)
print(df3.index)  # Show new index values

# Access rows by new index labels
print(df3.loc[['ahmed2@gmail.com', 'mohamed@gmail.com'], 'last'])

# Reset index to default integer index
df3.reset_index(inplace=True)

# Set index during CSV reading (faster)
df = pd.read_csv('data/survey_results_public.csv', index_col='Respondent')
sc_df = pd.read_csv('data/survey_results_schema.csv', index_col='Column')

# Access schema question text by column name
print(sc_df.loc['MgrIdiot', 'QuestionText'])

# Sort schema DataFrame by index (alphabetically)
sc_df.sort_index(inplace=True)

# ------------------------------
# PART 4: Filtering
# ------------------------------

# Filter rows where last name is 'ahmed'
filt = df3['last'] == 'ahmed'
print(df3[filt])  # Using mask
print(df3.loc[filt])  # Using loc with mask

# Filter people earning more than 70,000 USD
filt2 = df['ConvertedComp'] > 70000
print(df.loc[filt2, ['Country', 'LanguageWorkedWith', 'ConvertedComp']])

# Filter people from specific countries
countries = ['United States', 'India', 'United Kingdom', 'Germany']
filt3 = df['Country'].isin(countries)
print(df.loc[filt3, 'Country'])

# Filter people who work with Python
py_filter = df['LanguageWorkedWith'].str.contains('Python', na=False)
print(df.loc[py_filter, 'Country'])

# ------------------------------
# PART 5: Updating Data
# ------------------------------

# Rename all columns in df3
df3.columns = ['first_name', 'last_name', 'email']

# Lowercase all column names
df3.columns = [x.lower() for x in df3.columns]

# Replace spaces with underscores in column names
df3.columns = df3.columns.str.replace(' ', '_')

# Rename specific columns
df3.rename(columns={'last_name': 'last', 'first_name': 'first'}, inplace=True)

# Update an entire row
df3.loc[2] = ['mona', 'mohamed', 'monamohamed@gmail.com']

# Update specific values in a row
df3.loc[2, ['last', 'email']] = ['john', 'monahohn@gmail.com']

# Update single value using .at
df3.at[2, 'last'] = 'john'

# Update rows by condition
filt4 = df3['email'] == 'monahohn@gmail.com'
df3.loc[filt4, 'last'] = 'potato'

# Convert entire column to lowercase
df3['email'] = df3['email'].str.lower()

# Apply a custom function to a column
def update_name(email):
    return email.lower()
df3['email'] = df3['email'].apply(update_name)

# Apply function to each row (axis='columns')
print(df3.apply(len, axis='columns'))  # Number of columns in each row

# Apply function to each column (axis='index', default)
print(df3.apply(pd.Series.min))  # Minimum value in each column

# Apply function element-wise on whole DataFrame
print(df3.applymap(len))  # Length of each element

# Use map to substitute values in a Series (creates NaN for missing keys)
df3['first'] = df3['first'].map({'mohamed': 'ahmed', 'potato': 'elsied'})

# Use replace as a more robust alternative to map
df3['first'] = df3['first'].replace({'mohamed': 'ahmed', 'potato': 'elsied'})

# Rename a column in the main survey DataFrame
df.rename(columns={'ConvertedComp': 'salary_usd'}, inplace=True)

# ------------------------------
# PART 6: Combining and Splitting Columns
# ------------------------------

# Combine first and last name into a full_name column
df3['full_name'] = df3['first'] + ' ' + df3['last']

# Drop columns (not inplace, so df3 remains unchanged)
df3.drop(columns=['first', 'last'], inplace=False)

# Split full_name back into first and last columns
df3[['first', 'last']] = df3['full_name'].str.split(" ", expand=True)

# Append a single row (deprecated .append method replaced by concat)
new_row = pd.DataFrame([{'first': 'tony', 'last': 'alfredo'}])
df3 = pd.concat([df3, new_row], ignore_index=True)

# Create another DataFrame and append to df3
people2 = {
    "first": ['steve', 'mark'],
    "last": ['stark', 'cat'],
    "email": ['sadad@gmail.com', 'gfe@gmail.com']
}
df4 = pd.DataFrame(people2)
df3 = pd.concat([df3, df4], ignore_index=True)

# Drop row by index (not inplace)
df3.drop(index=4)

# Drop rows where last name is 'doe'
filt5 = df3['last'] == 'doe'
df3.drop(index=df3[filt5].index)

# ------------------------------
# PART 7: Sorting Data
# ------------------------------

# Reset example DataFrame
people = {
    "first": ['mohamed', 'ahmed', 'mona'],
    "last": ['ahmed', 'mohamed', 'ahmed'],
    "email": ['ahmed@gmail.com', 'mohamed@gmail.com', 'ahmed2@gmail.com']
}
df3 = pd.DataFrame(people)

# Sort DataFrame by a single column (descending)
print(df3.sort_values(by='last', ascending=False))

# Sort by multiple columns with mixed ascending order
print(df3.sort_values(by=['last', 'first'], ascending=[False, True], inplace=False))

# Sort by index
print(df3.sort_index())

# Sort a single column (Series)
print(df3['last'].sort_values())

# Sort main DataFrame by Country (asc) and ConvertedComp (desc)
df.sort_values(by=['Country', 'ConvertedComp'], ascending=[True, False], inplace=True)

# Get top 10 largest salaries (Series)
print(df['ConvertedComp'].nlargest(10))

# Get top 10 rows by largest salaries (DataFrame)
print(df.nlargest(10, 'ConvertedComp'))

# Get bottom 10 rows by smallest salaries
print(df.nsmallest(10, 'ConvertedComp'))

# ------------------------------
# PART 8: Aggregating Data
# ------------------------------

# Calculate median salary, ignoring NaNs
print(df['ConvertedComp'].median())

# Calculate median for all numeric columns
print(df.median())

# Get descriptive statistics for numeric columns
print(df.describe())

# Count non-null responses in ConvertedComp
print(df['ConvertedComp'].count())

# Count how many answered 'yes' or 'no' in Hobbyist column
print(df['Hobbyist'].value_counts())

# Look up question text in schema DataFrame
print(sc_df.loc['SocialMedia'])

# Get normalized (percentage) value counts of SocialMedia column
print(df['SocialMedia'].value_counts(normalize=True))

# ------------------------------
# PART 8 (continued): Grouping
# ------------------------------

# Group data by Country
Country_grp = df.groupby(['Country'])

# Get all rows for United States group
print(Country_grp.get_group('United States'))

# Get SocialMedia counts for India
print(Country_grp['SocialMedia'].value_counts().loc['India'])

# Get median salary for Germany
print(Country_grp['ConvertedComp'].median().loc['Germany'])

# Aggregate multiple statistics (median and mean) for ConvertedComp per country
print(Country_grp['ConvertedComp'].agg(['median', 'mean']))

# Alternative filtering instead of grouping for USA
filt6 = df['Country'] == 'United States'
print(df.loc[filt6]['SocialMedia'].value_counts())

# Count how many USA respondents know Python
print(df.loc[filt6]['LanguageWorkedWith'].str.contains('Python').sum())

# ------------------------------
# PART 9: Handling Missing Data
# ------------------------------

# Create sample DataFrame with missing data
people3 = {
    "first": ['mohamed', 'ahmed', 'mona', 'chris', np.nan, None, 'NA'],
    "last": ['ahmed', 'mohamed', 'ahmed', 'shafer', np.nan, np.nan, 'Missing'],
    "email": ['ahmed@gmail.com', 'mohamed@gmail.com', 'ahmed2@gmail.com', None, np.nan, None, None],
    "Age": ['33', '55', '63', '36', None, None, 'Missing']
}
df5 = pd.DataFrame(people3)

# Drop rows with any missing values
print(df5.dropna(axis='index', how='any'))

# Drop rows missing email address
print(df5.dropna(axis='index', how='any', subset=['email']))

# Drop rows where all values in subset are missing
print(df5.dropna(axis='index', how='all', subset=['last', 'email'], inplace=False))

# Replace custom missing value strings with np.nan
df5.replace("NA", np.nan, inplace=True)
df5.replace("Missing", np.nan, inplace=True)

# Check missing values mask
print(df5.isna())

# Fill missing values with a placeholder (non-inplace here)
print(df5.fillna("miss", inplace=False))

# Convert 'Age' column to numeric type (float)
df5['Age'] = df5['Age'].astype(float)

# Calculate mean of numeric columns
print(df5.mean(numeric_only=True))

# When reading CSV, specify additional NA values
na_vals = ['NA', 'Missing']
df = pd.read_csv('data/survey_results_public.csv', na_values=na_vals)

# Fix string years in YearsCode column, then convert to float
df['YearsCode'].replace('Less than 1 year', 0, inplace=True)
df['YearsCode'].replace('More than 50 years', 51, inplace=True)
df['YearsCode'] = df['YearsCode'].astype(float)
print(df['YearsCode'].mean())

# ------------------------------
# PART 10: Working with Dates and Times
# ------------------------------

# Load CSV with date parsing
date_df = pd.read_csv('ETH_1h.csv', parse_dates=['Date'])

# Convert 'Date' to datetime explicitly with format if needed
date_df['Date'] = pd.to_datetime(date_df['Date'], format="%Y-%m-%d %I-%p")

# Get day name of first row's date
print(date_df.loc[0, 'Date'].day_name())

# Filter rows where date is in 2020 or later
filt7 = date_df['Date'] >= '2020'
print(date_df.loc[filt7])

# Filter rows between two dates (2019 only)
filt8 = (date_df['Date'] >= pd.to_datetime('2019-01-01')) & (date_df['Date'] < pd.to_datetime('2020-01-01'))
print(date_df.loc[filt8])

# Set 'Date' column as index for easier time series handling
date_df.set_index('Date', inplace=True)

# Query all rows in 2019 by index slicing
print(date_df['2019'])

# Query rows between two dates using index
print(date_df.loc['2020-01-01':'2020-02-01'])

# Resample 'High' column from hourly to daily mean values
print(date_df['High'].resample('D').mean())

# Resample multiple columns weekly with aggregation functions
print(date_df.resample('W').agg({
    'Close': 'mean',
    'High': 'max',
    'Low': 'min',
    'Volume': 'sum'
}))
