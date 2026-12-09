param(
    [Parameter(Mandatory = $true)][string]$Pptx,
    [Parameter(Mandatory = $true)][string]$Pdf
)
$ErrorActionPreference = 'Stop'
$Pptx = (Resolve-Path $Pptx).Path
if (Test-Path $Pdf) { Remove-Item -LiteralPath $Pdf -Force }
$app = New-Object -ComObject PowerPoint.Application
try {
    $pres = $app.Presentations.Open($Pptx, -1, 0, 0)
    $pres.SaveAs($Pdf, 32)
    $pres.Close()
} finally {
    $app.Quit()
    [System.Runtime.InteropServices.Marshal]::ReleaseComObject($app) | Out-Null
}
Write-Output ("pdf saved: " + $Pdf)
