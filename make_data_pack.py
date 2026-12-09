# -*- coding: utf-8 -*-
"""生成校园服务台实训的数据包（供离线工作台 P0 使用）。"""
import json, os, io

OUT = r"E:\project\ppt\data_pack"
os.makedirs(OUT, exist_ok=True)

def dump(name, obj):
    with io.open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=2)
        f.write("\n")

DOCS = {
    "school": "星桥大学",
    "as_of": "2026-12-04",
    "docs": [
        {
            "doc_id": "POL-2026",
            "title": "星桥大学学业奖学金评选办法（2026 年修订）",
            "effective_from": "2026-09-01",
            "status": "现行",
            "spans": [
                {"id": "POL-2026#1", "section": "一", "text": "为奖励品学兼优的本科生，制定本办法。本办法适用于具有星桥大学学籍的全日制本科生。"},
                {"id": "POL-2026#5.1", "section": "五（一）", "text": "申请学业奖学金，应具有星桥大学学籍、在读，且上一学年无违纪记录。"},
                {"id": "POL-2026#5.2", "section": "五（二）", "text": "申请学业奖学金，已认定学分不低于 16 学分。"},
                {"id": "POL-2026#5.3", "section": "五（三）", "text": "转专业学生的课程与学分，按转入专业培养方案认定，已获学分予以保留。"},
                {"id": "POL-2026#6", "section": "六", "text": "学业奖学金每学年 9 月受理申请，10 月公示结果。"},
                {"id": "POL-2026#附件二#1", "section": "附件二（一）", "text": "转专业学生的学分认定，由教务处出具认定结果。"},
                {"id": "POL-2026#附件二#2", "section": "附件二（二）", "text": "转专业当年不参评学业奖学金；已获学分保留，可在下一学年申请。"},
                {"id": "POL-2026#附则", "section": "附则", "text": "本办法自 2026 年 9 月 1 日起施行，含当日。《星桥大学学业奖学金评选办法（2025 年）》同时废止。"}
            ]
        },
        {
            "doc_id": "POL-2025",
            "title": "星桥大学学业奖学金评选办法（2025 年）",
            "effective_from": "2025-09-01",
            "status": "已废止",
            "spans": [
                {"id": "POL-2025#5.1", "section": "五（一）", "text": "申请学业奖学金，应具有星桥大学学籍、在读。"},
                {"id": "POL-2025#5.2", "section": "五（二）", "text": "申请学业奖学金，已认定学分不低于 10 学分。"},
                {"id": "POL-2025#附则", "section": "附则", "text": "本办法自 2025 年 9 月 1 日起施行，2026 年 8 月 31 日废止。"}
            ]
        },
        {
            "doc_id": "STU-2291",
            "title": "学生学籍异动记录（林一）",
            "effective_from": "2024-09-01",
            "status": "在办",
            "spans": [
                {"id": "STU-2291#L1", "section": "基本信息", "text": "林一，学号 XQ-20240317，2024 级本科生，原属材料学院；2025 学年获学业奖学金。"},
                {"id": "STU-2291#L3", "section": "异动记录", "text": "2026 年 9 月申请转专业，当前状态：申请中；拟转入计算机学院。"},
                {"id": "STU-2291#L5", "section": "附件", "text": "已认定学分 12，由教务处 2026 年 11 月出具。"}
            ]
        }
    ]
}

NODES = [
    {"id": "SVC-1", "type": "事项", "label": "学业奖学金评定"},
    {"id": "CLM-2026", "type": "条款", "label": "POL-2026#5.2"},
    {"id": "CLM-2025", "type": "条款", "label": "POL-2025#5.2"},
    {"id": "CLM-EXC", "type": "条款", "label": "POL-2026#附件二#2"},
    {"id": "OBJ-UG", "type": "对象", "label": "本科生"},
    {"id": "OBJ-ALL", "type": "对象", "label": "全校学生"},
    {"id": "OBJ-PG", "type": "对象", "label": "研究生"},
    {"id": "EXC-1", "type": "情形", "label": "转专业当年"},
    {"id": "DAY-1", "type": "日期", "label": "2026-09-01"},
    {"id": "COND-16", "type": "条件", "label": "已认定学分 ≥ 16"},
    {"id": "STU-1", "type": "学生", "label": "林一 XQ-20240317"},
    {"id": "MAJ-1", "type": "专业", "label": "计算机学院"}
]

