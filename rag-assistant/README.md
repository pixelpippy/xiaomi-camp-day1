# RAG 课程助手

基于 course-faq.md 的 CLI RAG 问答助手。
输入 Day1 训练营相关问题，返回基于 FAQ 资料的回答和来源引用。

## 安装

```bash
# 无需 pip install，无外部依赖
# 需要 Python >= 3.8
```

## 运行

```bash
# 单次问答
python3 src/main.py "Day1要交什么？"

# 交互模式
python3 src/main.py
```

## 测试

```bash
# 基础测试（文件存在、模块加载、接口契约）
python3 tests/test_basic.py

# 完整测试（10 个测试问题）
python3 tests/test_full.py

# 手动测试检索模块
python3 src/retrieve_zwz.py
```

## 项目结构

```
rag-assistant/
├── src/
│   ├── main.py          # CLI 入口：加载FAQ、调用retrieve和answer
│   ├── retrieve.py      # 检索模块：关键词分词→命中计数→排序→Top3
│   ├── retrieve_zwz.py  # 检索模块（完整实现 + 手动测试）
│   └── answer.py        # 回答生成：Prompt拼接→LLM调用/本地fallback
├── data/
│   └── course-faq.md    # 知识库（10条FAQ，按[faq-XX]编号）
├── docs/
│   ├── spec.md          # 功能规格（目标、非目标、验收标准）
│   ├── design.md        # RAG数据流设计（含Mermaid流程图）
│   ├── tasks.md         # 任务拆分（S4完成）
│   ├── tasks2.md        # 任务拆分（T1-T8，贯穿S5-S7）
│   ├── test-record.md   # 测试记录（10个测试用例）
│   └── reflection.md    # 复盘：认知变化、困难、改进方向
├── tests/
│   ├── test_basic.py    # 基础测试（9个检查项）
│   ├── test_full.py     # 完整测试（10个测试问题）
│   └── questions.json   # 5类测试问题
└── README.md
```

## 接口契约

```python
# 检索模块
retrieve(question: str, chunks: list[dict]) -> list[dict]
# 返回 Top3 相关 chunk，每个含 id 和 text

# 回答模块
answer(question: str, top_chunks: list[dict]) -> dict
# 返回 {"answer": str, "sources": list[str]}
```

## 检索策略

- **分词**：字符级 + bigram（双字组合），去重
- **评分**：token 在 chunk 中的命中次数累加
- **阈值**：分数 ≥ 2.0 才保留
- **返回**：Top3 相关 chunk

## 环境变量

| 变量 | 说明 | 默认值 |
|------|------|--------|
| `LLM_API_KEY` | LLM API 密钥 | 空（使用本地 fallback） |
| `LLM_API_BASE` | LLM API 地址 | `https://api.openai.com/v1` |
| `LLM_MODEL` | 模型名称 | `gpt-4o-mini` |

## 约束

- CLI 工具，无 Web UI
- 仅回答 course-faq.md 范围内的 Day1 课程问题
- 资料外问题明确拒答
- 无外部依赖，纯 Python 实现
