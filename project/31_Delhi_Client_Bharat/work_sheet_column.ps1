    $filePath = "C:\Users\hapalakila\Downloads\AI_Basic_Project_19_09_2025\project\31_sample_work\work_sheet.xlsx"
    $columnName = "work_data" # Or use the column number, e.g., 2 for the second column

    # If using column header:
    $columnData = Import-Excel -Path $filePath | Select-Object -ExpandProperty $columnName

    # If using column number (assuming you want to import only that column):
    # $columnData = Import-Excel -Path $filePath -ImportColumns 2 -HeaderName YourColumnHeader -DataOnly