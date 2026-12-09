# build_v4 · 深色精修版（44 页）

在原 44 页深色版基础上做的一轮视觉精修，**内容、页序、讲稿备注保持不变**。

## 文件

```
build_deck3.py      组装 44 页，输出到项目根目录
deck3_theme.py      视觉系统：底图、页眉页脚、章节页、卡片、表格、代码块
deck3_pages1.py     P01–P22
deck3_pages2.py     P23–P44
deck3_icons.py      链路七段的线性图标
make_bg.py          生成全册共用的环境底图 assets/bg-deck.png
make_sheets.py      把导出的 PDF 拼成 2×3 联系表，便于整册校对
```

## 重新生成

```bat
set PYTHONPATH=E:\project\ppt\.pylib
python build_v4\build_deck3.py

powershell -ExecutionPolicy Bypass -File build_v4\export_pdf.ps1 ^
    -Pptx AI学生服务台_两次课_44页_深色精修版_v4.pptx ^
    -Pdf  AI学生服务台_两次课_44页_深色精修版_v4.pdf
```

底图改了参数后先跑 `python build_v4\make_bg.py` 再重新生成。

## 这一版改了什么

- **底图**：深蓝渐变 + 极淡点阵 + 右上青、左下黄绿两处柔光；44 页共用一张图。
- **页眉页脚**：左侧短荧光段 + 细线；页脚改为七段时间轴，当前段高亮；页码统一为 `03 / 44`。
- **章节页**：超大数字水印、右侧本节目录、底部六节课进度轨。
- **封面/尾页**：标题重点词荧光强调、菱形标记、数据 chip 改为实心；尾页四句边界不再压住右侧链路。
- **卡片/表格**：卡片顶部细高光；表格表头加荧光小段、斑马纹降透明度。
- **图标**：P01、P03、P05、P18、P22、P42 接入统一线性图标；P18 由三列表格改为 MCP/CLI 双卡 + 统一结果字段。
- **可读性**：提高次要文字亮度，P41 目录代码 7.6→8.0 pt，P36 记分牌重排并放大判据。

原始 `AI学生服务台_两次课_44页_深色版.pptx` 未覆盖，可随时对照。
