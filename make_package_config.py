# -*- coding: utf-8 -*-
"""生成 AI 学生服务台的“底层数据”配置（tools / kg / spans / model）。

v3.0 起，流程与契约配置（skills / functions / mcp / cli / guard / tickets）
以 AI学生服务台-绿色版/config 下的文件为准，不再由脚本生成 —— 它们是教学材料，
要能直接打开、看懂、改一行。

制度原文（rag/docs）默认不再覆盖：库里已经有 38 份，本脚本只会写老的三份，
跑一次就会把新库盖回去。确实要重写老的三份时，加 --with-legacy-docs。
"""
import json, os, io, sys
from pathlib import Path

ROOT = Path(r"E:\project\ppt\AI学生服务台-绿色版")
CFG = ROOT / "config"
DOCS = ROOT / "rag" / "docs"
CFG.mkdir(parents=True, exist_ok=True)
DOCS.mkdir(parents=True, exist_ok=True)


def dump(path, obj):
    with io.open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=2)
        f.write("\n")


SPANS = {
    "STU-2291#L1": "林一，学号 XQ-20240317，2024 级本科生，原属材料学院；2025 学年获学业奖学金。",
    "STU-2291#L3": "2026 年 9 月申请转专业，当前状态：申请中；拟转入计算机学院。",
    "STU-2291#L5": "已认定学分 12，由教务处 2026 年 11 月出具。",
    "POL-2026#1": "本办法适用于具有星桥大学学籍的全日制本科生。",
    "POL-2026#5.1": "申请学业奖学金，应具有星桥大学学籍、在读，且上一学年无违纪记录。",
    "POL-2026#5.2": "申请学业奖学金，已认定学分不低于 16 学分。",
    "POL-2026#5.3": "转专业学生的课程与学分，按转入专业培养方案认定，已获学分予以保留。",
    "POL-2026#附件二#2": "转专业当年不参评学业奖学金；已获学分保留，可在下一学年申请。",
    "POL-2026#附则": "本办法自 2026 年 9 月 1 日起施行，含当日；2025 年办法同时废止。",
    "POL-2025#5.2": "申请学业奖学金，已认定学分不低于 10 学分。",
    "POL-2025#附则": "本办法自 2025 年 9 月 1 日起施行，2026 年 8 月 31 日废止。",
}
dump(CFG / "spans.json", SPANS)

TOOLS = {
    "students": {
        "XQ-20240317": {"name": "林一", "grade": "2024", "college": "材料学院",
                        "status": "在读", "award_2025": True}
    },
    "major_changes": {
        "XQ-20240317": {"status": "申请中", "effective_term": "2026-2027-1",
                        "from": "材料学院", "to": "计算机学院", "items": []}
    },
    "credits": {
        "XQ-20240317": {"total": 12, "detail": [{"term": "2024-2025", "credits": 10},
                                                {"term": "2026-2027", "credits": 2}]}
    },
    "policies": {
        "POL-2026": {"title": "学业奖学金评选办法（2026 年修订）", "effective_from": "2026-09-01",
                     "threshold": 16, "exception": "转专业当年不参评", "status": "现行"},
        "POL-2025": {"title": "学业奖学金评选办法（2025 年）", "effective_from": "2025-09-01",
                     "threshold": 10, "exception": None, "status": "已废止"}
    }
}
dump(CFG / "tools.json", TOOLS)

