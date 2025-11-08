import pandas as pd
import openpyxl
from openpyxl.styles import Font, PatternFill

# Step 1: 
# Load/Pull the Excel file with singel sheet i.e work_data sheet thru VS CODE.
excel_sheet = pd.read_excel('work_sheet.xlsx', sheet_name=None)

# Step 2:
# open work_data sheet from work_sheet.xlsx excel file.
sheet1 = excel_sheet['work_data']
print("Data from 'work_data':")
print(sheet1)

print("\n-----------------\n")

# class ccm:
#     def __init__(self, CCM):
#         pass
#         self.CCM ='CCM'
# ccm = ccm(sheet1['CCM'])

# Step 3: {Work Column by Colume}
print('#----------------------------------------$$$$$$$$$$>>> Summary Column Extration Started <<$$$$$----------------')
print()
# Extract a Summary column Data from a sheet
Summary = sheet1['Summary']
print("We are getting Summary column data - Extracted 'Summary' column - Data")
print(Summary)


#Step 4: {Save to new file with Summary column Data}
#Create a new file to save Summary column data
output_file = 'updated_work_sheet.xlsx'

# Need to "implement CCM" condition here


# Step 5:
#df.to_csv(output_file, index=False)
#df.to_csv(output_file, index=False)
Summary.to_excel("updated_work_sheet.xlsx", index=True)
print(f"Summary - Data saved to {output_file}")
print()
print('#---------------------------------------->>>>{{{{__ Summary Column Extration has completed __}}}}  ----------------')
print()


# Load the Excel file into a pandas DataFrame
#file_path = 'work_sheet.xlsx'  # Replace with your Excel file name
file_path = 'updated_work_sheet.xlsx'
df = pd.read_excel(file_path)

# Define the column to filter and the specific word to search for
column_name = 'Summary'  # Replace with the actual column name
word_to_filter = 'CCM'   # Replace with the word you want to filter by

# Filter the DataFrame
# This creates a boolean Series where True indicates the word is present in the cell
# Then, it uses this Series to select only the rows where the condition is True
filtered_df = df[df[column_name].astype(str).str.contains(word_to_filter, case=False, na=False)]

# Display the filtered data
print("Filtered DataFrame:")
print(filtered_df)

# Optional: Save the filtered data to a new Excel file
output_file_path = 'filtered_CCM_summary_data.xlsx'
filtered_df.to_excel(output_file_path, index=False)
print(f"\nFiltered data saved to {output_file_path}")