# ============================================================
#  离线包自检：模型 / 依赖 / ollama / 演示脚本
#  用法： powershell -ExecutionPolicy Bypass -File prepare-offline.ps1
#         powershell -ExecutionPolicy Bypass -File prepare-offline.ps1 -Full   # 再跑一次真实推理
# ============================================================
param([switch]$Full)

$ErrorActionPreference = "Continue"
$root = Split-Path -Parent $MyInvocation.MyCommand.Definition
Set-Location $root

# 统一编码：否则 python 输出的 GBK 中文在这里会被按 UTF-8 解码，导致中文匹配失败
try { [Console]::OutputEncoding = [System.Text.Encoding]::UTF8 } catch { }
$env:PYTHONIOENCODING = "utf-8"

$ok = 0; $bad = 0; $warn = 0
function Pass($m) { Write-Host ("  [OK]   " + $m) -ForegroundColor Green; $script:ok++ }
function Fail($m) { Write-Host ("  [缺]   " + $m) -ForegroundColor Red; $script:bad++ }
function Warn($m) { Write-Host ("  [注意] " + $m) -ForegroundColor Yellow; $script:warn++ }

Write-Host ""
Write-Host "  离线演示包自检" -ForegroundColor Cyan
Write-Host "  ─────────────────────────────────────────────" -ForegroundColor DarkGray

# ---------- 1. 模型文件 ----------
Write-Host "`n[1/4] 模型文件" -ForegroundColor Cyan
function CheckFile($path, $minMB, $maxMB, $desc) {
  if (-not (Test-Path $path)) { Fail "$desc 缺失（$path）"; return $null }
  $mb = (Get-Item $path).Length / 1MB
  if ($mb -lt $minMB -or $mb -gt $maxMB) {
    Fail ("{0} 大小异常：{1:N1} MB（预期 {2}–{3} MB），可能没下完" -f $desc, $mb, $minMB, $maxMB)
    return $null
  }
  Pass ("{0}  {1:N1} MB" -f $desc, $mb)
  return (Get-Item $path)
}

$f1 = CheckFile "models\yolo11n.pt"              5.0 6.0   "yolo11n.pt（目标检测）"
$f2 = CheckFile "models\Qwen3-0.6B-Q8_0.gguf"  580 650   "Qwen3-0.6B-Q8_0.gguf（大模型）"
$f3 = CheckFile "models\ggml-base.bin"         130 150   "ggml-base.bin（语音识别）"
CheckFile "models\Modelfile.qwen3-0.6b"          0 1       "Modelfile.qwen3-0.6b" | Out-Null

$wavs = @(Get-ChildItem "models\samples\*.wav" -ErrorAction SilentlyContinue)
$jpgs = @(Get-ChildItem "models\samples\*.jpg" -ErrorAction SilentlyContinue)
if ($wavs.Count -ge 1) { Pass ("示例语音 {0} 段" -f $wavs.Count) } else { Warn "没有示例语音（可用 --audio 指定自己的录音）" }
if ($jpgs.Count -ge 1) { Pass ("示例图片 {0} 张" -f $jpgs.Count) } else { Warn "没有示例图片" }

# SHA256 清单
if ($f1 -or $f2 -or $f3) {
  Write-Host "`n  SHA256：" -ForegroundColor DarkGray
  foreach ($f in @($f1, $f2, $f3)) {
    if ($f) {
      $h = (Get-FileHash $f.FullName -Algorithm SHA256).Hash
      Write-Host ("    {0,-28} {1}" -f $f.Name, $h) -ForegroundColor DarkGray
    }
  }
}

# ---------- 2. Python 依赖 ----------
Write-Host "`n[2/4] Python 依赖" -ForegroundColor Cyan
$py = Get-Command python -ErrorAction SilentlyContinue
if (-not $py) {
  Fail "没找到 python，请先安装 Python 3.10+"
} else {
  Pass ("python " + (python -c "import sys;print(sys.version.split()[0])" 2>&1))
  foreach ($mod in @("ultralytics", "pywhispercpp", "soundfile", "numpy")) {
    $r = python -c "import $mod" 2>&1
    if ($LASTEXITCODE -eq 0) { Pass "python 包 $mod" }
    else {
      Fail "python 包 $mod 未安装 → pip install --no-index --find-links _dl $mod"
    }
  }
}

# ---------- 3. Ollama ----------
Write-Host "`n[3/4] Ollama 与本地模型" -ForegroundColor Cyan
$ollama = Get-Command ollama -ErrorAction SilentlyContinue
if (-not $ollama) {
  Fail "没找到 ollama，请先安装 https://ollama.com/download"
} else {
  Pass "ollama 已安装"
  $running = $false
  try {
    $null = Invoke-WebRequest -Uri "http://127.0.0.1:11434/api/tags" -TimeoutSec 3 -UseBasicParsing
    $running = $true
  } catch { }
  if (-not $running) {
    Warn "ollama 服务没启动，正在尝试启动 ..."
    Start-Process -FilePath "ollama" -ArgumentList "serve" -WindowStyle Hidden
    for ($i = 0; $i -lt 12; $i++) {
      Start-Sleep -Seconds 1
      try { $null = Invoke-WebRequest -Uri "http://127.0.0.1:11434/api/tags" -TimeoutSec 2 -UseBasicParsing; $running = $true; break } catch { }
    }
  }
  if ($running) {
    Pass "ollama 服务已就绪（127.0.0.1:11434）"
    $names = @()
    try {
      $tags = (Invoke-WebRequest -Uri "http://127.0.0.1:11434/api/tags" -UseBasicParsing | ConvertFrom-Json).models
      $names = @($tags | ForEach-Object { $_.name })
    } catch { }
    if ($names -contains "qwen3:0.6b") {
      Pass "本地模型 qwen3:0.6b 已导入"
    } else {
      Fail "本地模型 qwen3:0.6b 还没导入 → 运行 models\导入模型.bat"
    }
    if ($names.Count -gt 0) { Write-Host ("         现有模型：" + ($names -join ", ")) -ForegroundColor DarkGray }
  } else {
    Fail "ollama 服务启动失败，请手动打开 Ollama 桌面程序"
  }
}

