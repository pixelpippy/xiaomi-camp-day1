# Day1 课程材料包

> 教师课前准备材料。v7 PPT 对应的全部 Demo 素材和参考答案。

## 目录结构

```
materials/day1/
├── s1/           # S1 Demo+练习：三份样例提交包
│   ├── only-code/             # BLOCKED — 只有代码
│   ├── readme-only/           # WARNING — 有README无证据
│   └── full-evidence/         # PASS — 6类文件齐全
├── s2/                         # S2：Bug修复微练习工程
│   ├── task_manager.py          # 含2个预埋Bug的代码
│   ├── test.py                 # 3个测试用例
│   ├── test-record.md          # 不完整版（学生补全）
│   ├── README.md                # 空白模板
│   ├── ai-log.md                # 空白模板
│   └── _teacher/               # 教师参考（不发给学生）
│       ├── reproduction.md     # Bug2复现
│       ├── root-cause.md       # Bug2根因分析
│       └── fix-record.md       # Bug2修复记录
├── rag-assistant/             # S3-S7：RAG项目完整参考（教师用）
├── templates/                 # 贯穿全天：全部模板文件
│   ├── ai-log-template.md
│   ├── spec-template.md
│   ├── design-template.md
│   ├── tasks-template.md
│   ├── test-record-template.md
│   ├── reproduction-template.md
│   ├── root-cause-template.md
│   ├── fix-record-template.md
│   ├── reflection-template.md
│   ├── submission-review-template.md
│   └── README-template.md
├── check-submission.sh        # S1/S8：产物完整性自动检查脚本
├── llm-mock/                  # S6/S7：LLM API Fallback
│   ├── mock_server.py
│   └── README.md
└── README.md                  # 本文件
```

## 各节使用指南

### S1 开营与规则对齐

| 材料 | 路径 | 用法 |
|------|------|------|
| only-code 样例包 | `s1/only-code/` | Demo 1 展示 → 全班判断 → 打 BLOCKED |
| readme-only 样例包 | `s1/readme-only/` | Demo 2 展示 → 全班判断 → 打 WARNING |
| full-evidence 样例包 | `s1/full-evidence/` | Demo 3 展示 → 全班判断 → 打 PASS |
| submission-review 模板 | `s1/submission-review-template.md` | 学生练习输出格式 |
| ai-log 模板 | `templates/ai-log-template.md` | 全班共同写第一条 ai-log |

**关键说明**：三份包的核心代码完全相同（`src/string_utils.py`），差异仅在证据文件完整度。学生评审时聚焦"证据完整性"而非"代码质量"。

### S2 框架微练习 — Bug 修复

| 材料 | 路径 | 用法 |
|------|------|------|
| 有 Bug 的代码 | `s2/task_manager.py` | 分发给学生（含 2 个预埋 Bug） |
| 测试用例 | `s2/test.py` | 分发给学生，用于复现和验证 |
| test-record（不完整版） | `s2/test-record.md` | 分发给学生（仅正常用例，边界/异常留 [补全] 占位） |
| README 模板 | `s2/README.md` | 分发给学生填写 |
| ai-log 模板 | `s2/ai-log.md` | 分发给学生写第 2 条 |
| bug-record 模板 | `templates/bug-record-template.md` | 三合一模板（教师备选） |
| Bug2 参考答案 | `s2/_teacher/reproduction.md` + `root-cause.md` + `fix-record.md` | **教师参考（不发给学生）** |

**关键说明**：
- 本节定位是"S1 框架微练习"——不是独立 Bug 修复方法论课
- 学生收到的 s2/ 是"不完整版"——补全 test-record.md 和 ai-log.md 本身就是练习
- Bug 1（标准版）：`priority` 缺 `int()` 转换 → 修复只需 3 行代码
- Bug 2（挑战版）：`title` 空字符串校验 → 有能力的同学完成
- `_teacher/` 目录内文件是教师参考材料，课堂上不发给学生

### S3 AI Native 角色觉醒

| 材料 | 路径 | 用法 |
|------|------|------|
| course-faq.md | `rag-assistant/data/course-faq.md` | 课前下发给学生，作为 Spec 写作的资料源 |
| spec 模板 | `templates/spec-template.md` | 学生写 spec.md 的格式参考 |
| RAG Spec 参考 | `rag-assistant/docs/spec.md` | 教师参考（非直接发给学生） |