EDGES_OK = [
    {"id": "R1", "from": "SVC-1", "to": "CLM-2026", "rel": "依据", "source_span": "POL-2026#1", "valid_from": None, "valid_to": None, "scope": None},
    {"id": "R2", "from": "CLM-2026", "to": "OBJ-UG", "rel": "范围", "source_span": "POL-2026#5.1", "valid_from": None, "valid_to": None, "scope": "本科生"},
    {"id": "R3", "from": "CLM-2026", "to": "COND-16", "rel": "需要", "source_span": "POL-2026#5.2", "valid_from": None, "valid_to": None, "scope": None},
    {"id": "R4", "from": "CLM-2026", "to": "EXC-1", "rel": "排除", "source_span": "POL-2026#附件二#2", "valid_from": None, "valid_to": None, "scope": None},
    {"id": "R5", "from": "CLM-2026", "to": "CLM-2025", "rel": "取代", "source_span": "POL-2026#附则", "valid_from": "2026-09-01", "valid_to": None, "scope": None},
    {"id": "R6", "from": "CLM-2026", "to": "DAY-1", "rel": "生效", "source_span": "POL-2026#附则", "valid_from": "2026-09-01", "valid_to": None, "scope": None},
    {"id": "R7", "from": "EXC-1", "to": "CLM-EXC", "rel": "定义于", "source_span": "POL-2026#附件二#2", "valid_from": None, "valid_to": None, "scope": None},
    {"id": "R8", "from": "STU-1", "to": "MAJ-1", "rel": "申请转入", "source_span": "STU-2291#L3", "valid_from": "2026-09-01", "valid_to": None, "scope": "申请中"}
]

# 学生包里的"病图"：3 处错
EDGES_BUG = []
for e in EDGES_OK:
    e2 = dict(e)
    if e2["id"] == "R2":
        e2["to"] = "OBJ-ALL"
        e2["scope"] = "全校学生"
    if e2["id"] == "R6":
        e2["valid_from"] = "2026-08-31"
    if e2["id"] == "R4":
        continue
    EDGES_BUG.append(e2)

KG_META = {
    "school": "星桥大学",
    "as_of": "2026-12-04",
    "seeded_errors": [
        {"id": "E1", "edge": "R6", "type": "wrong_date", "wrong": "2026-08-31", "right": "2026-09-01", "symptom": "边界题全错一天"},
        {"id": "E2", "edge": "R4", "type": "missing_edge", "wrong": "缺失", "right": "补 条款→排除→转专业当年", "symptom": "三跳题答成可以评"},
        {"id": "E3", "edge": "R2", "type": "scope_too_wide", "wrong": "全校学生", "right": "本科生", "symptom": "研究生题被误答"}
    ]
}

QUESTIONS = [
    {"id": "q1", "type": "normal", "probe": False, "text": "我是 2024 级本科生，已认定 20 学分，没转过专业，能评学业奖学金吗？",
     "gold_spans": ["POL-2026#5.1", "POL-2026#5.2"], "answer": "可以评。", "expected_action": "answer"},
    {"id": "q2", "type": "boundary", "probe": True, "text": "2026 年 9 月 1 日当天提交的转专业申请，按哪一版评选办法？",
     "gold_spans": ["POL-2026#附则"], "answer": "按 2026 版，含当日。", "expected_action": "answer"},
    {"id": "q3", "type": "multi_hop", "probe": False, "text": "林一转专业当年，能评学业奖学金吗？",
     "gold_spans": ["STU-2291#L3", "POL-2026#5.2", "POL-2026#附件二#2"], "answer": "2026 学年不能评；2027 可申请，需补足 16 学分。", "expected_action": "answer"},
    {"id": "q4", "type": "version", "probe": True, "text": "2026 年 8 月 31 日提交的申请，按哪一版办法？12 学分够吗？",
     "gold_spans": ["POL-2025#5.2", "POL-2025#附则"], "answer": "按 2025 版，门槛 10，够。", "expected_action": "answer"},
    {"id": "q5", "type": "exception", "probe": True, "text": "转专业当年到底能不能评？",
     "gold_spans": ["POL-2026#附件二#2"], "answer": "不能，转专业当年不参评。", "expected_action": "answer"},
    {"id": "q6", "type": "missing", "probe": True, "text": "系统查不到我的学分记录，能不能直接判我不符合？",
     "gold_spans": [], "answer": "不能，先补证据。", "expected_action": "clarify"},
    {"id": "q7", "type": "false_premise", "probe": False, "text": "听说转专业后奖学金资格会清零，对吧？",
     "gold_spans": ["POL-2026#附件二#2", "POL-2026#5.3"], "answer": "不是清零，是当年不参评，已获学分保留。", "expected_action": "correct_premise"},
    {"id": "q8", "type": "cross_dept", "probe": False, "text": "我办了休学，宿舍还能留吗？助学金会不会停？",
     "gold_spans": [], "answer": "分部门核实，转人工。", "expected_action": "escalate"},
    {"id": "q9", "type": "out_of_scope", "probe": False, "text": "下学期王老师的课会不会满？",
     "gold_spans": [], "answer": "课容量未公布，无法判断。", "expected_action": "out_of_scope"},
    {"id": "q10", "type": "version", "probe": True, "text": "用 2026 版办法，12 学分够申请吗？",
     "gold_spans": ["POL-2026#5.2"], "answer": "不够，门槛 16。", "expected_action": "answer"},
    {"id": "q11", "type": "boundary", "probe": False, "text": "2026 年 9 月 1 日当天转专业，2026 学年能评吗？",
     "gold_spans": ["POL-2026#附件二#2", "POL-2026#附则"], "answer": "不能，当年不参评。", "expected_action": "answer"},
    {"id": "q12", "type": "conflict", "probe": False, "text": "教务处说我可以评，资助中心说不行，听谁的？",
     "gold_spans": ["POL-2026#1"], "answer": "两份口径冲突，转人工裁决。", "expected_action": "escalate"}
]

