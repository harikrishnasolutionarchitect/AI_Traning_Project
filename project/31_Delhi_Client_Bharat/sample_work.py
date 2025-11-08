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
print('#---------------------------------------- Summary Column Extration Started ----------------')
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
print('#---------------------------------------- Summary Column Extration has completed ----------------')
print()


# print('#---------------------------------------- Status Column Extration has Started----------------#')
# print()
# # Extract a Status column Data from a sheet
# Status = sheet1['Status']
# print("We are getting Status column data - Extracted 'Status' column - Data")
# print(Status)

# #Step 4: {Save to new file with Status column Data}
# #Create a new file to save Status column data
# output_file = 'updated_work_sheet.xlsx'

# # Step 5:
# #df.to_csv(output_file, index=False)
# #df.to_csv(output_file, index=False)
# Status.to_excel("updated_work_sheet.xlsx", index=True)
# print(f"Status - Data saved to {output_file}")
# print()
# print('#------------------------------  Status Column Extration has Completed ----------------------------#')

# # Extract a specific column from a sheet
# Issue_key = 'Issue key'
# Issue_key2 = sheet1_df['Issue_key']
# print("Extracted 'Issue key' column:")
# print(Issue_key2)


# # Extract a specific column from a sheet
# name = 'Issue Type'
# name2 = sheet1_df['name']
# print("Extracted 'Issue Type' column:")
# print(name2)



def main():
    pass

if __name__ == "__main__":
    main()