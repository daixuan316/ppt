# 断点续传：直到文件大小等于服务端 Content-Length
param(
  [string]$Url,
  [string]$Dest,
  [int64]$Total = 0,
  [int]$MaxAttempts = 40
)

$ErrorActionPreference = "Continue"
$log = "$Dest.log"

function Log($m) {
  $line = "{0}  {1}" -f (Get-Date -Format "HH:mm:ss"), $m
  Write-Output $line
  Add-Content -Path $log -Value $line -Encoding UTF8
}

# 服务端大小：优先用 -Total 传入（部分镜像站不返回 Content-Length）
$total = $Total
if ($total -le 0) {
  $head = curl.exe -sIL --max-time 40 $Url 2>$null
  $lenLine = ($head | Select-String -Pattern "^content-length:\s*(\d+)" | Select-Object -Last 1)
  if ($lenLine) { $total = [int64]$lenLine.Matches[0].Groups[1].Value }
}
if ($total -le 0) { Log "拿不到文件大小，请用 -Total 传入字节数"; exit 2 }
Log ("目标大小 {0:N1} MB ({1} bytes)" -f ($total / 1MB), $total)

$stall = 0
for ($i = 1; $i -le $MaxAttempts; $i++) {
  $have = 0
  if (Test-Path $Dest) { $have = (Get-Item $Dest).Length }
  if ($have -ge $total) { break }
  Log ("第 {0} 次续传：已有 {1:N1} MB / {2:N1} MB" -f $i, ($have / 1MB), ($total / 1MB))

  curl.exe -s -C - -o $Dest --max-time 900 --speed-limit 20000 --speed-time 40 $Url 2>$null

  $now = if (Test-Path $Dest) { (Get-Item $Dest).Length } else { 0 }
  if ($now -le $have) {
    $stall++
    Log ("没有进展（{0}/3），等待 10 秒" -f $stall)
    Start-Sleep -Seconds 10
    if ($stall -ge 3) { Log "连续 3 次无进展，终止"; break }
  } else {
    $stall = 0
    Log ("进展 +{0:N1} MB → {1:N1} MB（{2:P1}）" -f (($now - $have) / 1MB), ($now / 1MB), ($now / $total))
  }
}

$final = (Get-Item $Dest).Length
Log ("结束：{0:N1} MB / {1:N1} MB  {2}" -f ($final / 1MB), ($total / 1MB), $(if ($final -ge $total) { "完整 OK" } else { "不完整" }))
if ($final -lt $total) { exit 1 } else { exit 0 }
