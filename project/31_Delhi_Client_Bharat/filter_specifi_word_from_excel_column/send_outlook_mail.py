import win32com.client as win32
import os

# Define file paths and email details
#excel_file_path = r'C:\Users\hapalakila\Downloads\AI_Basic_Project_19_09_2025\project\31_sample_work\updated_work_sheet.xlsx'  # Replace with your file path
#os.getcwd()
#excel_file_path = r'C:\Users\hapalakila\Downloads\AI_Basic_Project_19_09_2025\project\31_Delhi_Client_Bharat\updated_work_sheet.xlsx'
filtered_excel_file_path = r'C:\Users\hapalakila\Downloads\AI_Basic_Project_19_09_2025\project\31_Delhi_Client_Bharat\filter_specifi_word_from_excel_column\filtered_CCM_summary_data.xlsx'  # Replace with your filtered file path
recipient_email = 'hapalakila@deloitte.com'
email_subject = 'Updated excel file - Review Required - filtered "CCM" Data'
email_body = '''

Dear Bharath,

 Kindly find the attached Excel file for your reference and only "Summary Column Data - CCM Data" and do the review on priority basis and Incase of any issue please feel free to reach out to me.

 Regards,
 PALAKILA HARIKRISHNA
 +91 7400 215 211'''

# --- Create and send the email ---

# Initialize the Outlook application
outlook = win32.Dispatch('Outlook.Application')
mail = outlook.CreateItem(0) # 0 represents an Outlook mail item

# Set email properties
mail.To = recipient_email
mail.Subject = email_subject
mail.Body = email_body

# Add the Excel attachment
mail.Attachments.Add(filtered_excel_file_path)

# To just display the email for review before sending:
# mail.Display()

# To send the email directly:
mail.Send()

print(f"Email send to Bharat and Email with attachment sent to {recipient_email} successfully and Kindly check your Outlook Sent Items.")
