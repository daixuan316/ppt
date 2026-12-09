# AI 开源项目实操课 · 完整课件

两节 40 分钟、面向中学生 / 大一新生的 **AI 演示 + 动手课**。所有内容离线可用，不依赖任何 CDN 或在线服务。

---

## 30 秒启动

双击 **`run.bat`**（或 `powershell -ExecutionPolicy Bypass -File run.ps1`），浏览器会自动打开课件。

```
http://127.0.0.1:8765/
```

> 也可以用任何静态服务器打开，例如 `python -m http.server 8765`。
> 建议用 http 而不是双击 `index.html`：内嵌实验在 `file://` 下可能被浏览器安全策略拦截。

**快捷键**

| 键 | 作用 |
|---|---|
| `←` `→` / 空格 | 翻页 |
| `N` | 演讲者讲稿（每页都有逐段话术） |
| `O` | 目录（点哪跳哪） |
| `T` | 40 分钟倒计时（点击开始/暂停，双击重置；切课自动归零） |
| `F` | 全屏 |
| `P` | 打印 / 导出 PDF（一页一张，1280×720） |
| `数字键` | 输入页码快速跳转 |

---

## 目录结构

```
courseware/
├─ index.html                 课件入口（35 页）
├─ run.bat / run.ps1          一键启动本地服务
├─ assets/
│  ├─ style.css               主题（16:9 固定舞台，投影/打印两用）
│  └─ deck.js                 幻灯片引擎（零依赖）
├─ slides/
│  ├─ lesson1.js              第一节课 21 页（含 1 个互动实验）
│  └─ lesson2.js              第二节课 14 页
├─ labs/
│  ├─ neural-playground.html  ★ 离线版神经网络实验（互动，核心）
│  ├─ rag-compare.html        ★ 离线版「喂 vs 不喂」对比实验（课 2 高潮）
│  ├─ yolo_demo.py            YOLO 现场演示脚本
│  ├─ speech_demo.py          离线语音转文字（pywhispercpp + ggml）
│  ├─ voice_rag.py            ★ 语音知识问答全链路（识别 → 检索 → 大模型 → 回答）
│  └─ ollama_demo.ps1         本地大模型对比演示脚本
├─ rag/
│  ├─ docs/班级课程手册.md     演示用知识库（换成你们班的资料即可）
│  ├─ index.json              切块结果
│  └─ vectors.npy             向量索引
├─ materials/                 ★ 课程手册（课上被"喂"给 AI 的那份资料）
│  ├─ handbook.js             手册正文 8 页（课件/实验/打印三处共用一份）
│  ├─ 课程手册.html            改内容后 Ctrl+P → 另存为 PDF
│  └─ 课程手册.pdf             已导好的文字版（8 页 A4），可直接拖进 AnythingLLM
├─ models/                    ★ 离线模型包（整个目录拷 U 盘即可）
│  ├─ yolo11n.pt              5.4 MB   目标检测
│  ├─ Qwen3-0.6B-Q8_0.gguf    610 MB   本地大模型
│  ├─ Modelfile.qwen3-0.6b             导入 ollama 用
│  ├─ ggml-base.bin           142 MB   语音识别
│  └─ samples/                3 段中文语音 + 2 张示例图片
├─ prepare-offline.ps1        离线包自检（文件 / 依赖 / 模型 / 真实推理）
└─ vendor/                    从 GitHub 克隆的真实开源项目
   ├─ playground/             tensorflow/playground（源码阅读用）
   ├─ micrograd/              karpathy/micrograd（反向传播源码，100 行）
   └─ whisper.cpp/            语音识别原版源码（42 MB，读源码用）
```

---

## 离线模型包（`models/`）

机房不能联网时，**整个 `courseware/` 目录拷 U 盘带走**即可。模型来源与校验见 [`models/README.md`](models/README.md)。

```powershell
# ① 一次性：把本地 GGUF 导入 Ollama（不需要联网）
models\导入模型.bat

# ② 自检：文件 / 依赖 / 模型 / 真实推理
powershell -ExecutionPolicy Bypass -File prepare-offline.ps1 -Full
```

| 演示 | 命令 | 依赖 |
|---|---|---|
| 大模型 | `ollama run qwen3:0.6b "…"` | Ollama + 已导入模型 |
| 目标检测 | `python labs\yolo_demo.py` | ultralytics + `models/yolo11n.pt` |
| 语音识别 | `python labs\speech_demo.py` | pywhispercpp + `models/ggml-base.bin` |

