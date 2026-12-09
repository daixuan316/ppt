# 离线模型包（拷 U 盘用）

这个目录是**完全离线**的演示资源。整个 `models/` 拷到任何一台机器，配合 `courseware/` 即可上课，不需要外网。

| 文件 | 大小 | 用途 | 来源 |
|---|---|---|---|
| `yolo11n.pt` | 5.4 MB | 目标检测（课 1 实验 1） | Ultralytics YOLO11 |
| `Qwen3-0.6B-Q8_0.gguf` | 610 MB | 本地大模型（课 1 实验 0/3） | Qwen 官方，ModelScope |
| `Modelfile.qwen3-0.6b` | 1 KB | 把 GGUF 导入 ollama | 本课件 |
| `ggml-base.bin` | 142 MB | 语音识别（课 1 实验 2） | whisper.cpp base |
| `samples/*.wav` | ~0.5 MB | 3 段中文示例语音 | edge-tts 生成 |
| `samples/*.jpg` | 0.2 MB | 2 张示例图片（bus / zidane） | Ultralytics 自带 |

### 校验值（SHA256）

| 文件 | SHA256 |
|---|---|
| `yolo11n.pt` | `0EBBC80D4A7680D14987A577CD21342B65ECFD94632BD9A8DA63AE6417644EE1` |
| `ggml-base.bin` | `60ED5BC3DD14EEA856493D334349B405782DDCAF0028D4B5DF4088345FBA2EFE` |
| `Qwen3-0.6B-Q8_0.gguf` | 639,446,688 字节（以字节数为准，见 `prepare-offline.ps1` 输出） |

> **重要**：GGUF 必须完整（639,446,688 字节）。下载中断产生的半截文件也能被
> `ollama create` 接受，但生成的模型会输出乱码。导入前先跑 `prepare-offline.ps1` 检查大小。

---

## 一、大模型：导入 ollama（不需要联网）

```powershell
cd courseware\models
ollama create qwen3:0.6b -f Modelfile.qwen3-0.6b
ollama run qwen3:0.6b "用一句话解释什么是人工智能"
```

导入后 `ollama list` 会看到 `qwen3:0.6b`，之后课件里的所有命令都能用。

### 课堂上的两种问法（实测数据）

```powershell
# ① 默认：会先「思考」再回答 —— 适合讲"它在自言自语"
ollama run qwen3:0.6b "用三句话给小学生解释什么是光合作用"
#   → 0.7 秒 / 169 tokens，能看到  thinking…<｜end▁of▁thinking｜> 推理过程

# ② 加 /no_think：直接给答案 —— 课堂节奏更利索
ollama run qwen3:0.6b "用三句话给小学生解释什么是光合作用 /no_think"
#   → 0.3 秒 / 59 tokens
```

> 为什么用 GGUF 导入而不是 `ollama pull`？
> ① 完全离线，适合机房；② GGUF 文件看得见、能拷贝、能校验，比 ollama 的 blob 目录更适合分发。

导入完成后可以删掉 `Qwen3-0.6B-Q8_0.gguf` 吗？**不建议**——它是 U 盘分发的主体，
删了就得重新联网下载。

---

## 二、YOLO：直接可用

```powershell
cd courseware
python labs\yolo_demo.py --source models\samples\bus.jpg
python labs\yolo_demo.py                      # 打开摄像头
```

`yolo_demo.py` 会自动优先使用 `models/yolo11n.pt`，不必联网。

---

## 三、语音识别：pywhispercpp + ggml

```powershell
cd courseware
python labs\speech_demo.py                          # 用 samples 里第一段
python labs\speech_demo.py --audio 学生录音.wav      # 用现场录音
```

依赖（课前一次装好）：

```powershell
pip install pywhispercpp soundfile numpy
```

> 机房不能联网时，用课件里的离线 wheel：
> ```powershell
> pip install --no-index --find-links _dl pywhispercpp
> ```

---

## 四、校验完整性

```powershell
cd courseware
powershell -ExecutionPolicy Bypass -File prepare-offline.ps1
```

会逐个检查文件大小、SHA256，并试跑 ollama / YOLO，缺什么直接告诉你。

---

## 五、拷贝到教学机的最短路径

1. 整个 `courseware/` 目录拷到 U 盘（约 2 GB，含 vendor 源码）
2. 目标机器装好：Python 3.10+、Ollama
3. 跑 `python -m pip install --no-index --find-links _dl pywhispercpp soundfile numpy`（如果没网）
4. 跑 `models\导入模型.bat`（或上面的 `ollama create`）
5. 跑 `prepare-offline.ps1` 自检 → 双击 `run.bat` 上课

---

## 六、如果还想加模型

| 需求 | 追加文件 | 说明 |
|---|---|---|
| 语音更准 | `ggml-small.bin`（466 MB） | 中文明显更好，CPU 也能跑，只是慢一点 |
| 模型更聪明 | `Qwen3-1.7B-Q8_0.gguf`（1.7 GB） | 对比"参数量=脑容量"效果更强，8 GB 内存够用 |
| 更快的语音 | `ggml-tiny.bin`（75 MB） | 现场演示不卡，但中文错字多，适合讲"小模型的代价" |

下载地址：ModelScope 搜 `Qwen3`、或哈工大 whisper.cpp 模型目录（`ggerganov/whisper.cpp`）。