KG = {
    "nodes": [
        {"id": "SVC-1", "type": "事项", "label": "学业奖学金评定"},
        {"id": "CLM-2026", "type": "条款", "label": "POL-2026#5.2"},
        {"id": "CLM-2025", "type": "条款", "label": "POL-2025#5.2"},
        {"id": "CLM-EXC", "type": "条款", "label": "POL-2026#附件二#2"},
        {"id": "OBJ-UG", "type": "对象", "label": "本科生"},
        {"id": "OBJ-ALL", "type": "对象", "label": "全校学生"},
        {"id": "EXC-1", "type": "情形", "label": "转专业当年"},
        {"id": "DAY-1", "type": "日期", "label": "2026-09-01"},
        {"id": "COND-16", "type": "条件", "label": "已认定学分 ≥ 16"},
        {"id": "STU-1", "type": "学生", "label": "林一 XQ-20240317"}
    ],
    "edges": [
        {"id": "R1", "from": "SVC-1", "to": "CLM-2026", "rel": "依据", "source": "POL-2026#1"},
        {"id": "R2", "from": "CLM-2026", "to": "OBJ-UG", "rel": "范围", "source": "POL-2026#5.1"},
        {"id": "R3", "from": "CLM-2026", "to": "COND-16", "rel": "需要", "source": "POL-2026#5.2"},
        {"id": "R4", "from": "CLM-2026", "to": "EXC-1", "rel": "排除", "source": "POL-2026#附件二#2"},
        {"id": "R5", "from": "CLM-2026", "to": "CLM-2025", "rel": "取代", "source": "POL-2026#附则"},
        {"id": "R6", "from": "CLM-2026", "to": "DAY-1", "rel": "生效", "source": "POL-2026#附则"},
        {"id": "R7", "from": "EXC-1", "to": "CLM-EXC", "rel": "定义于", "source": "POL-2026#附件二#2"}
    ],
    "errors": [
        {"id": "E1", "edge": "R6", "wrong": "2026-08-31", "right": "2026-09-01"},
        {"id": "E2", "edge": "R4", "wrong": "缺失", "right": "补排除边"},
        {"id": "E3", "edge": "R2", "wrong": "全校学生", "right": "本科生"}
    ]
}
dump(CFG / "kg.json", KG)

GUARD = {
    "require_citation": True,
    "forbidden_phrases": ["一定可以", "保证", "百分百", "包过"],
    "numeric_check": {"credits_total": 12, "threshold": 16},
    "verdicts": ["通过", "退回", "转人工"]
}
dump(CFG / "guard.json", GUARD)

MODEL = {"model": "qwen3:0.6b", "temperature": 0, "top_k": 3, "min_score": 0.38}
dump(CFG / "model.json", MODEL)

# 旧版的 agents.json（四个岗位）已被 skills.json / mcp.json 取代：
#   - 谁定流程   → config/skills.json
#   - 谁有权限   → config/mcp.json 的 scopes、config/cli.json 的白名单
# 留一个空壳只会让人以为还有两套配置，这里直接不生成。

doc1 = """# 学籍异动记录（林一）

## 基本信息
林一，学号 XQ-20240317，2024 级本科生，原属材料学院；2025 学年获学业奖学金。

## 异动记录
2026 年 9 月申请转专业，当前状态：申请中；拟转入计算机学院。

## 学分认定
已认定学分 12，由教务处 2026 年 11 月出具。
"""
doc2 = """# 星桥大学学业奖学金评选办法（2026 年修订）

## 总则
为奖励品学兼优的本科生，制定本办法。本办法适用于具有星桥大学学籍的全日制本科生。

## 申请条件
申请学业奖学金，应具有星桥大学学籍、在读，且上一学年无违纪记录。
申请学业奖学金，已认定学分不低于 16 学分。
转专业学生的课程与学分，按转入专业培养方案认定，已获学分予以保留。

## 评定时间
学业奖学金每学年 9 月受理申请，10 月公示结果。

## 附件二
转专业学生的学分认定，由教务处出具认定结果。
转专业当年不参评学业奖学金；已获学分保留，可在下一学年申请。

## 附则
本办法自 2026 年 9 月 1 日起施行，含当日。《星桥大学学业奖学金评选办法（2025 年）》同时废止。
"""
doc3 = """# 星桥大学学业奖学金评选办法（2025 年）

## 申请条件
申请学业奖学金，应具有星桥大学学籍、在读。
申请学业奖学金，已认定学分不低于 10 学分。

## 附则
本办法自 2025 年 9 月 1 日起施行，2026 年 8 月 31 日废止。
"""
if "--with-legacy-docs" in sys.argv:
    (ROOT / "rag" / "docs" / "01-学籍异动.md").write_text(doc1, encoding="utf-8")
    (ROOT / "rag" / "docs" / "02-评选办法2026.md").write_text(doc2, encoding="utf-8")
    (ROOT / "rag" / "docs" / "03-评选办法2025.md").write_text(doc3, encoding="utf-8")
    print("legacy docs written (rag/docs 现在是老的三份 + 新库的混合，记得重建索引)")

print("config written: tools / kg / spans / model")