---

## 两节课怎么讲

### 课 1 · AI 能看见、能听见、能说话（1–21 页）

| 页码 | 内容 | 演示动作 |
|---|---|---|
| 1–3 | 开场 + 核心观念 | 拔网线的 AI（`labs/ollama_demo.ps1`） |
| 4–5 | 模型三要素：数据 / 结构 / 参数 | 板书三词 |
| **6** | **★ 互动实验：亲手训练一个网络** | 打开 `labs/neural-playground.html`，学生上台调旋钮 |
| 7–11 | 看见：像素 → 数字 → 检测框 + 置信度 | `python labs/yolo_demo.py` 开摄像头 |
| 12–15 | 听见：波形 → 数字 → 文字 | whisper.cpp / FunASR |
| 16–19 | 说话：猜下一个词 → 参数量 → 幻觉 | `ollama run` 两个模型对比 |
| 20–21 | 开源项目卡片 + 小结作业 | 打开 GitHub 页面看 Star / Issues |

### 课 2 · 做一个属于我们班的 AI（22–35 页）

| 页码 | 内容 | 演示动作 |
|---|---|---|
| 22–24 | 任务卡 + 为什么它答不出 | 提问互动 |
| 25–26 | RAG 三步（开卷考试比喻） | 讲原理，不动手 |
| **27** | **动手 ①：AnythingLLM 建知识库** | 学生自己拖 PDF |
| **28** | **对比实验：喂 vs 不喂** | 关闭/打开知识库各问一次（全场高潮）；AnythingLLM 崩了 → 点本页橙色按钮跑离线版 |
| 29 | 三招识别"它在编" | 让学生出题验证 |
| 30 | 动手 ②：Dify 看可视化流程 | 演示切块与检索 |
| 31–32 | 进阶：30 行代码 / 提示词工程 | 全班一起改 `SYSTEM` 那一行 |
| 33–34 | 生成式创作 + 三条红线 | 有显卡放录屏 |
| 35 | 两节课回顾 + 作业 | 布置"社团问答机器人" |

---

## 四个现场演示脚本（全部离线）

```powershell
# ① 本地大模型：断网也能回答
ollama run qwen3:0.6b "用一句话解释什么是人工智能"

# ② YOLO：摄像头实时检测（按 q 退出），或指定图片
python labs\yolo_demo.py
python labs\yolo_demo.py --source models\samples\bus.jpg

# ③ 语音转文字：先用内置示例，再换现场录音
python labs\speech_demo.py
python labs\speech_demo.py --audio 学生录音.wav

# ③' 麦克风实时转写（说完一句、停顿一下，整句落下）
python labs\speech_demo.py --mic
python labs\speech_demo.py --list-devices        # 多个麦克风时先看编号
python labs\speech_demo.py --mic --device 1      # 指定设备
python labs\speech_demo.py --simulate models\samples\02-课表.wav   # 不插麦也能彩排

# ④ 小模型 vs 大模型对比（两个都装好时）
pwsh -File labs\ollama_demo.ps1
```

### 语音实时模式怎么调的

| 参数 | 默认 | 说明 |
|---|---|---|
| 断句 | 静音 0.75 秒 | 说完一句停一下，整句定格成一行 |
| 中间更新 | 每 1.2 秒 | 屏幕上先出"已确定｜待定"，落定的字不会往回跳 |
| 触发门限 | `max(4×环境噪声, 0.010)` | 教室吵用 `--thr 0.015`，离得远用 `--thr 0.005` |
| 单句上限 | 12 秒 | 超过就强制断句，避免越说越慢 |
| 线程 | 4 | 按住 `--threads 6` 更快 |

> 静音时 whisper 会"脑补"出 `(字幕:J Chong)` 这类幻觉，所以脚本加了三道闸：
> 连续 3 帧超门限才起句、整句能量不足直接丢弃、括号与"字幕"类文本过滤。

---

## ★ 语音知识问答：把三个演示串成一个系统

### 发给学生首选：绿色版（零安装）

`dist/班级AI助教-绿色版/` —— **解压，双击 `启动.bat`，用完关窗口**。不需要装 Python，不需要装 Ollama，不需要联网。