### S4 工具链最小闭环

| 材料 | 路径 | 用法 |
|------|------|------|
| rag-assistant/ 目录结构 | `rag-assistant/` | 教师 Demo 创建目录的参考结果 |
| CLAUDE.md 参考 | `rag-assistant/CLAUDE.md` | Demo 3 写 CLAUDE.md 的参考 |
| README 参考 | `rag-assistant/README.md` | Demo 2 写 README 的参考 |

### S5 Live Coding

| 材料 | 路径 | 用法 |
|------|------|------|
| retrieve.py 空签名 | 见 `rag-assistant/src/retrieve.py` 顶部注释 | Demo 3 定义接口契约 |
| answer.py 空签名 | 见 `rag-assistant/src/answer.py` 顶部注释 | Demo 3 定义接口契约 |
| main.py 骨架 | `rag-assistant/src/main.py` | Demo 4 写最简可运行骨架 |
| tasks 模板 | `templates/tasks-template.md` | 学生练习拆 task |
| RAG Spec + Tasks 参考 | `rag-assistant/docs/spec.md` + `tasks.md` | 教师参考 |

**关键说明**：`retrieve.py` 和 `answer.py` 文件中用注释标注了"S5 空签名版本"和"S7 完整实现版本"，教师可按阶段展示。

### S6 RAG 主链路

| 材料 | 路径 | 用法 |
|------|------|------|
| course-faq.md | `rag-assistant/data/course-faq.md` | Demo 切片/检索/拼接的源数据 |
| design.md 参考 | `rag-assistant/docs/design.md` | 教师参考 |
| design 模板 | `templates/design-template.md` | 学生写 design.md 的格式参考 |
| llm-mock | `llm-mock/` | LLM API 不可用时的 fallback |

### S7 构建 RAG AI 助手

| 材料 | 路径 | 用法 |
|------|------|------|
| course-faq.md | `rag-assistant/data/course-faq.md` | 检索数据源 |
| questions.json | `rag-assistant/tests/questions.json` | 5类测试问题（分发给学生） |
| RAG 完整参考实现 | `rag-assistant/src/retrieve.py` + `answer.py` + `main.py` | **教师参考**（非直接发给学生） |
| test_basic.py | `rag-assistant/tests/test_basic.py` | 学生运行基础测试 |
| llm-mock | `llm-mock/` | API fallback |

**关键说明**：学生的 `retrieve.py` 和 `answer.py` 从 S5 的空签名版本演进为 S7 的完整实现。教师的参考代码展示了目标状态。

### S8 提交、复盘与能力画像

| 材料 | 路径 | 用法 |
|------|------|------|
| check-submission.sh | `check-submission.sh` | 学生运行 `bash check-submission.sh day1-submission/` |
| reflection 模板 | `templates/reflection-template.md` | 填空式模板（直接发给学生） |
| ai-log 模板 | `templates/ai-log-template.md` | 写第 8 条 ai-log |

## 快速验证

```bash
# 1. 验证 RAG 项目可运行
cd rag-assistant
python3 src/main.py "Day1要交什么？"      # 应返回含来源的回答
python3 src/main.py "奖学金？"             # 应返回拒答

# 2. 验证 Bug 工程
cd ../s2
python3 test.py                            # 应暴露 Bug 1 和 Bug 2 的测试失败

# 3. 验证检查脚本
cd ..
bash check-submission.sh s1/full-evidence/   # 应 PASS
bash check-submission.sh s1/only-code/       # 应 BLOCKED

# 4. 启动 LLM Mock（可选）
cd llm-mock
node mock_server.py                     # 启动后测试 curl
```

## 维护说明

- `rag-assistant/` 是教师参考实现，学生版本是 S5 空签名 → S7 补全的渐进过程
- `s2/task_manager.py` 的分发版本是**含 Bug 的原始版本**（注释中的修复代码不应取消注释）
- 模板文件使用 `[填写]` 占位符，可直接分发
- course-faq.md 是 S3/S6/S7 的共用数据源，修改时注意保持 [faq-XX] 编号一致性
