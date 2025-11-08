#powershell.exe -executionpolicy bypass -file ".\work_sheet.ps1" 
#Install-Module -Name Az -Scopre CurrentUser -Repository PSGallery -Force

#Install-Module -Name Az -AllowClobber -Scope CurrentUser

Write-Host "Starting Script"
get-date
Write-Host "Creating Resource Group"
New-AzResourceGroup -Name "mpdevcus-rg-ccoe" -Location "EastUS"
New-AzResourceGroup -Name "mpdevcus-rg-ccoe" -Location "SouthCentralUS"
Get-AzResourceGroup -Name "mpdevcus-rg-ccoe"
#Remove-AzResourceGroup -Name "mpdevcus-rg-ccoe" -Force
#Write-Host "Resource Group Deleted"
foreach ($rg in Get-AzResourceGroup) { Write-Host $rg.ResourceGroupName }

get-date
Write-Host "Resource Group Created"
get-date
Write-Host "Script Completed"
get-date
#pause
#powershell.exe -executionpolicy bypass -file ".\work_sheet.ps1"
#pause
#.\work_sheet.ps1
#pause
#exit