# ---------- 4. 真实推理 ----------
Write-Host "`n[4/4] 端到端验证" -ForegroundColor Cyan
if ($Full) {
  Write-Host "  跑 YOLO ..." -ForegroundColor DarkGray
  $img = "models\samples\bus.jpg"
  if (Test-Path $img) {
    $out = python "labs\yolo_demo.py" --source $img 2>&1 | Out-String
    if ($LASTEXITCODE -eq 0 -and $out -match "检出\s+(\d+)\s+个目标") { Pass ("YOLO 推理通过（检出 " + $Matches[1] + " 个目标）") }
    elseif ($LASTEXITCODE -eq 0) { Pass "YOLO 推理通过（退出码 0）" }
    else { Fail ("YOLO 推理失败：`n" + ($out.Substring([Math]::Max(0, $out.Length - 400)))) }
  } else { Warn "没有 bus.jpg，跳过 YOLO 验证" }

  Write-Host "  跑语音识别（约 10–20 秒）..." -ForegroundColor DarkGray
  $out = python "labs\speech_demo.py" 2>&1 | Out-String
  if ($LASTEXITCODE -eq 0 -and $out -match "识别结果") { Pass "语音识别通过" }
  elseif ($LASTEXITCODE -eq 0) { Pass "语音识别通过（退出码 0）" }
  else { Fail ("语音识别失败：`n" + ($out.Substring([Math]::Max(0, $out.Length - 400)))) }

  Write-Host "  跑语音实时模式（用文件模拟麦克风）..." -ForegroundColor DarkGray
  $out = python "labs\speech_demo.py" --simulate "models\samples\02-课表.wav" --fast 2>&1 | Out-String
  if ($LASTEXITCODE -eq 0 -and $out -match "第 1 句") { Pass "语音实时模式通过（模拟麦克风出整句）" }
  elseif ($LASTEXITCODE -eq 0) { Pass "语音实时模式通过（退出码 0）" }
  else { Fail ("语音实时模式失败：`n" + ($out.Substring([Math]::Max(0, $out.Length - 400)))) }

  Write-Host "  跑知识问答（RAG）..." -ForegroundColor DarkGray
  if (-not (Test-Path "models\bge-small-zh-v1.5")) {
    Warn "缺向量模型 models\bge-small-zh-v1.5，跳过知识问答（python tools\get-embedding-model.py）"
  } elseif (-not (Test-Path "rag\index.json")) {
    Warn "还没有 rag\index.json，跳过知识问答（python labs\voice_rag.py --ingest rag\docs）"
  } else {
    $out = python "labs\voice_rag.py" --ask "我们班星期几上人工智能课？" 2>&1 | Out-String
    if ($LASTEXITCODE -eq 0 -and $out -match "回答") { Pass "知识问答通过（检索 + 本地大模型）" }
    else { Fail ("知识问答失败：`n" + ($out.Substring([Math]::Max(0, $out.Length - 400)))) }
  }

  Write-Host "  跑 ollama ..." -ForegroundColor DarkGray
  $body = '{"model":"qwen3:0.6b","prompt":"只回答两个字：你好 /no_think","stream":false}'
  $tmpBody = [System.IO.Path]::GetTempFileName()
  [System.IO.File]::WriteAllText($tmpBody, $body, (New-Object System.Text.UTF8Encoding($false)))
  $tmpOut = [System.IO.Path]::GetTempFileName()
  curl.exe -s --max-time 180 -X POST "http://127.0.0.1:11434/api/generate" -H "Content-Type: application/json" --data-binary "@$tmpBody" -o $tmpOut | Out-Null
  $resp = ""
  try { $resp = ([System.IO.File]::ReadAllText($tmpOut, [System.Text.Encoding]::UTF8) | ConvertFrom-Json).response } catch { }
  Remove-Item $tmpBody, $tmpOut -Force -ErrorAction SilentlyContinue
  $clean = ($resp -replace '(?s)<think>.*?</think>', '').Trim()
  if ($clean.Length -gt 0) { Pass ("ollama 回答正常：" + $clean.Substring(0, [Math]::Min(24, $clean.Length))) }
  else { Fail "ollama 没有输出" }
} else {
  Write-Host "  跳过（加 -Full 参数可执行真实推理验证）" -ForegroundColor DarkGray
}

# ---------- 汇总 ----------
Write-Host "`n  ─────────────────────────────────────────────" -ForegroundColor DarkGray
Write-Host ("  通过 {0} 项 / 缺失 {1} 项 / 提醒 {2} 项" -f $ok, $bad, $warn) -ForegroundColor Cyan
if ($bad -eq 0) {
  Write-Host "  离线包可用，双击 run.bat 开始上课。" -ForegroundColor Green
  Write-Host ""
  exit 0
} else {
  Write-Host "  还有缺失项，按上面的 [缺] 提示补齐后再试。" -ForegroundColor Red
  Write-Host ""
  exit 1
}