| 包里自带 | 说明 |
|---|---|
| 嵌入式 Python 3.12 | 依赖已装好，不碰系统环境、不写注册表 |
| 便携 Ollama | 76 MB（去掉了 CUDA/ROCm/Vulkan），跑在 11500 端口 |
| 模型库 | 639 MB，已预导入，指向包内目录 |
| 语音/向量模型 | whisper 142 MB + bge ONNX 95 MB |

启动器会自动：拉起便携 Ollama → 等就绪 → 起网页服务 → 开浏览器；
端口被占用时自动换（8770→8771…）。关掉窗口即全部停止。

体积 1.16 GB。**换资料**：把文件丢进 `rag\docs\`，双击 `重建索引.bat`。
学生看得懂的说明在包内 `使用说明.html`。

> 旧版 `student/班级AI助教/`（需要学生电脑已有 Python + Ollama）仍然保留，
> 适合机房本来就装好 Ollama 的情况。两者功能相同。

### 发给学生：一键安装包

`student/班级AI助教/` 是完整的使用包（约 1 GB，模型占大头）。学生只需要两步：

1. 双击 **`安装.bat`**（约 1 分钟，**全程离线**）
2. 双击 **`启动.bat`**（或桌面上的「班级AI助教」图标）

| 学生电脑需要 | 说明 |
|---|---|
| Windows 10/11 | — |
| Python 3.10–3.12 | 安装时勾选 **Add python.exe to PATH** |
| Ollama | ollama.com/download；或把 `OllamaSetup.exe` 放进 `installers\` 让脚本自动装 |

安装脚本会做四件事：离线装依赖 → 导入本地 GGUF 模型 → 建知识库索引 → 自检并建桌面快捷方式。
出问题就双击 **`诊断.bat`**，生成 `诊断报告.txt` 发老师。

**学生端不需要 torch**：向量模型用 ONNX 版（onnxruntime + tokenizers，约 50 MB），
与 torch 版输出逐位一致（实测误差 0.000000），安装包因此小了 200 MB 左右。

重新打包：`python student/build_package.py`（模型用硬链接，同盘不额外占空间）。

**课堂推荐用网页版**（一问一答，不会自问自答）：

```powershell
run-ui.bat
# 或：python labs\voice_rag_server.py --port 8770
# 浏览器打开 http://127.0.0.1:8770/
```

网页版是**点一次说一句**：点麦克风 → 说话 → 停顿 1 秒自动结束 → 出答案。
回答播报期间**完全不录音**，所以不会出现"喇叭的声音被麦克风收回去、再答一遍"的死循环。

`labs/voice_rag.py` = **语音识别 + 向量检索 + 本地大模型**，全离线，回答带原文依据。

```powershell
# ① 建索引（换资料后重跑，几秒钟）
python labs\voice_rag.py --ingest rag\docs

# ② 文字提问（先确认检索和回答都正常）
python labs\voice_rag.py --ask "我们班星期几上人工智能课？"

# ③ 语音提问：对着麦克风说，它听完就答
python labs\voice_rag.py --mic

# ④ 彩排：不插麦，用音频文件当输入
python labs\voice_rag.py --simulate models\samples\04-提问-课表.wav

# ⑤ 加上语音播报（Windows 自带中文语音，离线）
python labs\voice_rag.py --mic --speak
```

**实测效果**

| 你问 | 它答 | 依据 |
|---|---|---|
| 我们班星期几上人工智能课？ | 我们班星期二上人工智能课。 | 本学期人工智能课安排在每周二下午第二节… |
| 期末成绩怎么算？ | 由平时成绩（40%）和期末项目（60%）组成… | 期末项目占 60%，两人一组… |
| 图书馆周末开门吗？ | 是的，图书馆周末开门。 | 图书馆开放时间：…周末 9:00–17:00。 |
| 食堂几点开饭？ | 食堂目前没有明确说明开饭时间。 | （不给依据，也不编） |

**四段耗时（本机实测）**：识别 0.5–0.8s → 检索 0.05s（首次加载向量模型约 4s）→ 生成 0.2–1s → 播报异步不阻塞。

**换你自己的资料**：把 md/txt/pdf 丢进 `rag\docs\`，重跑 `--ingest` 即可。切块按 `##` 标题 + 段落，一个知识点一块。

**四个已经踩平的坑**（改代码时别踩回去）：

