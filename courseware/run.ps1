# ============================================================
#  一键运行课件（本地静态服务 + 自动打开浏览器）
#  用法：  powershell -ExecutionPolicy Bypass -File run.ps1
#          powershell -ExecutionPolicy Bypass -File run.ps1 -Port 9000 -NoBrowser
# ============================================================
param(
  [int]$Port = 8765,
  [switch]$NoBrowser
)

$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $MyInvocation.MyCommand.Definition
Set-Location $root

# ---- 找一个可用的 Python ----
$py = $null
foreach ($cand in @("python", "py")) {
  $cmd = Get-Command $cand -ErrorAction SilentlyContinue
  if ($cmd) { $py = $cmd.Source; break }
}
if (-not $py) {
  Write-Host "[X] 没有找到 Python。请安装 Python 3，或改用任何静态服务器打开 index.html。" -ForegroundColor Red
  exit 1
}

# ---- 端口占用则自动 +1 ----
function Test-PortFree([int]$p) {
  try {
    $l = [System.Net.Sockets.TcpListener]::new([System.Net.IPAddress]::Loopback, $p)
    $l.Start(); $l.Stop(); return $true
  } catch { return $false }
}
$startPort = $Port
while (-not (Test-PortFree $Port)) {
  $Port++
  if ($Port -gt $startPort + 20) {
    Write-Host "[X] 找不到空闲端口。" -ForegroundColor Red
    exit 1
  }
}

$url = "http://127.0.0.1:$Port/"

Write-Host ""
Write-Host "  AI 开源项目实操课 · 课件" -ForegroundColor Cyan
Write-Host "  ─────────────────────────────" -ForegroundColor DarkGray
Write-Host "  目录：$root"
Write-Host "  地址：$url" -ForegroundColor Green
Write-Host ""
Write-Host "  快捷键： ← → 翻页   N 讲稿   O 目录   T 计时   F 全屏   P 打印"
Write-Host "  关闭本窗口即停止服务。" -ForegroundColor DarkGray
Write-Host ""

$server = Start-Process -FilePath $py -ArgumentList @("-m", "http.server", "$Port", "--bind", "127.0.0.1") `
  -WorkingDirectory $root -PassThru -WindowStyle Hidden

Start-Sleep -Milliseconds 700

if (-not $NoBrowser) { Start-Process $url }

try {
  while (-not $server.HasExited) { Start-Sleep -Seconds 1 }
} finally {
  if (-not $server.HasExited) { Stop-Process -Id $server.Id -Force -ErrorAction SilentlyContinue }
  Write-Host "`n服务已停止。" -ForegroundColor DarkGray
}
