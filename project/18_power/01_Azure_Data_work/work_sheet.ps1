#powershell.exe -executionpolicy bypass -file ".\work_sheet.ps1" 

$amount=100000
$rate=0.10
$time=365
$si=($amount*$rate*$time)/100
"Simple Interest is $si"
