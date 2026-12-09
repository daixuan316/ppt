# ============================================================
#  现场演示 0：断网也能回答的本地大模型
#  不联网、不 pull —— 模型由 models\导入模型.bat 从本地 GGUF 导入
#  用法： powershell -ExecutionPolicy Bypass -File labs\ollama_demo.ps1
#         ... -Prompt "你的问题" -NoThink
# ============================================================
param(
  [string]$Model = "qwen3:0.6b",
  [string]$Prompt = "用三句话给小学生解释什么是光合作用",
  [switch]$NoThink,
  [switch]$ThinkingDemo     # 先展示"思考过程"，再展示直答
)

$ErrorActionPreference = "Continue"
$root = Split-Path -Parent (Split-Path -Parent $MyInvocation.MyCommand.Definition)
$api = "http://127.0.0.1:11434"

function Test-Server {
  try { return (Invoke-WebRequest -Uri "$api/api/tags" -TimeoutSec 3 -UseBasicParsing).StatusCode -eq 200 }
  catch { return $false }
}

function Invoke-Model($prompt) {
  $body = @{ model = $Model; prompt = $prompt; stream = $false } | ConvertTo-Json -Compress
  $tmp = [System.IO.Path]::GetTempFileName()
  [System.IO.File]::WriteAllText($tmp, $body, (New-Object System.Text.UTF8Encoding($false)))
  $out = [System.IO.Path]::GetTempFileName()
  $t0 = Get-Date
  curl.exe -s --max-time 300 -X POST "$api/api/generate" -H "Content-Type: application/json" --data-binary "@$tmp" -o $out | Out-Null
  $elapsed = ((Get-Date) - $t0).TotalSeconds
  $json = [System.IO.File]::ReadAllText($out, [System.Text.Encoding]::UTF8) | ConvertFrom-Json
  Remove-Item $tmp, $out -Force -ErrorAction SilentlyContinue
  return @{ text = $json.response; tokens = $json.eval_count; seconds = $elapsed }
}

Write-Host ""
Write-Host "  本地大模型演示（完全离线）" -ForegroundColor Cyan
Write-Host "  ─────────────────────────────────────────────" -ForegroundColor DarkGray

# ---- 1. 服务 ----
if (-not (Test-Server)) {
  Write-Host "  服务没启动，正在拉起 ollama serve ..." -ForegroundColor Yellow
  Start-Process -FilePath "ollama" -ArgumentList "serve" -WindowStyle Hidden
  for ($i = 0; $i -lt 15; $i++) { Start-Sleep -Seconds 1; if (Test-Server) { break } }
}
if (-not (Test-Server)) {
  Write-Host "  [X] Ollama 没起来，请手动打开 Ollama 桌面程序" -ForegroundColor Red
  exit 1
}
Write-Host "  [OK] 服务就绪 $api" -ForegroundColor Green

# ---- 2. 模型 ----
$models = @()
try { $models = @((Invoke-WebRequest -Uri "$api/api/tags" -UseBasicParsing | ConvertFrom-Json).models | ForEach-Object { $_.name }) } catch { }
if ($models -notcontains $Model) {
  Write-Host "  [!] 本地没有 $Model，正在从 models\ 里的 GGUF 导入 ..." -ForegroundColor Yellow
  $mf = Join-Path $root "models\Modelfile.qwen3-0.6b"
  if (Test-Path $mf) {
    Push-Location (Join-Path $root "models")
    ollama create $Model -f (Split-Path $mf -Leaf) 2>&1 | Out-Null
    Pop-Location
  }
}
if (-not ($models -contains $Model)) {
  try { $models = @((Invoke-WebRequest -Uri "$api/api/tags" -UseBasicParsing | ConvertFrom-Json).models | ForEach-Object { $_.name }) } catch { }
}
if ($models -contains $Model) {
  Write-Host "  [OK] 模型 $Model 就绪" -ForegroundColor Green
} else {
  Write-Host "  [X] 没有 $Model。请先运行 models\导入模型.bat" -ForegroundColor Red
  exit 1
}
Write-Host ("  现有模型：" + ($models -join ", ")) -ForegroundColor DarkGray

# ---- 3. 演示 ----
Write-Host ""
Write-Host "  问题：$Prompt" -ForegroundColor White
Write-Host ""

if ($ThinkingDemo) {
  Write-Host "  ① 默认模式（会先「思考」，能看到它的推理过程）" -ForegroundColor Magenta
  $r = Invoke-Model $Prompt
  Write-Host $r.text.Trim() -ForegroundColor Gray
  Write-Host ("     [{0:N1} 秒 / {1} tokens]" -f $r.seconds, $r.tokens) -ForegroundColor DarkGray
  Write-Host ""
  Write-Host "  ② 加 /no_think（直接给答案，课堂更利索）" -ForegroundColor Magenta
  $r = Invoke-Model ("$Prompt /no_think")
  Write-Host (($r.text -replace '(?s)<think>.*?</think>', '').Trim()) -ForegroundColor Gray
  Write-Host ("     [{0:N1} 秒 / {1} tokens]" -f $r.seconds, $r.tokens) -ForegroundColor DarkGray
}
elseif ($NoThink) {
  $r = Invoke-Model ("$Prompt /no_think")
  Write-Host (($r.text -replace '(?s)<think>.*?</think>', '').Trim())
  Write-Host ("  [{0:N1} 秒 / {1} tokens]" -f $r.seconds, $r.tokens) -ForegroundColor DarkGray
}
else {
  $r = Invoke-Model $Prompt
  Write-Host $r.text.Trim()
  Write-Host ("  [{0:N1} 秒 / {1} tokens]" -f $r.seconds, $r.tokens) -ForegroundColor DarkGray
}

Write-Host ""
Write-Host "  ─────────────────────────────────────────────" -ForegroundColor DarkGray
Write-Host "  接下来可以做的三件事：" -ForegroundColor Cyan
Write-Host "   1. 拔掉网线，再问一次 —— 它照样回答（模型在你硬盘里）"
  Write-Host "   2. 追加 /no_think 再问 —— 对比「思考」与直答的差别"
Write-Host "   3. 问一个不存在的东西，看它怎么编："
Write-Host '      ollama run qwen3:0.6b "介绍一本 2019 年出版的研究中小学 AI 教育的专著，给出作者和 ISBN"'
Write-Host ""
