import pandas as pd
import numpy as np
import os
import json
import csv
import pickle
import sqlite3
import sqlalchemy
import pyarrow as pa
import pyarrow.parquet as pq
#import pytables as pt

# Create a dictionary of lists - (data)
data = {
    'Name': ['ashok', 'Gowtham', 'anil'],
    'Age': [25, 23, 22],
}

# Convert the dictionary to a dataframe
df = pd.DataFrame(data)

print(df)
# Save the dataframe to a CSV file
df.to_csv('output.csv', index=False)
# Save the dataframe to a JSON file
df.to_json('output.json', orient='records', lines=True)
# Save the dataframe to an Excel file
df.to_excel('output.xlsx', index=False)
# Save the dataframe to a Parquet file
df.to_parquet('output.parquet', index=False)
# Save the dataframe to a Feather file
df.to_feather('output.feather')
# Save the dataframe to a HDF5 file
#df.to_hdf('output.h5', key='df', mode='w')
# Save the dataframe to a Stata file
df.to_stata('output.dta', write_index=False)
# Save the dataframe to a Pickle file
df.to_pickle('output.pkl')
# Save the dataframe to a SQL database
import sqlite3
conn = sqlite3.connect('output.db')
df.to_sql('people', conn, if_exists='replace', index=False)
conn.close()
# Save the dataframe to a HTML file
df.to_html('output.html', index=False)
# Save the dataframe to a LaTeX file
with open('output.tex', 'w') as f:
    f.write(df.to_latex(index=False))
# Save the dataframe to a CSV file with a different delimiter 
df.to_csv('output_semicolon.csv', sep=';', index=False)
# Save the dataframe to a CSV file with compression
df.to_csv('output_compressed.csv.gz', index=False, compression='gzip')
# Save the dataframe to a JSON file with indentation
df.to_json('output_indented.json', orient='records', lines=True, indent=4)
# Save the dataframe to an Excel file with multiple sheets
with pd.ExcelWriter('output_multiple_sheets.xlsx') as writer:
    df.to_excel(writer, sheet_name='Sheet1', index=False)
    df.to_excel(writer, sheet_name='Sheet2', index=False)  
# Save the dataframe to a Parquet file with compression
df.to_parquet('output_compressed.parquet', index=False, compression='snappy')
# Save the dataframe to a Feather file with compression
df.to_feather('output_compressed.feather', compression='zstd')
# Save the dataframe to a HDF5 file with compression
#df.to_hdf('output_compressed.h5', key='df', mode='w', complevel=9, complib='blosc')
# Save the dataframe to a Stata file with variable labels
df.to_stata('output_labeled.dta', write_index=False, variable_labels={'Name': 'Full Name', 'Age': 'Age in Years', 'City': 'City of Residence'})
# Save the dataframe to a Pickle file with protocol
df.to_pickle('output_protocol.pkl', protocol=4)
# Save the dataframe to a SQL database with a different table name
conn = sqlite3.connect('output_custom.db')
df.to_sql('custom_people', conn, if_exists='replace', index=False)
conn.close()
# Save the dataframe to a HTML file with a custom table class
df.to_html('output_custom.html', index=False, classes='table table-striped')
# Save the dataframe to a LaTeX file with custom formatting
with open('output_custom.tex', 'w') as f:
    f.write(df.to_latex(index=False, caption='People Data', label='tab:people'))
# Save the dataframe to a CSV file with a different encoding
df.to_csv('output_utf16.csv', index=False, encoding='utf-16')
# Save the dataframe to a JSON file with a different orientation
df.to_json('output_split.json', orient='split', lines=False)
# Save the dataframe to an Excel file with a password

#with pd.ExcelWriter('output_protected.xlsx', engine='xlsxwriter') as writer:
#    df.to_excel(writer, sheet_name='Sheet1', index=False)
##    workbook  = writer.book
#    worksheet = writer.sheets['Sheet1']
#    worksheet.protect('password')

# Save the dataframe to a Parquet file with a different engine
df.to_parquet('output_fastparquet.parquet', index=False, engine='fastparquet')
# Save the dataframe to a Feather file with a different version
df.to_feather('output_v2.feather', version=2)
# Save the dataframe to a HDF5 file with a different format
#df.to_hdf('output_table.h5', key='df', mode='w', format='table')
# Save the dataframe to a Stata file with a different version
df.to_stata('output_v118.dta', write_index=False, version=118)
# Save the dataframe to a Pickle file with compression
df.to_pickle('output_compressed.pkl', compression='gzip')
# Save the dataframe to a SQL database with a different connection
conn = sqlite3.connect('output_alternate.db')
df.to_sql('alternate_people', conn, if_exists='replace', index=False)
conn.close()
# Save the dataframe to a HTML file with a different table attributes
df.to_html('output_attributes.html', index=False, table_id='people_table', border=1)
# Save the dataframe to a LaTeX file with a different column format
with open('output_column_format.tex', 'w') as f:
    f.write(df.to_latex(index=False, column_format='|l|c|r|'))
# Save the dataframe to a CSV file with a different line terminator
df.to_csv('output_crlf.csv', index=False, line_terminator='\r\n')
# Save the dataframe to a JSON file with a different date format
df.to_json('output_dates.json', orient='records', date_format='iso', lines=True)
# Save the dataframe to an Excel file with a different engine
with pd.ExcelWriter('output_openpyxl.xlsx', engine='openpyxl') as writer:
    df.to_excel(writer, sheet_name='Sheet1', index=False)
# Save the dataframe to a Parquet file with a different partitioning
df.to_parquet('output_partitioned.parquet', index=False, partition_cols=['City'])
# Save the dataframe to a Feather file with a different compression level
df.to_feather('output_compression_level.feather', compression='lz4')
# Save the dataframe to a HDF5 file with a different compression library
#df.to_hdf('output_blosc.h5', key='df', mode='w', complevel=9, complib='blosc')
