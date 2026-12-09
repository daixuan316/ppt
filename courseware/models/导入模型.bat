@echo off
chcp 65001 >nul
cd /d "%~dp0"
echo 正在把本地 GGUF 导入 Ollama（不需要联网）...
echo.
ollama create qwen3:0.6b -f Modelfile.qwen3-0.6b
echo.
echo 如果上面显示 "success"，就说明导入完成。验证一下：
echo     ollama run qwen3:0.6b "用一句话解释什么是人工智能"
echo.
pause
