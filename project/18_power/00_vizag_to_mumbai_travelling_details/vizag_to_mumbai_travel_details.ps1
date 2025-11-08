#powershell.exe -executionpolicy bypass -file ".\worksheet.ps1" .

$breakfast_mumbai_terminal_1=650
$lunch_at_indian_gate=700
$sum=$breakfast_mumbai_terminal_1 + $lunch_at_indian_gate
write-output $sum

$dinner_at_hotel_park_plaza=1200
$snacks_and_tea=300
$total_daily_expenses=$sum + $dinner_at_hotel_park_plaza + $snacks_and_tea
write-output $total_daily_expenses

$customer_first_name="PALAKILA"
$customer_last_name="HARIKRISHNA"
$customer_full_name="$customer_first_name + $customer_last_name"
write-output $customer_full_name
write-output $customer_full_name.length
$customer_email="$customer_first_name.ToLower() + '.' + $customer_last_name.ToLower() + '@gmail.com'"
write-output $customer_email
$customer_phone_number="9876543210"
write-output $customer_phone_number
$customer_address="123, Main Street, City, Country"
write-output $customer_address
$customer_age=90
write-output $customer_age
$customer_membership_status=$true
write-output $customer_membership_status
$customer_total_purchases=1500.75
write-output $customer_total_purchases
$customer_last_purchase_date="2023-10-01"
write-output $customer_last_purchase_date
$customer_notes="Preferred customer, interested in new products."
write-output $customer_notes
$customer_full_profile=@{
    FullName         = $customer_full_name
    Email            = $customer_email
    PhoneNumber      = $customer_phone_number
    Address          = $customer_address
    Age              = $customer_age
    MembershipStatus = $customer_membership_status
    TotalPurchases   = $customer_total_purchases
    LastPurchaseDate = $customer_last_purchase_date
    Notes            = $customer_notes
}
write-output $customer_full_profile
$customer_full_profile_json=$customer_full_profile | ConvertTo-Json
write-output $customer_full_profile_json
$customer_full_profile_from_json=$customer_full_profile_json | ConvertFrom-Json
write-output $customer_full_profile_from_json
$customer_full_profile_from_json.Age=31
write-output $customer_full_profile_from_json
$customer_full_profile_from_json.TotalPurchases+=250.25
write-output $customer_full_profile_from_json
$customer_full_profile_from_json.MembershipStatus=$false
write-output $customer_full_profile_from_json
$customer_full_profile_from_json.Notes+=" Updated membership status."
write-output $customer_full_profile_from_json
$customer_full_profile_updated_json=$customer_full_profile_from_json | ConvertTo-Json
write-output $customer_full_profile_updated_json
$customer_full_profile_updated=$customer_full_profile_updated_json | ConvertFrom-Json
write-output $customer_full_profile_updated
$customer_full_profile_updated_json_file_path="customer_profile.json"
$customer_full_profile_updated_json | Out-File -FilePath $customer_full_profile_updated_json_file_path
$customer_profile_from_file=Get-Content -Path $customer_full_profile_updated_json_file_path
$customer_profile_from_file_json=$customer_profile_from_file | ConvertFrom-Json
write-output $customer_profile_from_file_json


