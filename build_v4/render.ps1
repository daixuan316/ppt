param(
    [Parameter(Mandatory = $true)][string]$Pptx,
    [Parameter(Mandatory = $true)][string]$OutDir,
    [int]$Width = 1600,
    [int]$Height = 900
)

$ErrorActionPreference = 'Stop'
$Pptx = (Resolve-Path $Pptx).Path
New-Item -ItemType Directory -Force -Path $OutDir | Out-Null
Get-ChildItem -LiteralPath $OutDir -Filter *.PNG -ErrorAction SilentlyContinue | Remove-Item -Force

$app = New-Object -ComObject PowerPoint.Application
try {
    $pres = $null
    try {
        $pres = $app.Presentations.Open($Pptx, -1, 0, 0)
    } catch {
        Write-Output "open(withwindow=false) failed, retrying with window"
        $pres = $app.Presentations.Open($Pptx, -1, 0, -1)
    }
    $pres.Export($OutDir, 'PNG', $Width, $Height)
    $pres.Close()
} finally {
    $app.Quit()
    [System.Runtime.InteropServices.Marshal]::ReleaseComObject($app) | Out-Null
}
Get-ChildItem -LiteralPath $OutDir -Filter *.PNG | Measure-Object | ForEach-Object {
    Write-Output "$($_.Count) slides exported to $OutDir"
}
