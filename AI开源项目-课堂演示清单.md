# GitHub 开源 AI 项目 · 两节 40 分钟课堂实操清单

> 检索时间：**2026-12-05**（星标为当日 GitHub API 实时数据，仅作热度参考，不必背）
> 场景假设：中文授课 · 机房 Windows 电脑（大概率**无独立显卡**）· 两节 40 分钟 · 学生不一定有编程基础

> 📦 **可直接上课的版本已经做好了**：`courseware/` 目录（双击 `run.bat` 即可运行，含 35 页幻灯片、讲稿、互动实验与演示脚本）。
> 本文档保留为「项目清单 + 选型依据」，课件按 `courseware/README.md` 使用。
>
> 🎯 课 2 的「喂 vs 不喂」对比实验另配了**离线版**：`courseware/labs/rag-compare.html`（课件 P28 橙色按钮直达），
> 不装 AnythingLLM 也能跑完闭卷编造 → 上传嵌入 → 开卷带引用 → 点开原文四步。

---

## 0. 一页纸结论

**如果只装 4 个，装这 4 个：**

| 项目 | 星 | 一句话 | 为什么是它 |
|---|---|---|---|
| [ollama/ollama](https://github.com/ollama/ollama) | 189k | 一条命令在本地跑大模型 | 断网也能用，装完 3 分钟出结果，全场最有"AI 感" |
| [ultralytics/ultralytics](https://github.com/ultralytics/ultralytics) | 64k | YOLO 目标检测 | 3 行代码 + 摄像头，实时框出人和物，视觉冲击最强 |
| [Mintplex-Labs/anything-llm](https://github.com/Mintplex-Labs/anything-llm) | 69k | 桌面版 AI 知识库 | 装完就点，**0 代码**，第二节课"做一个自己的 AI"最稳 |
| [tensorflow/playground](https://github.com/tensorflow/playground) | 13k | 神经网络可视化游乐场 | 纯网页，5 分钟让学生亲手"训练"出第一个模型 |

**两节课的分工：**

- **课 1｜AI 能看见、能听见、能说话** — 让学生"哇"，建立直觉（演示为主）
- **课 2｜做一个属于自己班的 AI** — 让学生"我会了"（动手为主）

---

## 1. 选型标准：40 分钟课堂的四条硬指标

给学生演示的项目，**好不好用 > 先不先进**。我用这四条筛：

1. **5 分钟内跑出第一个结果** — 安装超过 10 分钟的项目，课堂必然翻车
2. **无 GPU 可降级** — YOLO-n / whisper-tiny / 0.6B 小模型，CPU 也能跑
3. **中文能看懂、界面是中文** — 学生自己摸索的前提
4. **有"哇"效果** — 摄像头、声音、图片、本地断网，比任何 PPT 都有效

> ⚠️ 反例（不是项目不好，是**不适合课堂当场演示**）：RAGFlow（要 16G 内存 + embedding 模型）、ComfyUI / SD（要显卡 + 十几 G 权重）、GPT-SoVITS（要训练）。
> 这些适合**老师课前录好视频**，或用"别人跑好的在线 Demo"来讲。

---

## 2. 课 1（40 分钟）｜AI 能看见、能听见、能说话

| 时间 | 内容 | 用什么 | 一句话台词 |
|---|---|---|---|
| 0–3′ | 开场悬念 | 提前 `ollama run` 好 | **"现在把网线拔了，它还能回答吗？"** |
| 3–9′ | 神经网络是什么 | [tensorflow/playground](https://github.com/tensorflow/playground) | 点几下，看决策边界自己"长"出来 |
| 9–20′ | 计算机视觉 | [ultralytics](https://github.com/ultralytics/ultralytics) 摄像头实时检测 | "它怎么知道这是人？"——框 + 置信度 |
| 20–28′ | 语音识别 | [whisper.cpp](https://github.com/ggml-org/whisper.cpp) 或 [FunASR](https://github.com/modelscope/FunASR) | 现场说一句话 → 屏幕上出中文 |
| 28–37′ | 大模型 | ollama 跑 0.6B 与 8B 对比 | **"参数量 = 脑容量"**，同一个问题两个答案 |
| 37–40′ | 收尾 | 打开 GitHub 项目主页 | "这些全是开源的，你也能改" |

**课 1 的关键设计：** 三个模态（看 / 听 / 说）不是三件事，而是同一句话——**"AI 都是在找规律，只是输入的数字不一样"**。

---

## 3. 课 2（40 分钟）｜做一个属于自己班的 AI

三个方案，按学生基础挑一个，**不要都做**：

### 方案 A｜零代码：给班级资料做一个问答机器人（推荐⭐）

| 时间 | 内容 |
|---|---|
| 0–5′ | 复习 + 抛任务："让 AI 读懂我们班的《课程手册》" |
| 5–12′ | 装 [AnythingLLM](https://github.com/Mintplex-Labs/anything-llm) → 新建 Workspace → 拖入 PDF |
| 12–22′ | **对比实验**：同一个问题，问"没喂资料的模型" vs "喂了资料的模型" → 讲清**幻觉**与 **RAG** |
| 22–32′ | 换 [Dify](https://github.com/langgenius/dify) / [MaxKB](https://github.com/1Panel-dev/MaxKB) 看可视化工作流，理解"知识库 + 提示词 + 模型"三件套 |
| 32–38′ | 学生传自己的资料（社团章程 / 课本一章），互相当"甲方"提问 |
| 38–40′ | 作业：给自己的社团做一个客服机器人 |

### 方案 B｜30 行代码：做一个网页版 AI 助教（适合有编程基础）

| 时间 | 内容 |
|---|---|
| 0–5′ | 讲 3 个概念：模型 / 提示词 / 界面 |
| 5–15′ | 抄 20 行 [Gradio](https://github.com/gradio-app/gradio) + ollama，跑出聊天页 |
| 15–25′ | 改 `system` 提示词 → 变成"数学老师 / 英语陪练 / 树洞" |
| 25–32′ | 把 txt 塞进提示词 → 效果变差 → **自然引出为什么需要 RAG / 向量数据库** |
| 32–40′ | 展示 + 讲部署（局域网 / HuggingFace Spaces） |

### 方案 C｜生成式创作（有显卡才做，否则放视频）

[ComfyUI](https://github.com/Comfy-Org/ComfyUI) 出图 → [GPT-SoVITS](https://github.com/bilibili/GPT-SoVITS) 声音克隆 → [MoneyPrinterTurbo](https://github.com/harry0703/MoneyPrinterTurbo) 一键成片。
讲"AI 生成内容"的**版权、真实性、标识**，比讲技术更有价值。

---

## 4. 项目清单（按课堂角色分类）

### A 类｜本地跑大模型（课 1 主力）

| 项目 | 星 | 是什么 | 课上怎么用 | 难度 |
|---|---|---|---|---|
| [ollama/ollama](https://github.com/ollama/ollama) | 189k | 本地大模型运行时，Go 写的单文件 | 课前装好 + 预拉模型，课堂只演示 `ollama run` | ★☆☆ |
| [open-webui/open-webui](https://github.com/open-webui/open-webui) | 160k | 类 ChatGPT 的网页界面 | 给 ollama 套上"像 ChatGPT 的壳"，学生一看就懂 | ★★☆ |
| [CherryHQ/cherry-studio](https://github.com/CherryHQ/cherry-studio) | 54k | 国产桌面 AI 客户端 | 学生自己电脑装，接本地模型或 API | ★☆☆ |
| [chatboxai/chatbox](https://github.com/chatboxai/chatbox) | 43k | 桌面客户端 | 同上，更轻 | ★☆☆ |
| [ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp) | — | CPU 推理引擎（ollama 的底座） | 讲"为什么没有显卡也能跑" | ★★★ |

### B 类｜做一个 AI 应用（课 2 主力）

| 项目 | 星 | 是什么 | 课上怎么用 | 难度 |
|---|---|---|---|---|
| [Mintplex-Labs/anything-llm](https://github.com/Mintplex-Labs/anything-llm) | 69k | 桌面版知识库问答 | **零代码首选**，装完拖 PDF 就能问 | ★☆☆ |
| [langgenius/dify](https://github.com/langgenius/dify) | 162k | 可视化 AI 应用 / 工作流平台 | 讲"一个 AI 应用长什么样"，拖拽工作流 | ★★☆ |
| [1Panel-dev/MaxKB](https://github.com/1Panel-dev/MaxKB) | 23k | 中文企业级知识库问答 | docker 一行起，中文界面，适合当"成品"展示 | ★★☆ |
| [labring/FastGPT](https://github.com/labring/FastGPT) | 30k | 中文知识库 + 工作流 | 备选，跟 MaxKB 二选一 | ★★☆ |
| [Tencent/WeKnora](https://github.com/Tencent/WeKnora) | 39k | 腾讯开源文档理解 + RAG | 讲"大厂也在做同一件事" | ★★☆ |
| [infiniflow/ragflow](https://github.com/infiniflow/ragflow) | 95k | 深度文档解析 RAG 引擎 | 内存够（16G+）才演示；否则放架构图 | ★★★ |
| [gradio-app/gradio](https://github.com/gradio-app/gradio) | 44k | Python 几行代码做 AI 网页 | 方案 B 的核心工具 | ★☆☆ |
| [n8n-io/n8n](https://github.com/n8n-io/n8n) | 213k | 可视化工作流自动化 | 讲"AI 接进业务流程"（自动发邮件/表格） | ★★☆ |
| [FlowiseAI/Flowise](https://github.com/FlowiseAI/Flowise) | 56k | 拖拽搭 Agent | Dify 的轻量替代 | ★★☆ |

### C 类｜看 / 听（课 1 的"哇"点）

| 项目 | 星 | 是什么 | 课上怎么用 | 难度 |
|---|---|---|---|---|
| [ultralytics/ultralytics](https://github.com/ultralytics/ultralytics) | 64k | YOLO 检测/分割/姿态 | `yolo predict source=0` 开摄像头实时框人 | ★☆☆ |
| [google-ai-edge/mediapipe](https://github.com/google-ai-edge/mediapipe) | 38k | 谷歌端侧视觉/音频 | 手势识别、人脸关键点、姿态，**纯 CPU 流畅** | ★★☆ |
| [roboflow/supervision](https://github.com/roboflow/supervision) | 52k | 视觉后处理工具箱 | 给 YOLO 结果画漂亮的框/轨迹 | ★★☆ |
| [ggml-org/whisper.cpp](https://github.com/ggml-org/whisper.cpp) | 56k | Whisper 的 C++ 版 | 现场说话 → 中文文字，CPU 可用 | ★☆☆ |
| [openai/whisper](https://github.com/openai/whisper) | 114k | 语音识别原版 | 讲"这就是那个模型"，对比 tiny/base 精度 | ★★☆ |
| [modelscope/FunASR](https://github.com/modelscope/FunASR) | 21k | 阿里中文语音识别 | **中文识别比 whisper 准**，爱国产选它 | ★★☆ |
| [PaddlePaddle/PaddleOCR](https://github.com/PaddlePaddle/PaddleOCR) | 94k | 中文 OCR 之王 | 拍一张课本照片 → 直接出可编辑文字 | ★☆☆ |
| [opendatalab/MinerU](https://github.com/opendatalab/MinerU) | 85k | PDF → Markdown | 给 RAG 准备资料时用，讲"数据怎么进 AI" | ★★☆ |
| [78/xiaozhi-esp32](https://github.com/78/xiaozhi-esp32) | 34k | 开源 AI 语音硬件 | 有硬件就演示"50 元的 AI 音箱" | ★★★ |

### D 类｜生成式创作（出图 / 出音 / 出片）

| 项目 | 星 | 是什么 | 课上怎么用 | 难度 |
|---|---|---|---|---|
| [Comfy-Org/ComfyUI](https://github.com/Comfy-Org/ComfyUI) | 150k | 节点式图像生成 | 有显卡：现场出图，讲"扩散模型" | ★★★ |
| [AUTOMATIC1111/stable-diffusion-webui](https://github.com/AUTOMATIC1111/stable-diffusion-webui) | 165k | SD 经典 WebUI | ⚠️ 2026-03 起基本停更，选题时优先 ComfyUI | ★★☆ |
| [bilibili/GPT-SoVITS](https://github.com/bilibili/GPT-SoVITS) | 64k | 1 分钟语音克隆 | 克隆老师的声音读课文，效果炸裂（需 GPU） | ★★★ |
| [2noise/ChatTTS](https://github.com/2noise/ChatTTS) | 40k | 对话式 TTS | CPU 可跑，中文自然 | ★★☆ |
| [harry0703/MoneyPrinterTurbo](https://github.com/harry0703/MoneyPrinterTurbo) | 148k | 一句话生成短视频 | 演示"AI 全自动流水线"，顺带讲内容合规 | ★★☆ |
| [QwenLM/Qwen-Image](https://github.com/QwenLM/Qwen-Image) | 8.5k | 通义开源生图模型 | 中文提示词友好，讲"国产开源" | ★★★ |

### E 类｜打开黑盒（讲原理最好用，纯网页）

| 项目 | 星 | 是什么 | 课上怎么用 |
|---|---|---|---|
| [tensorflow/playground](https://github.com/tensorflow/playground) | 13k | 神经网络游乐场 | 拖隐藏层，看分类边界变化，5 分钟讲完"训练" |
| [poloclub/transformer-explainer](https://github.com/poloclub/transformer-explainer) | 9.3k | Transformer 交互式讲解 | GPT 怎么"预测下一个词"，逐层可视化 |
| [bbycroft/llm-viz](https://github.com/bbycroft/llm-viz) | 5.6k | GPT 推理 3D 可视化 | 讲"一次前向传播到底算什么" |
| [poloclub/cnn-explainer](https://github.com/poloclub/cnn-explainer) | 9.1k | CNN 卷积可视化 | 配合 YOLO 讲"它到底在看什么" |
| [labmlai/annotated_deep_learning_paper_implementations](https://github.com/labmlai/annotated_deep_learning_paper_implementations) | 68k | 60+ 论文逐行注释 | 老师备课用 |

### F 类｜中文课程与教材（备课 / 课后自学 / 布置作业）

| 项目 | 星 | 是什么 | 怎么用 |
|---|---|---|---|
| [datawhalechina/hello-agents](https://github.com/datawhalechina/hello-agents) | 89k | 《从零开始构建智能体》 | 中文，最适合布置"课后做 Agent" |
| [datawhalechina/happy-llm](https://github.com/datawhalechina/happy-llm) | 35k | 《从零开始构建大模型》 | 讲原理 + 动手 |
| [datawhalechina/llm-cookbook](https://github.com/datawhalechina/llm-cookbook) | 25k | 吴恩达课程中文版 | 提示词工程入门，可直接当讲义 |
| [datawhalechina/llm-universe](https://github.com/datawhalechina/llm-universe) | 14k | 小白大模型应用开发 | 方案 B 的延伸教材 |
| [datawhalechina/self-llm](https://github.com/datawhalechina/self-llm) | 33k | 开源模型部署/微调指南（国内环境） | **解决"下不动模型"的实战手册** |
| [microsoft/generative-ai-for-beginners](https://github.com/microsoft/generative-ai-for-beginners) | 125k | 微软 21 课生成式 AI | 英文但结构极好，可挑章节 |
| [microsoft/AI-For-Beginners](https://github.com/microsoft/AI-For-Beginners) | 72k | 12 周 24 课 AI 通识 | 理论课教材 |
| [microsoft/ai-agents-for-beginners](https://github.com/microsoft/ai-agents-for-beginners) | 82k | 18 课 Agent 入门 | 进阶班 |
| [mlabonne/llm-course](https://github.com/mlabonne/llm-course) | 85k | LLM 学习路线图 + Colab | 给学生一张"以后怎么学"的地图 |
| [d2l-ai/d2l-zh](https://github.com/d2l-ai/d2l-zh) | 83k | 《动手学深度学习》中文版 | 全球 500+ 大学在用，最权威的中文教材 |
| [karpathy/nanoGPT](https://github.com/karpathy/nanoGPT) | 65k | 300 行训一个 GPT | 老师自己看懂原理的最佳材料 |
| [karpathy/micrograd](https://github.com/karpathy/micrograd) | 19k | 100 行自动求导 | 讲"反向传播"用，可现场跑 |

---

## 5. 可直接抄的演示代码

### ① ollama：断网也能回答（课 1 开场）

```bash
# 课前准备（一次性）
ollama pull qwen3:0.6b      # 小模型，几百 MB，CPU 秒回
ollama pull qwen3:8b        # 大模型，用来对比（内存 ≥16G）

# 课堂演示
ollama run qwen3:0.6b "用一句话解释什么是人工智能"
ollama run qwen3:8b   "用一句话解释什么是人工智能"
```

> 若 `qwen3:0.6b` 已下架，用 `ollama list` 或官网 Models 里**参数量最小**的那个即可，讲的是"大小对比"，不是具体版本。

### ② YOLO：3 行代码 + 摄像头（课 1 高潮）

```python
# pip install ultralytics
from ultralytics import YOLO

model = YOLO("yolo11n.pt")        # n = nano，CPU 也能实时；具体权重名以 README 为准
model.predict(source=0, show=True)  # source=0 是摄像头，也可以填图片/文件夹/视频路径
```

命令行版更短：

```bash
yolo predict model=yolo11n.pt source=0 show=True
```

### ③ Gradio + ollama：30 行做一个网页 AI（课 2 方案 B）

```python
# pip install gradio ollama
import gradio as gr
from ollama import chat

SYSTEM = "你是一位耐心的初中数学老师，回答不超过 100 字，先给思路再给答案。"

def reply(msg, history):
    messages = [{"role": "system", "content": SYSTEM}] + history + [{"role": "user", "content": msg}]
    return chat(model="qwen3:0.6b", messages=messages)["message"]["content"]

gr.ChatInterface(reply, title="我们班的 AI 助教").launch()
```

课堂上让学生改 `SYSTEM` 那一行：换学科、换语气、加"只用英文回答"——**一句话就能感受"提示词工程"**。

### ④ whisper.cpp：现场说话 → 文字（课 1）

```bash
# Windows：下载 release 里的 whisper-cli.exe + ggml-base.bin（base 模型约 140MB）
whisper-cli.exe -m ggml-base.bin -f 学生录音.wav -l zh
```

### ⑤ AnythingLLM：零代码知识库（课 2 方案 A）

不需要命令，全图形化：

1. 官网下载桌面版 → 安装
2. `Settings → LLM Preference` 选 **Ollama**，模型选本地已拉取的
3. 新建 Workspace → **上传 PDF / Word / 网页链接** → 等 embedding 完成
4. 提问，并在回答下方点开"引用来源"——**这一步是讲 RAG 的关键**

---

## 6. 机房环境避坑指南（这一节比项目清单更重要）

我这台机器实测的网络状况（2026-12-05）：

| 地址 | 结果 |
|---|---|
| `github.com` | ❌ 超时 |
| `huggingface.co` | ❌ 超时 |
| `api.github.com` | ✅ 正常 |
| `hf-mirror.com` | ✅ 正常 |
| `modelscope.cn`（魔搭） | ✅ 302 正常 |
| `gitee.com` | ✅ 正常 |
| `pypi.org` | ⚠️ 通但慢（8s） |

**结论：课堂上最大的坑不是代码，是下载。**

### 课前 15 分钟检查清单

- [ ] **提前把模型文件下到 U 盘**：`qwen3:0.6b`（约 500MB）、`yolo11n.pt`（约 5MB）、`ggml-base.bin`（约 140MB）
- [ ] **提前 `pip install`**：`ultralytics`、`gradio`、`ollama`（机房首次装 torch 要 1–2GB，绝不要课上装）
- [ ] **准备离线包**：`pip download -d ./wheels ultralytics` 拷到机房
- [ ] 教室**投屏 + 一台备用机**：演示机崩了立刻换
- [ ] 手机热点备用（很多学校机房限速）

### 国内加速三板斧

```bash
# 1) GitHub 下载慢 → 用代理前缀（这类站点常变，课前现测一个能用的）
#    https://ghproxy.net/https://github.com/用户名/仓库/releases/download/...

# 2) HuggingFace 模型 → 镜像
set HF_ENDPOINT=https://hf-mirror.com

# 3) pip → 清华源
pip install ultralytics -i https://pypi.tuna.tsinghua.edu.cn/simple
```

**最稳的一招：用 [ModelScope 魔搭](https://modelscope.cn) 代替 HuggingFace 下模型**，国内直连，中文模型最全，还有一键 Notebook（学生不用装环境）。

> 若机房完全不能联网：把「课 1」改成 **ollama + YOLO 本地演示**（这两个都能离线跑），
> 把「课 2」改成 **让学生在纸上设计一个 AI 应用 + 老师演示 AnythingLLM**。

---

## 7. 自己继续挖项目的 6 个搜索语法

GitHub 搜索框直接粘，比"AI 项目推荐"文章靠谱：

```
topic:llm stars:>10000 sort:stars            # 按主题 + 星数
topic:rag pushed:>2026-09-01                 # 还在活跃维护的
language:python topic:computer-vision        # 按语言
"大模型" in:description stars:>5000          # 中文项目
user:datawhalechina                          # 跟一个高质量中文组织
topic:llm course in:name,description         # 教程类
```

**筛项目看 4 个指标**：⭐ 星数（够不够多人验证）、`Updated` 时间（2026 年还在更新吗）、`Issues` 里有没有人问"装不上"、README 有没有**中文版和一键安装包**。

---

## 8. 如果学生基础较好（竞赛班 / 计算机社团）

按这个顺序加餐，一条主线走通"从使用到改造"：

1. [karpathy/micrograd](https://github.com/karpathy/micrograd)（19k）— 100 行手写自动求导
2. [karpathy/nanoGPT](https://github.com/karpathy/nanoGPT)（65k）— 300 行训一个 GPT
3. [datawhalechina/happy-llm](https://github.com/datawhalechina/happy-llm)（35k）— 中文版从零构建
4. [datawhalechina/hello-agents](https://github.com/datawhalechina/hello-agents)（89k）— 从零构建 Agent
5. [browser-use/browser-use](https://github.com/browser-use/browser-use)（123k）— 让 AI 真的操作浏览器
6. [langchain-ai/langchain](https://github.com/langchain-ai/langchain)（150k）— 工程化那把"胶水"

---

### 最后一句建议

给中学生/本科生演示，**"AI 能做什么"比"AI 怎么实现"重要得多**。
一节课讲清 3 件事就够：**它能看见、它能听懂、它的答案可能是编的**。
第三点（幻觉）比前两点更能让他们受益一辈子。

---

*本清单所有项目均为今日 GitHub 实时检索所得，星标数据随时间变化。*