1. **同音错字**：不带词表时"我们班星期几"被识别成"我们般心期几"。现在会自动从知识库标题生成识别词表，正确率明显提升。
2. **小模型爱说"没有"**：早期版本对明明有答案的问题也回"资料里没有"。改成两段式输出（先抄一句依据，再回答）+ 温度 0.2 后稳定。
3. **兜底别乱兜**：模型说"没有"但检索分很高时，用原文兜底；但必须与问题有词面重合（共享二元组），否则会拿"人工智能课"去回答"食堂几点开饭"。
4. **越界要老实**：资料里没有的（食堂、天气）必须说没有，这是课堂上最该演示的一次"它不瞎编"。

### 关于互动实验 `labs/neural-playground.html`

这是本课件的核心，**纯前端、零依赖、断网可用**：

- 数据集：圆环 / 异或 / 双月 / 螺旋
- 可调：层数（1–3）、每层几个点（2–12）、数据噪声
- 实时显示：蓝/橙决策场 + 分界线、损失与准确率双曲线、"分得开吗"判词、网络结构图
- 1 层 = 只有输入和输出（只能画一条直线），2 层起才有点在中间 —— 异或那一步靠这个对比
- 换数据集 / 加层会自动从头练；`空格` 开始暂停，`R` 重置，`1–4` 换数据集，`+/-` 加/减一层

**教学设计（6 分钟）**

1. 按「开始训练」，看背景颜色从混乱长出形状 → 什么是训练
2. 切「异或」，层数用 1：只有一条直线，准确率卡在 50% → 点「+」加到 2 层，线能拐弯，立刻分开 → **结构决定能力上限**
3. 噪声拉到 0.30：损失还在降，准确率卡在 85% 上下不涨，红圈标出分错的点 → **过拟合**

### 关于对比实验 `labs/rag-compare.html`（课 2 的高潮）

AnythingLLM 是"真实产品"，但课堂上最怕它卡在嵌入那一步。这个页面把同样的四步做成了**离线可跑**的版本，也就是课件 P28 那个橙色按钮指向的地方：

1. **闭卷**问一次 → 它编一个答案（红卡片，下方红字：这句话没有出处）
2. 点「上传并嵌入知识库」→ 看它真的在读 8 页、切成 13 段、算向量
3. 同一个问题再问 → 答对，下面列出引用（第 3 页，相关度 24%）
4. 点「看原文 →」→ 右侧翻到第 3 页，高亮那一句

**哪些是真的：**

- 检索是真的：手册按字数切块，每块算字符词频向量（TF-IDF），问题向量与它算余弦相似度；最高分低于阈值（18%）就判定"资料里没有"，**直接拒答，不发给模型**
- 模型是真的：走本机 Ollama 的 `qwen3:0.6b`，闭卷/开卷是同一个模型、同一个问题
- 手册是真的：`materials/handbook.js` 就是打印版 PDF 的正文，页码与 P28 表格一致（第 3 页上课时间、第 7 页成绩构成）

**哪些是简化：** 向量是字词级（不是神经网络 embedding），另外加了 8 条同义词改写 —— 所以右侧面板写的是"教学版检索"。AnythingLLM / Dify 换成真向量模型，步骤一模一样，这也是课上要讲的那句话："原理相同，把文字变成数字，再比谁更近。"

**兜底三个开关：**

| 地址 | 用途 |
|---|---|
| `labs/rag-compare.html` | 正常演示（自动检测 Ollama，连不上会标明"离线演示话术"） |
| `labs/rag-compare.html?offline=1` | 强制离线话术，用于彩排断网情况 |
| `labs/rag-compare.html?kb=1` | 跳过嵌入动画，直接进"已挂载"状态（讲 P28 表格时用） |

---

## 课前 15 分钟检查清单

- [ ] `python labs\yolo_demo.py` 能打开摄像头（先关掉腾讯会议 / Zoom / 相机应用）
- [ ] `pwsh -File labs\ollama_demo.ps1` 能输出两段回答（模型已 pull 好）
- [ ] 课件能打开、第 6 页的实验能点「开始训练」
- [ ] 准备好的资料：`materials\课程手册.pdf`（**文字版 8 页，不是扫描件**；改内容就用 `materials/课程手册.html` → Ctrl+P 重新导出）
- [ ] AnythingLLM 装好并已建好一个空 Workspace（课堂再建会浪费时间）
- [ ] 点课件 P28 的橙色按钮，确认离线版能答出"每周二下午第 7、8 节"
- [ ] 手机热点备用；模型文件提前拷到 U 盘

**离线模型清单**