$office_rent=15000
$office_utilities=2000
$office_maintenance=1000
$office_misc=500
$total_office_expenses=$office_rent + $office_utilities + $office_maintenance + $office_misc
write-output $total_office_expenses
$monthly_salary=400000
$annual_salary=$monthly_salary * 12
write-output $annual_salary
$annual_expenses=($sum * 365) + ($total_office_expenses * 12) + $annual_salary
write-output $annual_expenses
$annual_revenue=5000000
$annual_profit=$annual_revenue - $annual_expenses
write-output $annual_profit
$profit_margin=($annual_profit / $annual_revenue) * 100
write-output $profit_margin
if ($profit_margin -gt 20) {
    write-output "The business is healthy with a profit margin of $profit_margin%"
} else {
    write-output "The business needs improvement with a profit margin of $profit_margin%"
}
$desired_profit_margin=25
$required_annual_profit=($desired_profit_margin / 100) * $annual_revenue
$required_annual_expenses=$annual_revenue - $required_annual_profit
write-output $required_annual_expenses
$expense_reduction_needed=$annual_expenses - $required_annual_expenses
write-output $expense_reduction_needed
$expense_reduction_percentage=($expense_reduction_needed / $annual_expenses) * 100
write-output $expense_reduction_percentage
if ($expense_reduction_percentage -gt 0) {
    write-output "To achieve a profit margin of $desired_profit_margin%, expenses need to be reduced by $expense_reduction_percentage%"
} else {
    write-output "No expense reduction needed to achieve a profit margin of $desired_profit_margin%"
}
$monthly_expense_budget=($annual_expenses / 12)
write-output $monthly_expense_budget
$weekly_expense_budget=($annual_expenses / 52)
write-output $weekly_expense_budget
$daily_expense_budget=($annual_expenses / 365)
write-output $daily_expense_budget
if ($daily_expense_budget -lt $sum) {
    write-output "Daily expense budget of $daily_expense_budget is less than current daily expenses of $sum. Consider cutting down on daily expenses."
} else {
    write-output "Daily expense budget of $daily_expense_budget is sufficient for current daily expenses of $sum."
}
$monthly_savings_goal=1000000
$annual_savings_goal=$monthly_savings_goal * 12
write-output $annual_savings_goal
$adjusted_annual_expenses=$annual_expenses - $annual_savings_goal
write-output $adjusted_annual_expenses
$adjusted_profit_margin=($annual_revenue - $adjusted_annual_expenses) / $annual_revenue * 100
write-output $adjusted_profit_margin
if ($adjusted_profit_margin -gt $desired_profit_margin) {
    write-output "With a savings goal of $monthly_savings_goal per month, the adjusted profit margin is $adjusted_profit_margin%, which is above the desired profit margin of $desired_profit_margin%."
} else {
    write-output "With a savings goal of $monthly_savings_goal per month, the adjusted profit margin is $adjusted_profit_margin%, which is below the desired profit margin of $desired_profit_margin%. Consider revising the savings goal."
}
$investment_return_rate=10
$annual_investment_return=($annual_revenue * $investment_return_rate) / 100
write-output $annual_investment_return
$total_annual_income=$annual_revenue + $annual_investment_return
write-output $total_annual_income
$final_annual_profit=$total_annual_income - $annual_expenses
write-output $final_annual_profit
$final_profit_margin=($final_annual_profit / $total_annual_income) * 100
write-output $final_profit_margin
if ($final_profit_margin -gt $desired_profit_margin) {
    write-output "With an investment return rate of $investment_return_rate%, the final profit margin is $final_profit_margin%, which is above the desired profit margin of $desired_profit_margin%."
} else {
    write-output "With an investment return rate of $investment_return_rate%, the final profit margin is $final_profit_margin%, which is below the desired profit margin of $desired_profit_margin%. Consider increasing the investment return rate or reducing expenses."
}
$contingency_fund_percentage=10
$contingency_fund=($annual_expenses * $contingency_fund_percentage) / 100
write-output $contingency_fund
$total_annual_expenses_with_contingency=$annual_expenses + $contingency_fund
write-output $total_annual_expenses_with_contingency
$final_annual_profit_with_contingency=$annual_revenue - $total_annual_expenses_with_contingency
write-output $final_annual_profit_with_contingency
$final_profit_margin_with_contingency=($final_annual_profit_with_contingency / $annual_revenue) * 100
write-output $final_profit_margin_with_contingency
if ($final_profit_margin_with_contingency -gt $desired_profit_margin) {
    write-output "With a contingency fund of $contingency_fund_percentage%, the final profit margin is $final_profit_margin_with_contingency%, which is above the desired profit margin of $desired_profit_margin%."
} else {
    write-output "With a contingency fund of $contingency_fund_percentage%, the final profit margin is $final_profit_margin_with_contingency%, which is below the desired profit margin of $desired_profit_margin%. Consider adjusting the contingency fund percentage or reducing expenses."
}
$annual_expenses_inflation_rate=5
$inflated_annual_expenses=$annual_expenses * (1 + $annual_expenses_inflation_rate / 100)
write-output $inflated_annual_expenses
$inflated_profit_margin=($annual_revenue - $inflated_annual_expenses) / $annual_revenue * 100
write-output $inflated_profit_margin
if ($inflated_profit_margin -gt $desired_profit_margin) {
    write-output "With an annual expenses inflation rate of $annual_expenses_inflation_rate%, the inflated profit margin is $inflated_profit_margin%, which is above the desired profit margin of $desired_profit_margin%."
} else {
    write-output "With an annual expenses inflation rate of $annual_expenses_inflation_rate%, the inflated profit margin is $inflated_profit_margin%, which is below the desired profit margin of $desired_profit_margin%. Consider strategies to mitigate the impact of inflation on expenses."
}
$annual_revenue_growth_rate=10
$projected_annual_revenue=$annual_revenue * (1 + $annual_revenue_growth_rate / 100)
write-output $projected_annual_revenue
$projected_annual_profit=$projected_annual_revenue - $annual_expenses
write-output $projected_annual_profit
$projected_profit_margin=($projected_annual_profit / $projected_annual_revenue) * 100
write-output $projected_profit_margin
if ($projected_profit_margin -gt $desired_profit_margin) {
    write-output "With an annual revenue growth rate of $annual_revenue_growth_rate%, the projected profit margin is $projected_profit_margin%, which is above the desired profit margin of $desired_profit_margin%."
} else {
    write-output "With an annual revenue growth rate of $annual_revenue_growth_rate%, the projected profit margin is $projected_profit_margin%, which is below the desired profit margin of $desired_profit_margin%. Consider strategies to increase revenue growth."
}
$break_even_revenue=$annual_expenses
write-output $break_even_revenue    
if ($annual_revenue -ge $break_even_revenue) {
    write-output "The business is at or above the break-even point with annual revenue of $annual_revenue and break-even revenue of $break_even_revenue."
} else {
    write-output "The business is below the break-even point with annual revenue of $annual_revenue and break-even revenue of $break_even_revenue. Consider strategies to increase revenue or reduce expenses."
}
$monthly_revenue=$annual_revenue / 12
write-output $monthly_revenue
$monthly_expense_ratio=($monthly_revenue / ($annual_expenses / 12)) * 100
write-output $monthly_expense_ratio
if ($monthly_expense_ratio -gt 100) {
    write-output "The monthly expense ratio of $monthly_expense_ratio% indicates that expenses exceed revenue. Immediate action is needed to control costs."
} else {
    write-output "The monthly expense ratio of $monthly_expense_ratio% indicates that revenue covers expenses. Continue monitoring to maintain profitability."
}
$annual_tax_rate=30
$annual_tax=$annual_profit * ($annual_tax_rate / 100)
write-output $annual_tax
$net_annual_profit=$annual_profit - $annual_tax
write-output $net_annual_profit
$net_profit_margin=($net_annual_profit / $annual_revenue) * 100
write-output $net_profit_margin
if ($net_profit_margin -gt $desired_profit_margin) {
    write-output "After accounting for taxes, the net profit margin is $net_profit_margin%, which is above the desired profit margin of $desired_profit_margin%."
} else {
    write-output "After accounting for taxes, the net profit margin is $net_profit_margin%, which is below the desired profit margin of $desired_profit_margin%. Consider tax planning strategies to improve net profitability."
}
$annual_debt_payment=20000
$adjusted_annual_expenses_with_debt=$annual_expenses + $annual_debt_payment
write-output $adjusted_annual_expenses_with_debt
$adjusted_annual_profit_with_debt=$annual_revenue - $adjusted_annual_expenses_with_debt
write-output $adjusted_annual_profit_with_debt
$adjusted_profit_margin_with_debt=($adjusted_annual_profit_with_debt / $annual_revenue) * 100
write-output $adjusted_profit_margin_with_debt
if ($adjusted_profit_margin_with_debt -gt $desired_profit_margin) {
    write-output "With an annual debt payment of $annual_debt_payment, the adjusted profit margin is $adjusted_profit_margin_with_debt%, which is above the desired profit margin of $desired_profit_margin%."
} else {
    write-output "With an annual debt payment of $annual_debt_payment, the adjusted profit margin is $adjusted_profit_margin_with_debt%, which is below the desired profit margin of $desired_profit_margin%. Consider strategies to manage debt effectively."
}
$annual_investment=100000
$annual_investment_return_rate=8
$annual_investment_return=($annual_investment * $annual_investment_return_rate) / 100
write-output $annual_investment_return
$total_annual_income_with_investment=$annual_revenue + $annual_investment_return
write-output $total_annual_income_with_investment
$final_annual_profit_with_investment=$total_annual_income_with_investment - $annual_expenses
write-output $final_annual_profit_with_investment
$final_profit_margin_with_investment=($final_annual_profit_with_investment / $total_annual_income_with_investment) * 100
write-output $final_profit_margin_with_investment
if ($final_profit_margin_with_investment -gt $desired_profit_margin) {
    write-output "With an annual investment of $annual_investment at a return rate of $annual_investment_return_rate%, the final profit margin is $final_profit_margin_with_investment%, which is above the desired profit margin of $desired_profit_margin%."
} else {
    write-output "With an annual investment of $annual_investment at a return rate of $annual_investment_return_rate%, the final profit margin is $final_profit_margin_with_investment%, which is below the desired profit margin of $desired_profit_margin%. Consider increasing investment or improving return rates."
}
$annual_expense_audit_savings=($annual_expenses * 5) / 100
write-output $annual_expense_audit_savings
$revised_annual_expenses=$annual_expenses - $annual_expense_audit_savings
write-output $revised_annual_expenses
$revised_annual_profit=$annual_revenue - $revised_annual_expenses
write-output $revised_annual_profit
$revised_profit_margin=($revised_annual_profit / $annual_revenue) * 100
write-output $revised_profit_margin
if ($revised_profit_margin -gt $desired_profit_margin) {
    write-output "After an expense audit saving of 5%, the revised profit margin is $revised_profit_margin%, which is above the desired profit margin of $desired_profit_margin%."
} else {
    write-output "After an expense audit saving of 5%, the revised profit margin is $revised_profit_margin%, which is below the desired profit margin of $desired_profit_margin%. Consider further expense reduction strategies."
}
$annual_employee_bonus=($annual_salary * 10) / 100
write-output $annual_employee_bonus
$total_annual_expenses_with_bonus=$annual_expenses + $annual_employee_bonus
write-output $total_annual_expenses_with_bonus
$annual_profit_with_bonus=$annual_revenue - $total_annual_expenses_with_bonus
write-output $annual_profit_with_bonus
$profit_margin_with_bonus=($annual_profit_with_bonus / $annual_revenue) * 100
write-output $profit_margin_with_bonus
if ($profit_margin_with_bonus -gt $desired_profit_margin) {
    write-output "With an annual employee bonus of 10%, the profit margin is $profit_margin_with_bonus%, which is above the desired profit margin of $desired_profit_margin%."
} else {
    write-output "With an annual employee bonus of 10%, the profit margin is $profit_margin_with_bonus%, which is below the desired profit margin of $desired_profit_margin%. Consider adjusting the bonus percentage or finding other ways to boost profitability."
}
$annual_marketing_budget=($annual_revenue * 7) / 100
write-output $annual_marketing_budget
$total_annual_expenses_with_marketing=$annual_expenses + $annual_marketing_budget
write-output $total_annual_expenses_with_marketing
$annual_profit_with_marketing=$annual_revenue - $total_annual_expenses_with_marketing
write-output $annual_profit_with_marketing

