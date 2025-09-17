import pandas as pd
import numpy as np
import datetime

## Novverah Adeen - Vera Institute Pre-Internship Assignment ##
## Processing Functions ## (functions are easier for implementation across multiple files)

# function to load the dataset
def load_data(file_path):
    df = pd.read_excel(file_path)
    return df

# function to convert all columns names to lower case and snake case
def format_column_names(df):
    df.columns = [col.strip().lower().replace(" ", "_") for col in df.columns]
    return df

# function convert all values to datatypes
def convert_datatypes(df):
    
    # define a mapping of column names whose values should be non-numeric, to their appropriate dtypes
    dtype_mapping = {
        'jurisdiction_name': 'string',
        'date_of_highest_pop': 'datetime64[ns]',
    }

    # convert cols to datatype based on dict mapping
    for col, dtype in dtype_mapping.items():
        if col in df.columns:
            df[col] = df[col].astype(dtype)
    
    # convert all other columns to numeric (int), w/non-numeric vals to NaN
    for col in df.columns:
        if col not in dtype_mapping:
            df[col] = pd.to_numeric(df[col], errors='coerce').astype('Int64')
    
    return df

#function to combine reporting year and month into new column reporting date, last day of month
def combine_reporting_date(df):
    df['reporting_date'] = pd.to_datetime(
        df['reporting_year'].astype(str) + '-' + df['reporting_month'].astype(str)) + pd.offsets.MonthEnd(0)
    return df

# function to reorder columns: reporting_date as 1st col, jurisdiction_name becomes 2nd col by default anyways (assumption here)
def reorder_columns(df):
    cols = df.columns.tolist()
    cols.insert(0, cols.pop(cols.index('reporting_date')))
    
    #drop reporting_year and reporting_month cols
    cols.remove('reporting_year')
    cols.remove('reporting_month')

    return df[cols]

def process_data(filename):
    # load data
    df = load_data(filename)

    # format column names
    df = format_column_names(df)

    # convert all values to their respective datatypes
    df = convert_datatypes(df)

    # combine reporting year and month into new column reporting date
    df = combine_reporting_date(df)

    # reorder columns: reporting_date as 1st col, jurisdiction_name as 2nd col by default
    df = reorder_columns(df)

    return df

# file list of downloaded excel files from query website
file_list = [
    'July2024JailReport.xlsx',
    'Aug2024JailReport.xlsx',
    'Sept2024JailReport.xlsx'
    ]

for file in file_list:
    # process data
    processed_df = process_data(file)

    # write processed data to csv
    output_file = file.replace('.xlsx', '_processed.csv')
    processed_df.to_csv(output_file, index=False)
    
    # debug: print confirm
    print(f"Processed data written to {output_file}")


