/* 第二节课 · 14 页 */
(function () {
  window.SLIDES = window.SLIDES || [];

  function gapVisual() {
    return `<div style="width:100%;display:flex;flex-direction:column;gap:10px">
      <div style="border:2px solid #2f6df6;border-radius:12px;padding:14px 16px">
        <div style="font-size:13px;font-weight:800;color:#2f6df6;letter-spacing:.08em">模型脑子里有的</div>
        <div style="font-size:15px;color:#5c6878;margin-top:6px;line-height:1.6">公开语料 · 维基百科 · 网页 · 书<br>→ 关于"世界"的通用规律</div>
      </div>
      <div style="text-align:center;font-size:12px;color:#c0341a;letter-spacing:.2em">✕ 缺口</div>
      <div style="border:2px dashed #c0341a;border-radius:12px;padding:14px 16px;background:#fff7f5">
        <div style="font-size:13px;font-weight:800;color:#c0341a;letter-spacing:.08em">模型脑子里没有的</div>
        <div style="font-size:15px;color:#5c6878;margin-top:6px;line-height:1.6">我们班的课表 · 课程手册 · 社团章程<br>→ 它只能靠"猜"，而猜=编</div>
      </div>
    </div>`;
  }

  function ragFlow() {
    const box = (t, d, c) => `<div style="flex:1;border:1px solid #e4e8ee;border-radius:12px;padding:14px;text-align:center;background:#fff">
      <div style="font-size:22px">${c}</div>
      <div style="font-weight:800;font-size:15px;margin:6px 0 2px">${t}</div>
      <div style="font-size:12px;color:#8b99aa;line-height:1.5">${d}</div>
    </div>`;
    return `<div style="display:flex;gap:8px;align-items:stretch;width:100%">
      ${box('切块 + 向量化', '资料 → 数字指纹', '①')}
      <div style="align-self:center;color:#b3bdc9">→</div>
      ${box('检索', '找出最相近的几块', '②')}
      <div style="align-self:center;color:#b3bdc9">→</div>
      ${box('拼进提示词', '连同问题一起给模型', '③')}
    </div>`;
  }

  const S = [

  /* 21 */
  {
    type: 'cover', lesson: 2, nav: '封面 · 课 2',
    chip: '第二节 · 40 分钟 · 动手为主',
    title: '做一个<br>属于我们班的 AI',
    subtitle: '上一节我们"用"AI。这一节，我们让它只懂我们班的事 ——<br>而且你会发现，难的不是模型，是资料。',
    meta: [
      { v: '0 行代码', k: '方案 A' }, { v: '5 步', k: '装完即可用' }, { v: '40 分钟', k: '含动手时间' }
    ],
    minutes: 2,
    notes: `【衔接】"上节课最后一句话是：它会编。今天我们就来解决'编'这个问题——不是让它更聪明，而是给它资料。"

【开场提问】"如果我让 ChatGPT 回答'我们班周几上 AI 课'，它会怎么答？"——学生一般会笑：它不知道。顺势引出：为什么不知道？`
  },

  /* 22 */
  {
    type: 'bullets', lesson: 2, nav: '任务卡',
    kicker: '今天的任务', title: '任务卡：让它读懂我们的手册',
    lead: '一个具体、可验收的小目标，比"学 AI"有用得多。',
    items: [
      '<b>输入</b>：一份真实资料（课程手册 / 社团章程 / 课本一章）',
      '<b>输出</b>：一个能答"我们班的事"的问答机器人',
      '<b>验收标准</b>：它的每个回答，都能点开看到<b>出处</b>',
      '<b>加分项</b>：问到资料里没有的内容时，它会老实说"资料里没有"'
    ],
    minutes: 3,
    notes: `【为什么要强调"出处"】这是把学生从"AI 用户"变成"AI 审阅者"的关键动作。没有出处的 AI 答案，在学习和工作里都不能用。

【准备】老师课前把课程手册转成 PDF 或 txt，放到共享文件夹。学生用自己的资料也行，但要提醒：不要用含个人隐私的文件。`
  },

  /* 23 */
  {
    type: 'split', lesson: 2, nav: '为什么它答不出',
    kicker: '问题定位', title: '为什么它答不出我们班的事？',
    lead: '不是它笨，是它<b>没见过</b>。参数里没有的东西，它只能靠猜 —— 而猜，就是编。',
    items: [
      '它的训练数据是公开语料，截止到某个时间点',
      '我们班的课表、手册、内部通知，从来没上网',
      '你越追问，它越会"补细节"，编得越像真的',
      '<b>结论：知识不在模型里，就给它送进去</b>'
    ],
    html: gapVisual(),
    minutes: 4,
    notes: `【关键概念】区分两种"知识"：
- 模型参数里的知识（通用的、模糊的、会过期的）
- 外部资料里的知识（具体的、准确的、可更新的）

【追问】"那为什么不干脆把所有资料都拿去训练一遍？"——成本极高（一次训练几十万美元），而且资料一改就得重训。所以才有 RAG。`
  },

  /* 24 */
  {
    type: 'section', lesson: 2, nav: 'RAG 是什么',
    kicker: '解决办法', big: 'RAG', title: '检索增强生成',
    subtitle: 'Retrieval-Augmented Generation：先查资料，再回答。'
  },

  /* 25 */
  {
    type: 'split', lesson: 2, nav: 'RAG 三步',
    kicker: '原理 · 3 步', title: '其实只有三步，一点都不神秘',
    lead: '把"开卷考试"这个比喻讲透，学生就懂了 —— 考前先把书翻到相关那几页，再动笔。',
    items: [
      '① <b>切块存起来</b>：资料切成小段，每段算一个"数字指纹"（向量）',
      '② <b>检索</b>：你的问题也算指纹，找出最像的几段',
      '③ <b>拼装</b>：把这几段和问题一起塞给模型 —— "看着资料回答"',
      '模型还是那个模型，只是<b>开卷了</b>'
    ],
    html: ragFlow(),
    minutes: 5,
    notes: `【比喻】开卷考试。闭卷考试靠背（参数），开卷考试靠翻书（检索）。翻书翻得准，答案就准；翻错页，答案就错。

【难点预告】"那如果资料切得不好、或者问题问得太绕，检索就会失败 —— 这时它又会开始编。所以 RAG 不是万能的，它只是把'编'的概率降低了。"

【板书】资料 → 切块 → 向量 → 检索 → 拼提示词 → 模型回答。`
  },

  /* 26 */
  {
    type: 'steps', lesson: 2, nav: '动手 ①：AnythingLLM',
    kicker: '动手 ① · 0 行代码', title: '装一个，5 步就能用',
    lead: 'AnythingLLM 有桌面安装包，Windows 双击即可，不需要 Docker、不需要命令行。',
    tight: true,
    steps: [
      { text: '下载桌面版并安装（约 300MB，离线包可提前拷）', sub: 'anythingllm.com → Download for Windows' },
      { text: '打开设置，把模型选成 <b>Ollama</b>，指向本机 <code class="inline">127.0.0.1:11434</code>', sub: '这样断网也能用；有 API Key 也可以填在线的' },
      { text: '新建一个 Workspace，起名叫"我们班"', sub: '一个 Workspace = 一套独立的知识库' },
      { text: '把课程手册拖进去，等它变成"已嵌入"', sub: '第一次会下载一个小的向量模型（约 100MB）' },
      { text: '开始提问 —— 注意回答下方会列出<b>引用了哪几段</b>', sub: '点开引用，这是本节课的高潮' }
    ],
    minutes: 8,
    notes: `【课堂节奏】这 8 分钟是学生动手时间。老师做巡场，重点解决三个问题：
1. 模型没连上（Ollama 服务没启动 —— 最常见）
2. PDF 是扫描件（文字提取不出来，需要 OCR，直接换一份文字版）
3. 嵌入模型下载卡住（课前预下载，或者换成 API 版本）

【提示】如果机房网络差，改为"老师演示 + 学生两人一组讨论问题"，不要硬等。`
  },

  /* 27 */
  {
    type: 'table', lesson: 2, nav: '对比实验',
    kicker: '对比实验', title: '喂 vs 不喂，差别在这里',
    lead: '同一个问题，问两次：一次关掉知识库，一次打开。让学生自己说出差别。',
    heads: ['你问它', '没喂资料（闭卷）', '喂了资料（开卷）'],
    rows: [
      ['我们班周几上 AI 课？', '<span class="bad">编一个像样的答案</span>', '<span class="good">手册第 3 页：每周二下午</span>'],
      ['期末成绩怎么算？', '<span class="bad">"通常由平时和期末组成…"</span>', '<span class="good">手册第 7 页：平时 40% + 期末 60%</span>'],
      ['手册里没写的呢？', '<span class="bad">继续编</span>', '<span class="good">"资料中没有相关信息"</span>']
    ],
    lab: 'labs/rag-compare.html',
    labLabel: '↗ 打开离线版「喂 vs 不喂」（AnythingLLM 崩了就用它，3 秒出结果）',
    minutes: 5,
    notes: `【这是全课最有说服力的一页】一定要让学生亲眼看"闭卷时它编得多像真的"。

【离线版已备好】桌面双击 run.bat 后，点本页下面那个橙色按钮，就能在浏览器里跑完同样的四步：① 闭卷问一次（它答"周三上午"，没有任何引用）→ ② 上传《课程手册》.pdf，看切块与向量 → ③ 同一个问题再问（答"周二下午第 7、8 节"，下面列出第 3 页）→ ④ 点"看原文"，右侧自动翻到第 3 页并高亮那一句。用的是本机 Ollama 的同一个小模型，检索是真实计算的，不需要 AnythingLLM。

【收口】"同一个模型、同一个问题，唯一的区别是我们给了它资料。所以——AI 应用的核心竞争力，往往不在模型，在数据和检索质量。"

【延伸】这也是为什么企业做 AI，第一件事往往是"整理文档"。`
  },

  /* 28 */
  {
    type: 'bullets', lesson: 2, nav: '怎么识别编造',
    kicker: '关键技能', title: '三招识别"它在编"',
    lead: '这套方法，比记住任何工具名都有用。',
    items: [
      '<b>看引用</b>：能不能点开、页码对不对、原文真的这么写吗',
      '<b>问细节</b>：让它给出处、给原文、给日期 —— 编的东西经不起追问',
      '<b>交叉验证</b>：换个模型问同一个问题，两个都编一样的概率很低',
      '养成一个习惯：<b>凡是能查到的事实，都不要只信它一次</b>'
    ],
    minutes: 3,
    notes: `【活动】现场让一个学生出题："问一个我们班手册里确实有、但很少人注意的细节"。然后用两种方式各问一次，对比引用。

【价值】这三招可以迁移到所有 AI 工具：写作、编程、查资料。`
  },

  /* 29 */
  {
    type: 'steps', lesson: 2, nav: '动手 ②：Dify 工作流',
    kicker: '动手 ② · 看得见的流程', title: '换一个工具，看清里面发生了什么',
    lead: 'AnythingLLM 把细节藏起来了。Dify 把它们摊开在画布上 —— 拖拽连线，就能看懂 RAG 的每一步。',
    tight: true,
    steps: [
      { text: 'docker 起一个 Dify（或直接用老师的演示环境）', sub: 'docker compose up -d，浏览器打开 localhost' },
      { text: '新建"知识库"，上传同一份手册，看它自动切块', sub: '能看到每一块的字数、切在哪 —— 这一步最直观' },
      { text: '新建"聊天助手"，把知识库挂上去', sub: '脑子里要有那张图：问题 → 检索 → 拼装 → 回答' },
      { text: '点"调试"，看它这次到底检索到了哪几段', sub: '这就是可解释性：你能看到它"看了什么才这么答"' }
    ],
    minutes: 7,
    notes: `【价值】从"黑盒产品"到"可视流程"，认知层级完全不同。学生看完会说"原来就这么几步"。

【如果没时间】只演示"知识库自动切块"那一步，30 秒，冲击力很强：一份 PDF 被切成几十块，每块带编号。

【对比】AnythingLLM = 买现成的；Dify = 自己搭。产品经理和工程师的分工，大概就是这个区别。`
  },

  /* 30 */
  {
    type: 'code', lesson: 2, nav: '进阶：30 行代码',
    kicker: '进阶 · 有基础的同学', title: '30 行代码，自己造一个助教',
    lead: '不需要框架，Gradio + Ollama 就够。改一行提示词，它就换一个身份。',
    small: true,
    code: `<span class="k">import</span> gradio <span class="k">as</span> gr
<span class="k">from</span> ollama <span class="k">import</span> chat

<span class="c"># ← 这一行是"人格开关"，课堂活动就改这里</span>
SYSTEM = <span class="s">"你是一位耐心的初中数学老师。回答不超过 100 字，先给思路，再给答案。"</span>

<span class="k">def</span> reply(msg, history):
    messages = [{<span class="s">"role"</span>: <span class="s">"system"</span>, <span class="s">"content"</span>: SYSTEM}] + history \\
             + [{<span class="s">"role"</span>: <span class="s">"user"</span>, <span class="s">"content"</span>: msg}]
    <span class="k">return</span> chat(model=<span class="s">"qwen3:0.6b"</span>, messages=messages)[<span class="s">"message"</span>][<span class="s">"content"</span>]

gr.ChatInterface(reply, title=<span class="s">"我们班的 AI 助教"</span>).launch()`,
    minutes: 6,
    notes: `【课堂活动 —— 全班一起改 SYSTEM 这一行】
- 改成"你是一位严格的英语老师，只回答英文"
- 改成"你是一位苏格拉底式的老师，从不直接给答案，只提问"
- 改成"你是一位小学二年级学生，用很幼稚的语气回答"

【提问】"代码一行没变，为什么它变成了另一个人？"——因为提示词变成了它这次"猜下一个词"的上下文。这就是提示词工程的本质。

【注意】0.6B 模型对提示词的服从度较弱，效果不明显是正常的。有 8B 更好。`
  },

  /* 31 */
  {
    type: 'bullets', lesson: 2, nav: '提示词工程',
    kicker: '一项通用能力', title: '提示词工程不是玄学，是"把要求说清楚"',
    lead: '同一件事，说清楚和说不清楚，结果差很远。',
    items: [
      '<b>给角色</b>：你是谁（老师 / 审稿人 / 面试官）',
      '<b>给格式</b>：用表格、分三点、不超过 100 字',
      '<b>给例子</b>：照着这个风格写（few-shot）',
      '<b>给限制</b>：不知道就说不知道，别编',
      '顺序也有讲究：<b>把最重要的要求放在最后</b>'
    ],
    minutes: 3,
    notes: `【活动】把"帮我写一篇关于环保的作文"改写成一条高质量提示词，全班一起改，看输出质量的变化。

【收口】"提示词写得好，说明你想得清楚。它不是技巧，是表达能力的延伸。"`
  },

  /* 32 */
  {
    type: 'cards', lesson: 2, nav: '生成式创作',
    kicker: '另一个方向', title: '不只文字：图片、声音、视频',
    lead: '这些项目都能本地跑，但需要显卡 —— 今天先看效果，原理以后再说。',
    cards: [
      { name: 'ComfyUI', star: '150k', tag: '节点式出图', desc: '把"文生图"拆成一条流水线：编码 → 采样 → 解码，每一步都能改。' },
      { name: 'GPT-SoVITS', star: '64k', tag: '1 分钟克隆声音', desc: '给它一分钟录音，就能用那个声音读任何文字。效果惊人，风险也惊人。' },
      { name: 'MoneyPrinterTurbo', star: '148k', tag: '一句话出短视频', desc: '文案、配音、素材、字幕全自动。演示"AI 流水线"最直观。' },
      { name: 'Qwen-Image', star: '8.5k', tag: '国产开源生图', desc: '中文提示词理解好，阿里开源，可商用。' }
    ],
    minutes: 4,
    notes: `【演示策略】有显卡就现场跑 ComfyUI 出图（30 秒一张）；没显卡就放一段录屏。

【必备的一段话】"越是这种东西，越要讲清边界：声音克隆已经被用来做电信诈骗，视频换脸已经在新闻里出现过。这不是技术问题，是使用者的选择。"`
  },

  /* 33 */
  {
    type: 'bullets', lesson: 2, nav: '三个风险',
    kicker: '必须讲的', title: '用之前，先知道三条红线',
    lead: '技术没有价值观，但使用技术的人必须有。',
    items: [
      '<b>版权</b>：训练数据、生成结果的归属，法律还在追赶；商用要格外小心',
      '<b>真实性</b>：声音克隆、换脸、伪造截图 —— "有图有真相"已经不成立了',
      '<b>标识</b>：AI 生成的内容应当标注；很多学校已把它写进作业规范',
      '对你个人最实际的一条：<b>用 AI 写作业，你要能解释每一句话</b>'
    ],
    minutes: 3,
    notes: `【不要回避】这页不要讲成"思想品德课"。用具体案例：
- 有学生用 AI 生成论文被查重系统识别（不是查 AI，是查"没有过程"）
- 有公司用 AI 生成图片商用被起诉

【落点】"AI 让'产出'变便宜了，所以'判断力'变贵了。"`
  },

  /* 34 */
  {
    type: 'end', lesson: 2, nav: '两节课回顾',
    kicker: '回顾 · 两节课',
    title: '从"用 AI"到"做一个 AI"',
    items: [
      '课 1：它能<b>看</b>、能<b>听</b>、能<b>说</b> —— 本质都是在数字里找规律',
      '课 1：它给的是<b>概率</b>，所以会编 —— 重要的事要核对来源',
      '课 2：知识不在模型里，就<b>给它送进去</b> —— 这就是 RAG',
      '课 2：同一个模型，<b>资料和提示词</b>决定了它是不是"我们班的 AI"'
    ],
    subtitle: '作业：给你的社团 / 班级做一个问答机器人，下周带来演示 3 分钟。<br>要求：说出一个它答对的、一个它答错的。',
    minutes: 3,
    notes: `【最后的作业设计】重点在"说出它答错的一个"——这要求学生真的去测试、去审阅，而不是交一个能跑的玩具。

【后续路线】想继续学的同学：
1. datawhalechina/hello-agents —— 从零构建智能体（中文）
2. mlabonne/llm-course —— 完整学习路线图
3. karpathy/nanoGPT —— 亲手训一个 GPT

【结束语】"这两节课我们没有写很多代码。但你们见过了 AI 的三种感官、它的撒谎方式、以及怎么把一个通用模型改造成只属于你们的东西。剩下的，是你们自己的事了。"`
  }

  ];

  window.SLIDES = window.SLIDES.concat(S);
})();