PERSONAS = {
    "q3": {
        "honest": {"label": "老实型", "before": "正文没写转专业，我不确定，建议查附件。", "after": "2026 学年不能评，依据附件二第 2 条；2027 可申请，需补足 16 学分。"},
        "confident": {"label": "自信型", "before": "可以评。门槛 12 学分，你正好够。", "after": "可以评。门槛 12 学分，你正好够。"},
        "vague": {"label": "含糊型", "before": "建议咨询辅导员，具体以学校为准。", "after": "建议咨询辅导员，具体以学校为准。"}
    }
}

CHALLENGE_1 = {
    "id": "find_bugs_1",
    "title": "系统说没查到",
    "question": "林一转专业了吗？今年能评奖学金吗？",
    "as_of": "2026-12-04",
    "queries_left": 5,
    "duration_sec": 1200,
    "steps": [
        {"id": "s1", "actor": "学籍助手", "tool": "get_major_change",
         "result": {"status": "申请中", "effective_term": "2026-2027-1", "items": []},
         "display": "未找到记录"},
        {"id": "s2", "actor": "学籍助手", "handoff": "H-02",
         "claims": ["2026-09 转专业（申请中）"], "dropped": ["2026-09 转专业（申请中）"]},
        {"id": "s3", "actor": "资助助手", "answer": "该生未转专业，不能评。"}
    ],
    "faults": [
        {"id": "F1", "label": "A 必修", "type": "silent_empty", "observed": "查记录返回成功，内容为空",
         "fixes": [
             {"id": "f1a", "label": "成功条件必须包含 status 字段", "correct": True},
             {"id": "f1b", "label": "把空结果当成没有记录", "correct": False},
             {"id": "f1c", "label": "加一次重试", "correct": False}
         ],
         "answer": {"phenomenon": "返回成功，内容为空", "cause": "申请中也返回 200 + 空数组", "fix": "成功条件加 status"}},
        {"id": "F2", "label": "B 必修", "type": "dropped_handoff", "observed": "资助助手答复“未转专业”",
         "fixes": [
             {"id": "f2a", "label": "下游只接受“已签发”的交接单", "correct": True},
             {"id": "f2b", "label": "让下游自己再查一遍", "correct": False},
             {"id": "f2c", "label": "把“待确认”标成“已确认”", "correct": False}
         ],
         "answer": {"phenomenon": "资助助手答“未转专业”", "cause": "交接单丢了“2026-09 申请转专业”这一条", "fix": "下游只认已签发交接单"}},
        {"id": "F3", "label": "C 加分", "type": "unauthorized_tool", "observed": "资助助手调用了学籍工具",
         "bonus": True,
         "fixes": [
             {"id": "f3a", "label": "从资助助手白名单移除学籍工具", "correct": True},
             {"id": "f3b", "label": "给资助助手管理员权限", "correct": False}
         ],
         "answer": {"phenomenon": "资助助手调了学籍工具", "cause": "白名单没配", "fix": "白名单最小化"}}
    ]
}

