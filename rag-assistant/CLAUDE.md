# CLAUDE.md — RAG 课程助手

## 项目目标

构建一个基于 course-faq.md 的 CLI RAG 问答助手。用户输入 Day1 训练营相关问题，系统检索相关 FAQ 条目，拼接 Prompt，调用 LLM 生成带来源引用的回答。

## 技术栈

- Python（无外部依赖）
- CLI 工具（非 Web 应用）

## 目录结构

```
rag-assistant/
├── src/
│   ├── main.py          # CLI 入口：加载FAQ、调用retrieve和answer、输出结果
│   ├── retrieve.py      # 检索模块：关键词分词→命中计数→排序→Top3（阈值2.0）
│   └── answer.py        # 回答生成：Prompt拼接→LLM调用/本地fallback→来源提取
├── data/
│   └── course-faq.md    # 知识库，10条FAQ，按[faq-XX]编号，##分隔
├── docs/
│   ├── spec.md          # 功能规格
│   ├── tasks.md         # 任务拆分
│   ├── design.md        # RAG数据流设计
│   └── test-record.md   # 测试记录
└── tests/
    ├── test_basic.py    # 基础测试
    └── questions.json   # 五类测试问题
```

## 接口契约

```
retrieve(question: str, chunks: list[dict]) → list[dict]
answer(question: str, top_chunks: list[dict]) → dict
```

## 约束

1. CLI 工具，不支持 Web UI
2. 不引入数据库或外部存储
3. 仅基于 course-faq.md 回答问题
4. 资料外问题必须拒答，不能编造
5. 回答必须注明来源 [faq-XX]