#Install-Module -Name Az -Scope CurrentUser -Repository PSGallery -Force
#Import-Module -Name Az
#connect-azaccount
#Uninstall-Module -Name AzureRM.
#$date = Get-Date -Format "yyyy-MM-dd"
#echo $date
#$outputFilePath = "C:\Users\hapalakila\Downloads\AI_Basic_Project_19_09_2025\project\power\AzureResources-AllSubscriptions-$date.csv"
#remove-item -path "C:\Users\hapalakila\Downloads\AI_Basic_Project_19_09_2025\project\power\AzureResources-AllSubscriptions-$date.csv" -Force
#remove-item -path "C:\Users\hapalakila\Downloads\AI_Basic_Project_19_09_2025\project\power\AzureResources-AllSubscriptions-$date.csv", "C:\Users\hapalakila\Downloads\AI_Basic_Project_19_09_2025\project\power\AzureResources-AllSubscriptions2-$date.csv" -Force
#remove-item -path "C:\Users\hapalakila\Downloads\AI_Basic_Project_19_09_2025\project\power\*.csv"
#rm "C:\Users\hapalakila\Downloads\AI_Basic_Project_19_09_2025\project\power\AzureResources-AllSubscriptions-$date.csv"

# if (Test-Path "C:\Users\hapalakila\Downloads\AI_Basic_Project_19_09_2025\project\power\AzureResources-AllSubscriptions-$date.csv") {
#     remove-item -path "C:\Users\hapalakila\Downloads\AI_Basic_Project_19_09_2025\project\power\AzureResources-AllSubscriptions-$date.csv" -Force
# } else {
#     Write-Output "File does not exist, no need to delete or already deleted."
# }


