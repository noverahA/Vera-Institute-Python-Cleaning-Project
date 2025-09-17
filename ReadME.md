## Vera Institute Pre-internship Assignment
### By: Noverah Adeen

## Introduction
This project is a python script that ingests jail reports from the months July, August, and September 2024, processes it according to the below specifications, and outputs the processed data to a csv file.
Data was obtained from [BSCC Jail Profile System](https://jpjdreporting.bscc.ca.gov/jps-query)


## Assumptions and Approach
Given that each data excel file was required to be individually processed by the python script, I implemented all processing behaviors as functions for modularity and scalability, and a main processing function that executes all cleaning functions and produces the desired csv file. 

Assumptions I made included:
- All columns were needed, in the correct placement, and an integral part of the data. This informed my decision to simply move the reporting date column to the front, as this would automatically make the jurisdiction name column the 2nd one, per instructions.
- I assumed that aside from the jurisdiction name column and the date columns, all other columns were required to have whole integer values. This informed my decision to establish all other columnn data types as integers, specifically int64, which allows for nullable values!
- I assumed the data files were safe and uncorrupted, with any missing information assumed to be intentional, removing the need to implement security measures or handle edge cases related to corrupted data at any point in the pipeline.

In term of my approach, I first developed all the cleaning functions in jupyter notebook to be able to visualize the data changes, and to ensure that the functions correctly handled the data as intended. Cleaning functions were implemented from their scope, with behaviors of a larger scope executed first before diving into the more specific behaviors. I also implemented a function approach for effective organization and modularity. Some obstacles that arose were handling spaces in the column names- for example, the column names had to be stripped of spaces in the beginning and end to ensure that further down the line, correct processing of column data types took place. Another was ensuring that np.nan values were implemented while the integer datatype was maintained, when converting column data types.  The solution to this was to convert values at after converting non-numeric values to NaN, by appending "astype('Int64')" last.
Note: I was able to implement a majority of the cleaning functions, with the exception of stripping the jurisdiction_name column to only containing the county name.

# Files:
- `process_Data.py`: Main Python script for data cleaning
- `July2024JailReport.xlsx`, `August2024JailReport.xlsx`, `September2024JailReport.xlsx`: Raw input files
- `July2024JailReport_processed.csv`, `Aug2024JailReport_processed.csv`, `Sept2024JailReport_processed.csv`: Cleaned output files
- `notebook.ipynb` : The Jupyter notebook from which I developed and tested my functions 
- `README.md`: The current documentation file you are reading XD

# To download files: 
- For individual files: go to the desired file, click the name to open it and press the Download button (or the Raw button and then right-click and choose "Save as").
- For the entire project, click the green "Code" button, select “Download ZIP”. Then unzip the folder on your computer to access all the files.
- Or [Access the files in Google Drive](https://drive.google.com/drive/folders/1AAf3WiksVfIbkvyHN0I5yub_UFQNmEy2?usp=sharing)
 
