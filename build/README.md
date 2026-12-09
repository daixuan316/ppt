# build · 课件生成

## 当前版本（44 页 · 深色精修版）

```
build_deck3.py      组装 44 页，默认保存为 AI学生服务台_两次课_44页_深色精修版.pptx
deck3_theme.py      深色视觉系统：背景图、玻璃卡、页眉页脚、进度轨、表格/代码块/组件
deck3_icons.py      链路七段图标（声波/剧本/调用卡/插头/数据库/气泡/盾牌）+ 图标链条
deck3_pages1.py     P01–P22：入口、SKILL、Function Calling、MCP/CLI、边界
deck3_pages2.py     P23–P44：完整链路、故障与验证、交付
make_bg.py          生成 assets/bg-deck.png（深色渐变 + 极淡网格背景）
```

```bat
set PYTHONPATH=E:\project\ppt\.pylib
python build\make_bg.py                 # 只在改背景时需要
python build\build_deck3.py             # → 深色精修版.pptx
powershell -ExecutionPolicy Bypass -File build\render.ps1 ^
    -Pptx AI学生服务台_两次课_44页_深色精修版.pptx -OutDir .tmp\render
powershell -ExecutionPolicy Bypass -File build\export_pdf.ps1 ^
    -Pptx AI学生服务台_两次课_44页_深色精修版.pptx ^
    -Pdf AI学生服务台_两次课_44页_深色精修版.pdf
```

`build_deck3.py` 支持传一个输出路径：`python build\build_deck3.py out.pptx`。

`deck3_theme.py` 直接读 `AI学生服务台-绿色版/config/` 下的
`skills.json / functions.json / mcp.json / cli.json / guard.json / tickets.json`，
改了配置重跑一次，第 7 页的 SKILL 表、第 35 页的工单表会跟着变。

## 视觉语言（讲课时可以这么解释）

- **七段图标**：语音=声波、SKILL=剧本页、Function Calling=调用卡、MCP/CLI=插头与终端、
  事实=数据库、答复=对话气泡、守门=盾牌。整套图标只用一个强调色，形状即含义。
- **三盏灯**：第 30 页画成真的灯（外发光 + 灯芯），亮=绿、灭=红。
- **35 格验收**：第 36 页右侧用一圈“35/35”圆环，代替一串数字。
- **两种通道**：第 18 页左右两张卡（MCP / CLI）共用底部同一组结果字段。

## 旧版脚本（保留作历史，不要再用来生成当前课件）

| 文件 | 用途 |
|---|---|
| `l1.py` / `l2.py` / `main.py` | 最早的 35 页浅色版（两课时） |
| `make_plan.py` / `make_plan2.py` / `make_plan3.py` | 教学方案（docx），不是课件 |
| `v1.py` / `v2.py` / `parts.py` / `parts2.py` / `theme.py` / `theme2.py` | 之后的两版尝试 |
| `make_assets*.py` / `make_pics.py` / `mock_ui.py` | 插图与界面截图素材 |

`_dark_work/` 里的 `darken.py` 是更早“把浅色页统一刷成深色”的一次性脚本，已被现在的深色模板取代。