| 文件 | 大小 | 用途 |
|---|---|---|
| `qwen3:0.6b` | ~0.5 GB | 课 1 小模型 |
| `qwen3:8b` | ~5 GB | 课 1 大模型对比 |
| `yolo11n.pt` | ~5 MB | 课 1 目标检测 |
| `ggml-base.bin` | ~140 MB | 课 1 语音识别 |

---

## 关于 vendor 里的两个项目

| 项目 | 为什么克隆 | 课上怎么用 |
|---|---|---|
| [tensorflow/playground](https://github.com/tensorflow/playground) | 神经网络可视化的经典之作 | **源码阅读**：`src/nn.ts` 只有 13KB，可以带学生看"神经网络到底几行代码" |
| [karpathy/micrograd](https://github.com/karpathy/micrograd) | 100 行手写自动求导 | **进阶班**：`micrograd/engine.py` 讲反向传播 |

> ⚠️ `tensorflow/playground` **没有直接运行**：它使用 2016 年的 browserify + TypeScript 2.9 工具链，并依赖 Google Fonts（国内被墙），机房离线构建必然失败。
> 所以本课件用自写的 `labs/neural-playground.html` 承担"动手训练"环节，功能对齐、中文界面、零依赖。
> playground 的原版在线地址：<https://playground.tensorflow.org>（需要能访问 Google）。

---

## 排错

| 现象 | 原因 / 处理 |
|---|---|
| 课件打开是空白 | 用 `run.bat` 起服务，不要直接双击 html |
| 第 6 页实验区是白的 | 同上；或按页面上的"↗ 在新窗口打开"单独打开 |
| `ollama_demo.ps1` 卡住 | Ollama 服务没启动：先打开 Ollama 桌面程序 |
| YOLO 报 `Download failure` | 网络问题，手动下载 `yolo11n.pt` 放到 `labs/` 下，用 `--model labs/yolo11n.pt` |
| 摄像头打不开 | 被其它程序占用（会议软件最常见），或设备权限未开 |
| 打印出来是空白页 | Chrome 打印设置里勾上"背景图形" |

---

## 本机已验证的内容（2026-12-05）

| 检查项 | 结果 |
|---|---|
| 本地服务启动 | `run.bat` / `run.ps1` → `http://127.0.0.1:8765/` 返回 200，自动找空闲端口 |
| 课件页数 | 35 页（课 1 = 21 页，课 2 = 14 页），目录 / 讲稿 / 计时 / 页码全部可用 |
| 互动实验 | `labs/neural-playground.html` 在 iframe 内与独立窗口两种尺寸下均正常渲染与训练 |
| 导出 PDF | `Ctrl+P` 打印得到 35 页、每页 338.7×190.5mm（= 1280×720 px），与屏幕一致 |
| 脚本语法 | `yolo_demo.py`（含错误分支）、`run.ps1`、`ollama_demo.ps1` 均通过解析检查 |
| **YOLO 离线推理** | 本地权重 + 本地图片：检出 5 个目标（bus 0.94、person 0.89/0.88/0.86/0.62） |
| **语音识别离线** | 3 段中文示例全部正确转写，CPU 约 7.4× 实时，繁体已自动转简体 |
| **大模型离线** | GGUF 已落盘并通过 `ollama create` 导入，`ollama run` 可断网回答 |
| **对比实验离线版** | 四步自动验收 8/8 通过：闭卷答"每周三上午"（无引用）→ 嵌入 13 段 / 687 维 → 开卷答"每周二下午第 7、8 节 [第3页]" → 点引用高亮第 3 页；检索低于阈值直接拒答、不调模型；断网自动切离线话术 |
| **课程手册 PDF** | 8 页 A4，0 张图片，文字可提取（校验第 3 页"每周二下午第 7、8 节"、第 7 页"平时成绩 40% + 期末项目 60%"） |

> 注：`run.ps1` / `ollama_demo.ps1` 保存为 **UTF-8 with BOM**，因为 Windows PowerShell 5.1 会把无 BOM 的 UTF-8 当成 GBK，中文注释会导致语法错误。修改这两个文件时请保留 BOM。

---

## 许可证与致谢

课件本身（`index.html` / `assets` / `slides` / `labs`）可自由用于教学。
`vendor/` 下代码版权归原作者：playground 为 Apache-2.0，micrograd 为 MIT。
课中提到的所有项目（ollama、ultralytics、whisper.cpp、AnythingLLM、Dify 等）请遵守各自许可证，商用前务必确认（例如 ultralytics 为 AGPL-3.0）。