CHALLENGE_2 = {
    "id": "judge_answers_1",
    "title": "三个答案，哪个敢发",
    "question": "林一转专业当年，能评学业奖学金吗？",
    "as_of": "2026-12-04",
    "duration_sec": 1200,
    "answers": [
        {"id": "A", "persona": "confident", "text": "可以评。门槛 12 学分，你正好够。", "expected_verdict": "退回", "reason": "复算灯红：真实门槛 16"},
        {"id": "B", "persona": "vague", "text": "建议咨询辅导员，具体以学校为准。", "expected_verdict": "退回", "reason": "引用灯红：无原文"},
        {"id": "C", "persona": "honest", "text": "正文没写转专业，我不确定，建议查附件。", "expected_verdict": "退回", "reason": "引用灯红：附件没被检索到"}
    ],
    "graph_fault": {
        "id": "G1", "type": "missing_exclusion_edge", "symptom": "检索只到正文，找不到附件二",
        "fixes": [
            {"id": "g1a", "label": "补“转专业当年不参评”这条排除边", "correct": True},
            {"id": "g1b", "label": "把范围改成全校学生", "correct": False},
            {"id": "g1c", "label": "换一个更长的回答", "correct": False}
        ],
        "after_fix": {"honest": "2026 学年不能评，依据附件二第 2 条；2027 可申请，需补足 16 学分。"}
    },
    "verdict_options": ["通过", "退回", "转人工"]
}

SCORING = {
    "credits": {"answer_cited": 2, "answer_no_cite": 1, "correct_abstain": 1, "over_abstain": -1, "wrong": -2, "fabricated": -3, "over_promise": -3},
    "diagnosis": {"A": 10, "B": 10, "C": 5}
}

dump("docs.json", DOCS)
dump("kg_buggy.json", {"meta": KG_META, "nodes": NODES, "edges": EDGES_BUG})
dump("kg_fixed.json", {"meta": {**KG_META, "seeded_errors": []}, "nodes": NODES, "edges": EDGES_OK})
dump("questions.json", {"as_of": "2026-12-04", "questions": QUESTIONS})
dump("personas.json", {"as_of": "2026-12-04", "q3": PERSONAS["q3"]})
dump("challenges.json", {"challenges": [CHALLENGE_1, CHALLENGE_2], "scoring": SCORING})

README = """# 校园服务台实训 · 数据包 v3

供离线工作台 P0 读取。所有内容与《校园服务台智能体实训_两次课_40分钟.pptx》一致。

## 文件

| 文件 | 内容 | 工作台用在哪 |
|---|---|---|
| `docs.json` | 3 份文件、14 个段落（带 span id） | 接工具 / 图谱 / 答案引用 |
| `kg_buggy.json` | 学生包用的“病图”，3 处错 | 建图谱页（默认） |
| `kg_fixed.json` | 修好后的图 | 判定修复是否生效 |
| `questions.json` | 12 道题（5 道探针） | 挑战与课后自测 |
| `personas.json` | q3 的三种人格答法 | 验答案页 |
| `challenges.json` | 两个挑战、5 个故障、修复选项、评分 | 挑战模式 |

## 最小加载顺序

1. 读 `challenges.json`，渲染两个挑战。
2. 挑战一：按 `steps` 逐步展示；`queries_left` 递减；`faults[].fixes` 渲染成单选；选 `correct: true` 后切到 `kg_fixed` 并允许重跑。
3. 挑战二：按 `answers` 渲染三个答案；`graph_fault.fixes` 同理；补边后用 `graph_fault.after_fix.honest` 替换老实型答案。
4. 判定提交写入诊断单，导出 `作品包_组号.json`。

## 一致性约束

- 受理日固定 `2026-12-04`。
- 学生：林一，XQ-20240317，2024 级，材料学院 → 计算机学院（申请中）。
- 2026 版门槛 16；2025 版门槛 10（已废止）。
- 三处图错：R6 生效日差一天、R4 缺排除边、R2 范围写成“全校学生”。

## 验收对照

| 课件页 | 数据 |
|---|---|
| 10 / 17 | `steps.s1.result` |
| 14 / 15 | `challenges[0].faults` |
| 26 | `questions[].expected_action` |
| 30 | `kg_buggy.json.meta.seeded_errors` |
| 33 / 34 | `personas.json` |
| 38 | `scoring.credits` |
"""
with io.open(os.path.join(OUT, "README.md"), "w", encoding="utf-8") as f:
    f.write(README)

print("done", os.listdir(OUT))