write-output "Daily expenses and profit"
$Oct_11_th_breakfast=100
$Oct_11_th_lunch=200
$Oct_11_th_dinner=300
$total = $Oct_11_th_breakfast + $Oct_11_th_lunch + $Oct_11_th_dinner
write-output "Daily expenses and profit of Oct 11th =======>>>  $total"
$Oct_12_th_breakfast=150
$Oct_12_th_lunch=150
$Oct_12_th_dinner=150
$Oct_12_th_total=$Oct_12_th_breakfast + $Oct_12_th_lunch + $Oct_12_th_dinner
write-output "Oct 12th expenses and profile ======= $Oct_12_th_total"
$total_2_days_profile=$total + $Oct_12_th_total

$Oct_13_th_breakfast=400
$Oct_13_th_lunch=400
$Oct_13_th_dinner=400
$Oct_13_th_total=$Oct_13_th_breakfast + $Oct_13_th_lunch + $Oct_13_th_dinner
write-output "Oct 13th expenses and profile ======= $Oct_13_th_total"
$total_3_days_profile=$total + $Oct_12_th_total + $Oct_13_th_total
write-output "profit to company  ===== $total_3_days_profile"


#################### Working on CSV File #########################



#"SNO,Name,Date,Expenses,Profit" | Out-File -FilePath .\financial_data.csv
#Add-Content -Path .\financial_data.csv -Value @("2")
#Add-Content -Path .\financial_data.csv -Value @("4,Hari,10/11/2025,1000,500")


#------------------------------- 
# Log in to Azure
#Connect-AzAccount

# Get the current date for the filename
$date = Get-Date -Format "yyyy-MM-dd"
$outputFilePath = "C:\\Users\\hapalakila\\Downloads\\AI_Basic_Project_19_09_2025\\project\\power\\AzureResources-AllSubscriptions-$date.csv"

# Clear the file or create the headers if it doesn't exist
#"`"SubscriptionName`",`"ResourceName`",`"ResourceGroupName`",`"ResourceType`",`"Location`"" | Out-File $outputFilePath

# Get all subscriptions
#$subscriptions = Get-AzSubscription

# Loop through each subscription
# foreach ($sub in $subscriptions) {
#     Write-Output "Processing subscription: $($sub.Name)"
#     Set-AzContext -Subscription $sub.Id

#     # Get resources for the current subscription and append to the CSV
#     Get-AzResource | Select-Object @{N='SubscriptionName'; E={$sub.Name}}, Name, ResourceGroupName, ResourceType, Location | Export-Csv -Path $outputFilePath -Append -NoTypeInformation
# }

# Write-Output "Successfully exported all Azure resources to $outputFilePath"

#########################