# RAG 课程助手 — 任务拆分（T1-T8，贯穿 S5-S7）

> 每个 Task 约 30 分钟可独立验证，按顺序执行。

---

## T1: 定义接口契约（S5）

**目标**：搭建 retrieve 和 answer 的空函数骨架，main.py 可调用但返回空结果。

**步骤**：
- [ ] 在 `src/retrieve.py` 中定义 `retrieve(question, chunks)` 空函数，返回 `[]`
- [ ] 在 `src/answer.py` 中定义 `answer(question, top_chunks)` 空函数，返回 `{'answer': '', 'sources': []}`
- [ ] 在 `src/main.py` 中加载 `course-faq.md`，调用 retrieve 和 answer

**验证**：
```bash
python3 src/main.py "Day1要交什么？"  # 不报错，返回空回答
```

---

## T2: 实现切片功能（S6）

**目标**：将 `course-faq.md` 按 `## [faq-XX]` 标题切成 10 个 chunk。

**步骤**：
- [ ] 在 `src/main.py` 中实现 `load_faq(path)` 函数
- [ ] 按正则 `\n(?=##\s+\[faq-\d{2}\])` 拆分 markdown
- [ ] 每个 chunk 结构：`{'id': '[faq-XX]', 'text': '完整FAQ内容'}`

**验证**：
```bash
python3 -c "from main import load_faq; chunks = load_faq('../data/course-faq.md'); print(f'切片数量: {len(chunks)}'); print(f'第一个chunk ID: {chunks[0][\"id\"]}')"
# 预期: 切片数量: 10, 第一个chunk ID: [faq-01]
```

---

## T3: 实现分词功能（S6）

**目标**：将中文问题拆分为 token（字符级 + bigram）。

**步骤**：
- [ ] 在 `src/retrieve.py` 中实现 `tokenize(text)` 函数
- [ ] 中文：按字符拆分 + 相邻两字组合（bigram）
- [ ] 英文：按空格拆分
- [ ] 去重后返回 token 列表

**验证**：
```bash
python3 -c "from retrieve import tokenize; print(tokenize('Day1要交什么？'))"
# 预期: ['D', 'a', 'y', '1', '要', '交', '什', '么', '？', 'Da', 'ay', 'y1', '1要', '要交', '交什', '什么', '么？']
```

---

## T4: 实现评分功能（S6）

**目标**：计算用户问题与每个 chunk 的匹配分数。

**步骤**：
- [ ] 在 `src/retrieve.py` 中实现 `score_chunk(question_tokens, chunk_text)` 函数
- [ ] 评分公式：`score = sum(count(token, chunk_text) for token in question_tokens)`
- [ ] 返回分数值

**验证**：
```bash
python3 -c "
from retrieve import tokenize, score_chunk
chunks_text = '[faq-02] 6类证据文件：spec.md、design.md...'
tokens = tokenize('证据文件')
print(f'分数: {score_chunk(tokens, chunks_text)}')
"
# 预期: 分数 > 0
```

---

## T5: 实现检索主函数（S6-S7）

**目标**：完成 retrieve 函数，返回 Top3 相关 chunk。

**步骤**：
- [ ] 在 `src/retrieve.py` 中实现 `retrieve(question, chunks)` 完整逻辑
- [ ] 遍历所有 chunk，计算分数
- [ ] 按分数降序排序
- [ ] 过滤分数 < 2.0 的 chunk
- [ ] 返回前 3 个 chunk

**验证**：
```bash
python3 -c "
from main import load_faq
from retrieve import retrieve
chunks = load_faq('../data/course-faq.md')
top = retrieve('Day1要交什么？', chunks)
print(f'返回 {len(top)} 个chunk')
for c in top:
    print(f'  {c[\"id\"]}')
"
# 预期: 返回 1-3 个chunk，包含 [faq-02]
```

---

## T6: 实现 Prompt 拼接（S7）

**目标**：将检索结果和问题拼接成 LLM 可理解的 Prompt。

**步骤**：
- [ ] 在 `src/answer.py` 中实现 `build_prompt(question, top_chunks)` 函数
- [ ] Prompt 结构：系统指令 + 参考资料 + 用户问题 + 回答要求
- [ ] 参考资料按 `[faq-XX]` 格式排列

**验证**：
```bash
python3 -c "
from answer import build_prompt
top_chunks = [{'id': '[faq-02]', 'text': '6类证据文件...'}]
prompt = build_prompt('Day1要交什么？', top_chunks)
print(prompt[:200])
"
# 预期: 包含 '参考资料' 和 '用户问题'
```

---

## T7: 实现 LLM 调用与拒答（S7）

**目标**：完成 answer 函数，支持 LLM 调用和拒答分支。

**步骤**：
- [ ] 在 `src/answer.py` 中实现 `call_llm(prompt)` 函数
- [ ] 检查 `LLM_API_KEY` 环境变量，有则调用 API，无则使用本地 fallback
- [ ] 实现 `extract_sources(answer_text)` 提取来源编号
- [ ] 实现拒答分支：`top_chunks` 为空时返回拒答提示

**验证**：
```bash
# 测试正常回答
python3 src/main.py "Day1要交什么？"
# 预期: 返回包含 [faq-02] 的回答

# 测试拒答
python3 src/main.py "今天天气怎么样？"
# 预期: 返回"资料中没有找到依据"
```

---

## T8: 测试与文档（S7）

**目标**：完善测试用例和 README，确保助教可独立复现。

**步骤**：
- [ ] 创建 `tests/questions.json`（5 类测试问题）
- [ ] 运行 `python3 tests/test_basic.py`，确保全部通过
- [ ] 完善 `docs/test-record.md`，记录测试结果
- [ ] 完善 `README.md`，包含安装/运行/测试命令

**验证**：
```bash
# 运行测试
python3 tests/test_basic.py

# 检查 README 可复现性
cat README.md | grep -E "(python3|pip|test)"
# 预期: 包含运行和测试命令
```

---

## 依赖关系

```
T1 → T2 → T3 → T4 → T5 → T6 → T7 → T8
```

| Task | 阶段 | 核心产出 |
|------|------|---------|
| T1 | S5 | 接口骨架 |
| T2 | S6 | 切片功能 |
| T3 | S6 | 分词功能 |
| T4 | S6 | 评分功能 |
| T5 | S6-S7 | 检索主函数 |
| T6 | S7 | Prompt 拼接 |
| T7 | S7 | LLM 调用 + 拒答 |
| T8 | S7 | 测试 + 文档 |
