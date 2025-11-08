<#
This PowerShell script automates quarterly backups for Azure resources, such as Virtual Machines (VMs), using Azure Backup. 

1) The script connects to your Azure account,
2) retrieves the specified Recovery Services vault and protected items, and triggers an on-demand backup for each item in Azure Recovery Services.

#>

<#

Prerequisites
Install the Az PowerShell module: The script uses Az cmdlets, so you must install the Azure Az PowerShell module.
Permissions: Ensure the user or service principal running the script has the necessary permissions to access the Recovery Services vault and trigger backups for the target resources. 

#>


<#

#########################################################################################
#
#                  ( Quarterly backup script for Azure VMs )
#
##########################################################################################
#>

# Requires the Az PowerShell module.
# Install-Module -Name Az -Scope CurrentUser -Repository PSGallery -Force

# --- Configuration Section ---
$subscriptionId = "<Your-Subscription-ID>"
$resourceGroupName = "<Your-Resource-Group-Name>"
$vaultName = "<Your-Recovery-Services-Vault-Name>"
$workloadType = "AzureVM" # or "AzureFiles" depending on the resource

# --- Script Starts Here ---

# Connect to your Azure account
Connect-AzAccount -SubscriptionId $subscriptionId

# Get the Recovery Services vault
$vault = Get-AzRecoveryServicesVault -Name $vaultName -ResourceGroupName $resourceGroupName

if (-not $vault) {
    Write-Error "Could not find vault '$vaultName' in resource group '$resourceGroupName'. Exiting."
    exit
}

# Get a list of all protected items (VMs in this case) in the vault
$protectedItems = Get-AzRecoveryServicesBackupItem -VaultId $vault.Id -WorkloadType $workloadType

if (-not $protectedItems) {
    Write-Warning "No protected items of type '$workloadType' found in vault '$vaultName'."
    exit
}

Write-Host "Found $($protectedItems.Count) protected item(s) to back up."

# Loop through each protected item and trigger an on-demand backup
foreach ($item in $protectedItems) {
    Write-Host "Starting on-demand backup for item: $($item.Name)"
    
    try {
        $backupJob = Backup-AzRecoveryServicesBackupItem -Item $item
        Write-Host "Backup job triggered for $($item.Name). Job ID: $($backupJob.JobID)"

        # You can wait for the job to complete if needed
        # Wait-AzRecoveryServicesBackupJob -Job $backupJob -TimeoutInMinutes 60
        
    } catch {
        Write-Error "Failed to start backup for $($item.Name). Error: $($_.Exception.Message)"
    }
}

Write-Host "Quarterly backup script finished."




<#


How to use the script
Customize the script: Fill in the required variables in the Configuration Section with your specific Azure details:
$subscriptionId
$resourceGroupName
$vaultName


2. Save the script: Save the code as a PowerShell file (e.g., Quarterly-Backup.ps1).

3. Schedule the task: You can schedule this script to run quarterly using one of these methods:
 3.1 Azure Automation Runbook: This is the recommended approach for automation in Azure. You can create an Automation Account, store the script as a runbook, and set a schedule to run it every three months.
 3.2 Windows Task Scheduler: If you have an on-premises machine or a dedicated VM with the Az module installed, you can create a scheduled task to run the script.
 3.3 GitHub Actions or Azure DevOps: Incorporate the script into a CI/CD pipeline for more advanced automation. 


Monitoring the backups
After the script runs, you can monitor the progress of the backup jobs in the Azure portal

Navigate to your Recovery Services vault.
Select Backup Jobs under the Monitoring section to view the status of all backup operations. 



########################################


Next steps




Would you like to learn how to set this up as an Azure Automation runbook?
This PowerShell script automates quarterly backups for Azure resources, such as Virtual Machines (VMs), using Azure Backup. The script connects to your Azure account, retrieves the specified Recovery Services vault and protected items, and triggers an on-demand backup for each item.




Prerequisites
Install the Az PowerShell module: The script uses Az cmdlets, so you must install the Azure Az PowerShell module.
Permissions: Ensure the user or service principal running the script has the necessary permissions to access the Recovery Services vault and trigger backups for the target resources.



Quarterly backup script for Azure VMs





powershell
# Requires the Az PowerShell module.
# Install-Module -Name Az -Scope CurrentUser -Repository PSGallery -Force

# --- Configuration Section ---
$subscriptionId = "<Your-Subscription-ID>"
$resourceGroupName = "<Your-Resource-Group-Name>"
$vaultName = "<Your-Recovery-Services-Vault-Name>"
$workloadType = "AzureVM" # or "AzureFiles" depending on the resource

# --- Script Starts Here ---

# Connect to your Azure account
Connect-AzAccount -SubscriptionId $subscriptionId

# Get the Recovery Services vault
$vault = Get-AzRecoveryServicesVault -Name $vaultName -ResourceGroupName $resourceGroupName

if (-not $vault) {
    Write-Error "Could not find vault '$vaultName' in resource group '$resourceGroupName'. Exiting."
    exit
}

# Get a list of all protected items (VMs in this case) in the vault
$protectedItems = Get-AzRecoveryServicesBackupItem -VaultId $vault.Id -WorkloadType $workloadType

if (-not $protectedItems) {
    Write-Warning "No protected items of type '$workloadType' found in vault '$vaultName'."
    exit
}

Write-Host "Found $($protectedItems.Count) protected item(s) to back up."

# Loop through each protected item and trigger an on-demand backup
foreach ($item in $protectedItems) {
    Write-Host "Starting on-demand backup for item: $($item.Name)"
    
    try {
        $backupJob = Backup-AzRecoveryServicesBackupItem -Item $item
        Write-Host "Backup job triggered for $($item.Name). Job ID: $($backupJob.JobID)"

        # You can wait for the job to complete if needed
        # Wait-AzRecoveryServicesBackupJob -Job $backupJob -TimeoutInMinutes 60
        
    } catch {
        Write-Error "Failed to start backup for $($item.Name). Error: $($_.Exception.Message)"
    }
}

Write-Host "Quarterly backup script finished."


How to use the script
Customize the script: Fill in the required variables in the Configuration Section with your specific Azure details:


$subscriptionId
$resourceGroupName
$vaultName


Save the script: Save the code as a PowerShell file (e.g., Quarterly-Backup.ps1).
Schedule the task: You can schedule this script to run quarterly using one of these methods:
Azure Automation Runbook: This is the recommended approach for automation in Azure. You can create an Automation Account, store the script as a runbook, and set a schedule to run it every three months.
Windows Task Scheduler: If you have an on-premises machine or a dedicated VM with the Az module installed, you can create a scheduled task to run the script.
GitHub Actions or Azure DevOps: Incorporate the script into a CI/CD pipeline for more advanced automation

Monitoring the backups
After the script runs, you can monitor the progress of the backup jobs in the Azure portal. 
Navigate to your Recovery Services vault.
Select Backup Jobs under the Monitoring section to view the status of all backup operations. 
Next steps
Would you like to learn how to set this up as an Azure Automation runbook?







#>