/* 第一节课 · 20 页 */
(function () {
  window.SLIDES = window.SLIDES || [];

  /* ---- 小工具：用代码生成示意图，避免外链图片 ---- */
  function pixelGrid() {
    // 8×8 灰度图：画一个简笔"人脸"
    const face = [
      '. . . . . . . .',
      '. . # # # # . .',
      '. # . . . . # .',
      '# . # . . # . #',
      '# . . . . . . #',
      '# . # . . # . #',
      '. # . # # . # .',
      '. . # # # # . .'
    ];
    let cells = '';
    face.forEach(row => row.split(' ').forEach(ch => {
      const dark = ch === '#';
      cells += `<div style="aspect-ratio:1;border-radius:2px;background:${dark ? '#20303f' : '#e9eef4'}"></div>`;
    }));
    return `<div>
      <div style="display:grid;grid-template-columns:repeat(8,1fr);gap:4px;width:300px;margin:0 auto">${cells}</div>
      <div style="text-align:center;font:600 14px/1.6 Consolas,monospace;color:#5c6878;margin-top:14px">
        182 × 182 × 3 = <b style="color:#ff5a1f">99,372</b> 个数字
      </div>
    </div>`;
  }

  function waveform() {
    let d = 'M0,90 ';
    for (let x = 0; x <= 420; x += 3) {
      const y = 90 + Math.sin(x / 9) * 34 * Math.sin(x / 90) + Math.sin(x / 3.1) * 7;
      d += `L${x},${y.toFixed(1)} `;
    }
    return `<div style="width:100%">
      <svg viewBox="0 0 420 180" style="width:100%;height:auto">
        <rect x="0" y="0" width="420" height="180" fill="#fff"/>
        <line x1="0" y1="90" x2="420" y2="90" stroke="#e4e8ee" stroke-width="1"/>
        <path d="${d}" fill="none" stroke="#2f6df6" stroke-width="2.2" stroke-linejoin="round"/>
      </svg>
      <div style="display:flex;justify-content:space-between;font:600 13px/1.6 Consolas,monospace;color:#5c6878;margin-top:8px">
        <span>0 秒</span><span>16000 次采样 / 秒</span><span>0.1 秒</span>
      </div>
    </div>`;
  }

  function nextToken() {
    const words = ['我', '今天', '想', '吃', '火'];
    const probs = [['锅', 0.71], ['面', 0.14], ['饭', 0.09], ['鸡', 0.04], ['…', 0.02]];
    const chips = words.map(w => `<span style="display:inline-block;background:#eef1f6;border-radius:6px;padding:6px 12px;margin:0 4px 8px 0;font-size:19px;font-weight:700">${w}</span>`).join('');
    const bars = probs.map(([w, p]) => `
      <div style="display:flex;align-items:center;gap:10px;margin:9px 0">
        <div style="width:30px;font-size:19px;font-weight:800;text-align:right">${w}</div>
        <div style="flex:1;height:16px;background:#eef1f6;border-radius:8px;overflow:hidden">
          <div style="width:${(p * 100).toFixed(0)}%;height:100%;background:${p > .5 ? '#ff5a1f' : '#9fb3cc'}"></div>
        </div>
        <div style="width:48px;font:600 14px/1 Consolas,monospace;color:#5c6878">${(p * 100).toFixed(0)}%</div>
      </div>`).join('');
    return `<div style="width:100%">
      <div style="margin-bottom:6px">${chips}</div>
      <div style="font-size:13px;color:#8b99aa;letter-spacing:.08em;margin:10px 0 4px">下一个词的概率</div>
      ${bars}
    </div>`;
  }

  function flow(boxes) {
    // 竖向流水线：在 1fr 的窄栏里比横排更稳，不会折行
    return `<div style="width:100%;display:flex;flex-direction:column">
      ${boxes.map((b, i) => `
        <div style="display:flex;align-items:center;gap:13px">
          <div style="width:40px;height:40px;flex:none;border:1px solid #e4e8ee;border-radius:11px;
                      display:grid;place-items:center;font-size:19px;background:#fff">${b.icon}</div>
          <div style="flex:1;min-width:0">
            <div style="font-size:16.5px;font-weight:800;line-height:1.3">${b.name}</div>
            <div style="font-size:12px;color:#8b9aab">${b.sub || ''}</div>
          </div>
          <div style="font-size:11px;color:#c3ccd8;font-weight:700;letter-spacing:.06em">0${i + 1}</div>
        </div>
        ${i < boxes.length - 1 ? '<div style="margin:3px 0 3px 19px;width:2px;height:12px;background:#e8edf3"></div>' : ''}
      `).join('')}
    </div>`;
  }

  function netSvg() {
    const layers = [3, 5, 5, 1];
    const pts = [];
    layers.forEach((n, li) => {
      for (let i = 0; i < n; i++) {
        pts.push({ x: 60 + li * 100, y: 90 + (i - (n - 1) / 2) * 40, l: li });
      }
    });
    let lines = '';
    for (let a = 0; a < pts.length; a++) for (let b = 0; b < pts.length; b++) {
      if (pts[b].l === pts[a].l + 1) {
        lines += `<line x1="${pts[a].x}" y1="${pts[a].y}" x2="${pts[b].x}" y2="${pts[b].y}" stroke="#dfe5ee" stroke-width="1.4"/>`;
      }
    }
    const dots = pts.map(p =>
      `<circle cx="${p.x}" cy="${p.y}" r="9" fill="${p.l === 0 ? '#2f6df6' : p.l === 3 ? '#ff5a1f' : '#0e1319'}"/>`).join('');
    return `<svg viewBox="0 0 420 180" style="width:100%;height:auto">${lines}${dots}</svg>`;
  }

  /* ================= 幻灯片 ================= */
  const S = [

  /* 01 */
  {
    type: 'cover', lesson: 1, nav: '封面 · 课 1',
    chip: '第一节 · 40 分钟 · 现场演示',
    title: 'AI 能看见、<br>能听见、能说话',
    subtitle: '今天不写代码，只做三件事：让它看见你、听懂你、然后回答你。<br>最后再告诉你一件更重要的事。',
    meta: [
      { v: '4 个', k: '现场实验' }, { v: '0 行', k: '需要你写的代码' }, { v: '不需要', k: '联网（本地模型）' }
    ],
    minutes: 2,
    notes: `【开场 30 秒】先不要讲概念。走到讲台，投屏，打开终端，输入一条命令，让模型在断网状态下回答问题。

第一句话可以这样说：<b>"今天我们不讲 AI 的历史，也不背定义。我们就干一件事——看看它到底能干什么，以及它什么时候会骗你。"</b>

【纪律】强调：接下来所有演示都是真机、真模型，不是录屏。可以随时打断我提问。`
  },

  /* 02 */
  {
    type: 'bullets', lesson: 1, nav: '今天只做三件事',
    kicker: '课程地图', title: '今天只做三件事', lead: '每件事都有一个现场实验，你只需要观察。',
    items: [
      '<b>让它看见</b> —— 摄像头对着教室，它实时框出每个人',
      '<b>让它听见</b> —— 你随便说一句话，三秒后变成文字',
      '<b>让它说话</b> —— 同一个问题，两个"脑容量"不同的模型，答案不一样',
      '最后一个提醒：<b>它会一本正经地编造答案</b> —— 这比前三条都重要'
    ],
    minutes: 2,
    notes: `把这三件事写在黑板左侧，讲完一条打一个勾。学生有"进度感"，注意力更容易维持。

第四点留个悬念，先不解释，讲："等下我会当场让它编一个谎话给你们看。"`
  },

  /* 03 */
  {
    type: 'quote', lesson: 1, nav: '核心观念',
    title: 'AI 不是魔法，<br>它是在数据里找规律。',
    by: '这句话如果只记一句，就记这句',
    minutes: 2,
    notes: `这句话是整节课的"锚"。后面每个实验都要回到它：

- 看见 → 在像素数字里找规律
- 听见 → 在波形数字里找规律
- 说话 → 在词语搭配里找规律

【提问】"那它有没有可能找错规律？"——埋下伏笔，为幻觉那页做铺垫。`
  },

  /* 04 */
  {
    type: 'steps', lesson: 1, nav: '实验 0：断网的 AI',
    kicker: '实验 0', title: '先来一个反常识的：把网线拔了',
    lead: '大部分同学以为 AI 都在云端。今天第一个实验，就是拆掉这个假设。',
    steps: [
      { text: '课前我已经把模型下载到这台电脑（约 600MB，离线导入的）', sub: 'ollama run qwen3:0.6b' },
      { text: '现在，关掉 WiFi、拔掉网线 —— 确认真的断网了', sub: '看右下角网络图标，或者打开一个网页试试' },
      { text: '问它一个问题：<code class="inline">用一句话解释什么是人工智能</code>', sub: 'ollama run qwen3:0.6b "用一句话解释什么是人工智能"' },
      { text: '它照样回答。因为模型已经躺在这台电脑的硬盘里', sub: '不是"联网查资料"，是"本地算出来的"' }
    ],
    minutes: 5,
    notes: `【必做的动作】真的拔网线，或者把 WiFi 关掉，让学生看到。这个动作的说服力比讲十遍"本地推理"都强。

【预期输出】小模型（0.6B）的回答会比较短、有时不太通顺——这正好是下一环节的伏笔："为什么它答得没那么好？因为脑容量小。"

【常见提问】
Q: 那它是不是提前把答案存起来了？
A: 没有。它只存了几亿个"连接的粗细"，答案是根据这些数字现场算出来的。同一个问题问两次，措辞可能都不一样。
（可以现场问两次同一个问题，让他们看差异。）`
  },

  /* 05 */
  {
    type: 'split', lesson: 1, nav: '模型 = 数据 + 结构 + 参数',
    kicker: '概念', title: '所谓的"模型"，其实就三样东西',
    lead: '把这三样讲清楚，后面所有实验你都能自己解释。',
    items: [
      '<b>数据</b>：10 万张标注过"这是猫"的图',
      '<b>结构</b>：设计一张网，规定数字之间怎么连',
      '<b>参数</b>：每根线的"粗细"，靠反复试错调出来',
      '训练完，<b>它没存任何一张猫的照片</b>，只存了规律'
    ],
    html: `<div style="width:100%"><div style="font-size:13px;color:#8b99aa;letter-spacing:.08em;margin-bottom:6px">输入 → 隐藏层 → 输出</div>${netSvg()}</div>`,
    minutes: 4,
    notes: `【类比】用"认猫"举例：你没法给猫下一个精确定义（几条腿？多大？有毛？），但你看过几百只猫之后，就"会认"了。神经网络干的是同一件事，只是它看的是数字。

【关键句】"参数不是知识，是倾向。"——它学到的是"什么样的像素组合更容易是猫"，不是"猫是什么"。

【板书】数据 → 结构 → 参数 → 模型。四个词。`
  },

  /* 05.5 · 互动实验 */
  {
    type: 'lab', lesson: 1, nav: '实验 1：亲手训练',
    kicker: '实验 1 · 你来操作', title: '现在，你自己训练一个',
    lead: '背景颜色 = 它对"这一点是 A 还是 B"的判断。按「开始训练」，看颜色怎么自己长出形状。',
    lab: 'labs/neural-playground.html',
    side: [
      '① 按「开始训练」，看颜色开始动',
      '② 从一片模糊变成蓝橙两片 —— 这就是训练',
      '③ 切「异或」，层数用 1：怎么练都分不开',
      '④ 点「+」加到 2 层：立刻分开',
      '⑤ 噪声拉到 0.30：损失还在降，准确率不涨'
    ],
    minutes: 6,
    notes: `【这是本节课唯一需要学生动手的地方，节奏要慢】

第 1 步（1 分钟）：只按开始，让全班看颜色变化。问："它的判断是怎么变好的？"——答：每次猜错，参数就往反方向调一点。

第 2 步（2 分钟）：切"异或"，层数减到 1 —— 它只有输入和输出，背景里只会出现一条直线，准确率卡在 50% 左右，练多少轮都一样。
点「+」加到 2 层，中间多一排点，线就能拐弯 —— 几秒内分开。
这是全场最有冲击力的一个对比：<b>结构不够，再训练也没用。</b>

第 3 步（2 分钟）：噪声拉到 0.30。损失还在降，但准确率卡在 85% 上下不再涨 —— 画面上那些套红圈的点，位置和答案自相矛盾，它只能去迁就。这就是过拟合，所有做 AI 的人天天在和它打架。

【收尾】"刚才你们调的那几个旋钮——层数、每层几个点、数据噪声——就是全世界所有 AI 工程师每天在调的东西。"`
  },

  /* 06 */
  {
    type: 'section', lesson: 1, nav: '第一件事 · 看见',
    kicker: '第一件事', big: '01', title: '看见',
    subtitle: '它到底是怎么从一堆像素里，认出"这是个人"的？'
  },

  /* 07 */
  {
    type: 'split', lesson: 1, nav: '图片 = 一串数字',
    kicker: '原理 · 30 秒', title: '在它眼里，照片不是照片',
    lead: '屏幕上一个像素 = 三个 0–255 的数字（红、绿、蓝）。一张普通的图，就是几百万个数字排成的方阵。',
    items: [
      '右边这个 8×8 的小图，已经是 <b>192 个数字</b>',
      '一张手机照片大约是 <b>1200 万个数字</b>',
      '神经网络的全部工作，就是<b>在这些数字里找规律</b>',
      '所以它不认识"人"，它认识"某种数字组合"'
    ],
    html: pixelGrid(),
    minutes: 4,
    notes: `【动手】让学生用手机拍一张同桌的照片，然后问："这张照片在电脑里是什么？"——答案是几百万个数字。

【坑】不要说"AI 理解图像"。它不理解，它算。这个区别在讨论 AI 是否"有意识"时非常关键。

【过渡】"那它怎么从几百万个数字里，找出'人'这个规律？接下来看真的。"`
  },

  /* 08 */
  {
    type: 'code', lesson: 1, nav: '实验 1：YOLO 摄像头',
    kicker: '实验 1 · 高潮', title: '三行代码，让它看见整个教室',
    lead: '这是今天最直观的一个演示。机房没装也没关系，看我这台机器就行。',
    small: true,
    code: `<span class="c"># ① 安装（机房课前已经装好，约 1.5GB，含 PyTorch）</span>
pip install ultralytics

<span class="c"># ② 三行代码：加载模型 → 打开摄像头 → 实时画框</span>
<span class="k">from</span> ultralytics <span class="k">import</span> YOLO
model = YOLO(<span class="s">"yolo11n.pt"</span>)          <span class="c"># n = nano，5MB，CPU 也能实时</span>
model.predict(source=<span class="s">0</span>, show=<span class="k">True</span>)   <span class="c"># source=0 表示摄像头；换成图片路径也行</span>

<span class="c"># ③ 更短：一行命令搞定</span>
yolo predict model=yolo11n.pt source=<span class="s">0</span> show=<span class="k">True</span>

<span class="c"># ④ 没有摄像头？用一张照片 / 一整个文件夹 / 一段视频</span>
yolo predict model=yolo11n.pt source=<span class="s">"教室.jpg"</span>
yolo predict model=yolo11n.pt source=<span class="s">"./照片文件夹"</span>`,
    minutes: 9,
    notes: `【演示顺序 —— 按这个节奏，效果最好】
1. 先对着一张静态照片跑，屏幕上出现框（5 秒出结果，很稳）
2. 再切到摄像头，把镜头转向教室 —— 全场会"哇"
3. 故意把一本书举到镜头前，看它标成什么（通常是 book，也可能标成别的东西）

【让学生参与】请一位同学站到镜头前挥手，观察框跟着动。再请他蹲下 / 用手挡脸，看置信度怎么掉。

【技术兜底】
- 首次运行要下载 5MB 权重，如果网络不通，课前把 yolo11n.pt 放到当前目录
- 摄像头被占用（腾讯会议/Zoom）会打不开，课前关掉
- 没有摄像头：直接用图片演示，一样讲得通

【一句话总结】"它不是在看人，它是在算这块区域的数字组合像不像人。"`
  },

  /* 09 */
  {
    type: 'split', lesson: 1, nav: '框 + 置信度',
    kicker: '看懂输出', title: '它给出的不是答案，是"把握"',
    lead: '注意看每个框左上角的数字，比如 person 0.87。这个 0.87 是全场最重要的一个数字。',
    items: [
      '<b>框</b>：它认为物体在哪（四个坐标）',
      '<b>类别</b>：它认为是什么（这个模型认识 80 类）',
      '<b>置信度</b>：它有多确定 —— <b>0.87 就是"我有 87% 的把握"</b>',
      '它从来不说"这是人"，它说的是"这里像人的概率是 0.87"'
    ],
    html: `<div style="width:100%;font:600 14px/1.9 Consolas,monospace;color:#233">
      <div style="border:2px solid #ff5a1f;border-radius:6px;padding:10px 12px;margin-bottom:10px">
        <div style="background:#ff5a1f;color:#fff;display:inline-block;padding:1px 8px;border-radius:4px;font-size:13px">person 0.87</div>
        <div style="height:54px"></div>
      </div>
      <div style="border:2px dashed #9fb3cc;border-radius:6px;padding:10px 12px">
        <div style="background:#9fb3cc;color:#fff;display:inline-block;padding:1px 8px;border-radius:4px;font-size:13px">chair 0.31</div>
        <div style="height:26px"></div>
      </div>
      <div style="margin-top:14px;font:400 13px/1.6 'Microsoft YaHei';color:#8b99aa">
        虚线框 = 置信度低于阈值，被"过滤"掉了
      </div>
    </div>`,
    minutes: 3,
    notes: `【核心】把"概率"这件事讲透。很多学生对 AI 的误解，来自以为它在"给答案"。

【提问】"把阈值从 0.25 调到 0.9，会发生什么？"——框变少了，漏检变多。这就是所有 AI 产品都在调的那个旋钮：<b>宁可漏，还是宁可错</b>。

【联系生活】人脸识别门禁、车牌识别、体检的 AI 读片，本质都是在这个概率上做取舍。`
  },

  /* 10 */
  {
    type: 'split', lesson: 1, nav: '它也会看错',
    kicker: '局限', title: '而且它会错得很自信',
    lead: '这不是"不够聪明"，是它的工作方式决定的。',
    items: [
      '<b>遮挡</b>：只露出半个人，可能认不出',
      '<b>逆光 / 模糊</b>：像素规律变了，它就懵',
      '<b>没见过的类别</b>：训练集里没有的东西，它硬塞进最像的类别',
      '<b>对抗样本</b>：在图上加一层人眼看不见的噪声，能让它 99% 确信"这是鸵鸟"'
    ],
    html: `<div style="display:grid;grid-template-columns:1fr 1fr;gap:10px;width:100%">
      ${[['遮挡', '露一半的自行车'], ['逆光', '背光的人像'], ['小目标', '远处的一只猫'], ['新类别', '没训练过的东西']]
        .map(([t, d]) => `<div style="border:1px solid #e4e8ee;border-radius:10px;padding:12px;text-align:center">
          <div style="font-size:15px;font-weight:800;color:#c0341a">${t}</div>
          <div style="font-size:12px;color:#8b99aa;margin-top:4px">${d}</div>
        </div>`).join('')}
    </div>`,
    minutes: 3,
    notes: `【关键立场】不要让学生觉得"AI 很蠢"，也不要让他们觉得"AI 很神"。要传递的是：<b>它有明确的适用边界，边界外会错，而且错得很自信。</b>

【对抗样本】如果时间够，讲一句就够："给它看一张加了噪点的熊猫，它可能说是长臂猿，而人眼看不出任何区别。"这是安全领域非常真实的问题（比如自动驾驶的路牌）。`
  },

  /* 11 */
  {
    type: 'section', lesson: 1, nav: '第二件事 · 听见',
    kicker: '第二件事', big: '02', title: '听见',
    subtitle: '声音传进电脑，也只是数字 —— 每秒 16000 个。'
  },

  /* 12 */
  {
    type: 'split', lesson: 1, nav: '声音 = 波形 = 数字',
    kicker: '原理 · 30 秒', title: '声音也是数字，只是排列方式不同',
    lead: '麦克风每秒钟量 16000 次空气压力，把它变成一个数字。三秒钟的一句话，就是 48000 个数字。',
    items: [
      '图片是<b>二维</b>的数字方阵，声音是<b>一维</b>的数字序列',
      '同一个神经网络原理，换一种"数字排法"，就能处理声音',
      '语音识别的任务：<b>这串数字，对应哪几个汉字？</b>'
    ],
    html: waveform(),
    minutes: 3,
    notes: `【类比】图片像一张表格，声音像一条长长的收据。神经网络不挑食，喂什么数字都能算。

【过渡】"那我们就现场说一句，看看它能不能认出来。"`
  },

  /* 13 */
  {
    type: 'code', lesson: 1, nav: '实验 2：语音转文字',
    kicker: '实验 2', title: '你说一句，它写一行',
    lead: '课件包里已经带好模型，一条命令就能跑。背后是 whisper.cpp 的 base 模型（142MB），完全离线。',
    small: true,
    code: `<span class="c"># ① 离线演示：先用示例语音，再换成现场录音</span>
python labs\\speech_demo.py
python labs\\speech_demo.py --audio 学生录音.wav

<span class="c"># ② 麦克风实时转写：说完一句、停顿一下，整句落下</span>
python labs\\speech_demo.py --mic
python labs\\speech_demo.py --list-devices      <span class="c"># 多个麦克风时先看编号</span>

<span class="c"># ③ 背后就是 whisper.cpp 的模型，命令被封装好了</span>
<span class="c">#    模型：models\\ggml-base.bin（142MB，离线，CPU 跑）</span>
<span class="c">#    原始命令行长这样（需要自己用 cmake 编译）：</span>
whisper-cli.exe -m models\\ggml-base.bin -f 录音.wav -l zh

<span class="c"># ④ 换更小的模型：快 3 倍、错字更多 —— 正好讲"小模型的代价"</span>
python labs\\speech_demo.py --model models\\ggml-tiny.bin`,
    minutes: 8,
    notes: `【演示设计】让学生轮流说一句话，最好包含方言口音、英文、数字，看它错在哪。错误比正确更有教学价值。

【实时麦克风版】<b>python labs\\speech_demo.py --mic</b> —— 说完一句停顿 0.75 秒，整句就会"落定"成一行；
   说话过程中会看到"已确定｜待定"的分隔，这正是语音识别的真实工作状态。
   教室里人多吵闹就加 <b>--thr 0.008</b> 提高门限；离得远听不清就 <b>--thr 0.005</b>。
   第一次用建议先跑 <b>--simulate models\\samples\\02-课表.wav</b> 彩排，不插麦也能看效果。

【预期现象】
- 普通话清晰 → 几乎全对
- 带口音 → 专有名词容易错
- 数字 / 人名 → 最容易错

【追问】"它为什么把'张三'听成'张山'？"——因为声音上这两个词几乎一样，它只能选更常见的那个。这正好引出下一页：语言模型会"帮忙猜"。`
  },

  /* 14 */
  {
    type: 'split', lesson: 1, nav: '一条完整的 AI 产品链',
    kicker: '串起来', title: '把三件事连起来，就是一个 AI 产品',
    lead: '智能音箱、语音助手、AI 客服 —— 拆开看都是这五步。',
    items: [
      '麦克风收声 → <b>语音识别</b>变成文字',
      '文字送给<b>大模型</b>，它组织出回答',
      '回答再<b>合成语音</b>说出来',
      '中间还可以插入"查天气""开灯"这类<b>工具调用</b>'
    ],
    html: flow([
      { icon: '🎤', name: '麦克风', sub: '声音' },
      { icon: '📝', name: '识别', sub: 'ASR' },
      { icon: '🧠', name: '大模型', sub: 'LLM' },
      { icon: '🔊', name: '合成', sub: 'TTS' },
      { icon: '🔈', name: '音箱', sub: '回答' }
    ]),
    minutes: 2,
    notes: `【价值】这一页是把前面零散实验"收口"的地方。学生常常记住了"YOLO 很酷""语音识别很准"，但没有产品视角。

【提问】"如果中间识别错了一个字，最后回答会怎样？"——错误会级联放大。这是所有 AI 系统工程的真实难点。`
  },

  /* 15 */
  {
    type: 'section', lesson: 1, nav: '第三件事 · 说话',
    kicker: '第三件事', big: '03', title: '说话',
    subtitle: '大模型没有"想"，它在做一道填空题。'
  },

  /* 16 */
  {
    type: 'split', lesson: 1, nav: '它在猜下一个词',
    kicker: '原理 · 1 分钟', title: '它做的唯一一件事：猜下一个词',
    lead: '"我 今天 想 吃 火 ___ " —— 它会算一遍所有候选词的概率，挑一个接上去，然后再猜下一个。',
    items: [
      '一句话被切成若干个 <b>token</b>（可以理解为"词块"）',
      '每猜一个词，都要把前面所有词重新算一遍',
      '所以回答越长越慢，也越容易"跑偏"',
      '你看到的"思考"，其实是<b>几千次概率计算</b>'
    ],
    html: nextToken(),
    minutes: 5,
    notes: `【最好的类比】手机输入法。打"我今天想吃"，输入法会提示"火锅""米饭"。大模型就是把这个能力放大了一万倍。

【加深】"它为什么能写代码、写诗、讲笑话？"——因为这些在它的训练数据里，都是"某种词接某种词"的规律。

【提醒】这一页讲完，学生对"AI 有意识"的幻想会松动很多。可以问："那它算不算理解中文？"——留作开放讨论。`
  },

  /* 17 */
  {
    type: 'table', lesson: 1, nav: '参数量 = 脑容量',
    kicker: '实验 3', title: '同一个问题，两个"脑容量"',
    lead: '同一台电脑，同一个问题，只换模型大小。差别肉眼可见。',
    heads: ['模型', '参数量', '硬盘占用', '你大概会看到'],
    rows: [
      ['<code class="inline">qwen3:0.6b</code>', '6 亿', '约 0.6 GB', '答得短、有时语无伦次、常识薄弱'],
      ['<code class="inline">qwen3:8b</code>', '80 亿', '约 5 GB', '明显通顺，能听懂复杂指令'],
      ['<code class="inline">qwen3:32b</code>+', '320 亿+', '20 GB+', '接近日常商用水平（一般要显卡）']
    ],
    minutes: 5,
    notes: `【现场做法】同一个问题问两个模型：
"用三句话给小学生解释什么是光合作用。"

0.6B 通常答得又短又偏；8B 会分点、会有例子。让学生自己说差别在哪。

【只装了 0.6B 怎么办】同一个模型跑两次：默认（先「思考」）vs 加 <b>/no_think</b>（直接答）。
实测 169 tokens / 0.7 秒 对比 59 tokens / 0.3 秒 —— 正好讲"算力到底花在哪"。

【关键结论】"参数量 ≈ 它脑子里能装多少条规律。"这就是为什么大模型要烧那么多显卡——装得多，算得动。

【现实连接】手机上的 AI 用小模型（快、省电），云端用大模型（聪明、贵）。产品经理每天都在这个天平上做取舍。`
  },

  /* 18 */
  {
    type: 'bullets', lesson: 1, nav: '幻觉：它会编',
    kicker: '最重要的一页', title: '它最危险的地方：一本正经地编',
    lead: '现在让它编一个谎话给你看 —— 这是今天最该记住的一件事。',
    items: [
      '它不"知道"对错，只"觉得"这样接下去最通顺',
      '越具体的细节越容易编：<b>人名、年份、数字、法条、论文标题</b>',
      '被追问时它还会<b>继续圆谎</b>，语气一样自信',
      '这不是 bug，是它的工作原理 —— 所以：<b>重要的事必须核对来源</b>'
    ],
    minutes: 4,
    notes: `【现场演示（提前准备好问题）】
问："请介绍一本 2019 年出版的、研究'中小学 AI 教育'的专著，给出作者和 ISBN。"
大概率会编出一本不存在的书，而且格式完美。

再问："你确定吗？"——它可能会道歉，然后编另一本。

【收尾金句】"它像一个特别博学、特别自信、但偶尔会瞎说的实习生。你可以用他，但你不能全信他。"

【延伸】这也是为什么"AI 生成内容要标注"正在成为规定。`
  },

  /* 19 */
  {
    type: 'cards', lesson: 1, nav: '这些项目都开源',
    kicker: '回到 GitHub', title: '今天用的东西，全部开源、免费',
    lead: '不是哪家大公司的内部系统，是任何人都能下载、修改、商用的项目。',
    cards: [
      { name: 'ollama', star: '189k', tag: 'MIT · Go', desc: '今天断网跑的那个模型，就是它在本地帮你加载的。' },
      { name: 'ultralytics', star: '64k', tag: 'AGPL · Python', desc: '让你三行代码就拥有目标检测的那个库。' },
      { name: 'whisper.cpp', star: '56k', tag: 'MIT · C++', desc: '把语音识别塞进一台没有显卡的电脑。' },
      { name: 'tensorflow/playground', star: '13k', tag: 'Apache-2.0 · TS', desc: '浏览器里拖几下就能训练神经网络的教学神器。' }
    ],
    minutes: 3,
    notes: `【目的】把"AI 离我很远"变成"AI 就在一个网页上，我能下载"。

【动作】现场打开其中一个 GitHub 页面，展示：Star 数、Issues 里有人在提问题、Pull Request 里有人在改代码。让学生看到"这是一个活的社区"。

【提问】"这些项目谁做的？"——有公司（Google、阿里），也有个人（whisper.cpp 是社区维护）。这行不看出身。`
  },

  /* 20 */
  {
    type: 'end', lesson: 1, nav: '课 1 小结 + 作业',
    kicker: '课 1 小结',
    title: '三句话，带走就行',
    items: [
      'AI 是在<b>数字里找规律</b>，不是魔法',
      '它给的是<b>概率</b>，不是真理 —— 0.87 的意思是"我有 87% 的把握"',
      '它会<b>一本正经地编</b>，所以重要的事要核对来源'
    ],
    subtitle: '作业：回家装上 Ollama，问它三个问题，记录下哪一次它在编 —— 下节课带来分享。',
    minutes: 3,
    notes: `【作业设计说明】这个作业的重点不是"用 AI"，而是"抓它的错"。学生一旦养成"找证据"的习惯，收益远超学会几个工具。

【下节预告】"下节课，我们不满足于'用它'。我们要做一个只属于我们班的 AI —— 它知道我们的课表、我们的手册、我们班的规矩。"`
  }

  ];

  window.SLIDES = window.SLIDES.concat(S);
})();
