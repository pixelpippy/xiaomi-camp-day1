# RAG 课程助手 — 数据流设计

## 1. RAG 数据流总览

```mermaid
flowchart TD
    A["用户输入问题"] --> B["main.py"]
    B --> C["load_faq: 加载 course-faq.md"]
    C --> D["split_faq: 按 faq-XX 标题切片"]
    D --> E["retrieve: 检索相关片段"]
    E --> F{"top_chunks 是否为空?"}
    F -->|是| G["返回拒答: 资料中没有找到依据"]
    F -->|否| H["answer: 生成回答"]
    H --> I["call_llm: 调用 LLM API"]
    I --> J["extract_sources: 提取来源编号"]
    J --> K["返回回答 + 来源"]
    B --> L{"无参数?"}
    L -->|是| M["交互模式: 循环输入"]
    L -->|否| N["单次问答"]
    M --> A
    N --> A
```

## 2. 接口定义

### 2.1 retrieve — 检索模块

```python
def retrieve(question: str, chunks: list[dict]) -> list[dict]:
    """
    根据用户问题检索最相关的 FAQ 片段

    Args:
        question: 用户输入的问题
        chunks: FAQ 切片列表，每个 chunk 为 {'id': str, 'text': str}

    Returns:
        top_chunks: 按相关性排序的 Top3 片段（得分 ≥ 阈值）
    """
```

**处理流程：**

```mermaid
flowchart LR
    A["question"] --> B["tokenize: 分词"]
    B --> C["question_tokens"]
    C --> D["for each chunk"]
    D --> E["score_chunk: 计算命中分数"]
    E --> F["sort_by_score: 按分数降序"]
    F --> G["filter_threshold: 过滤 score >= 2.0"]
    G --> H["return top_chunks[:3]"]
```

**分词策略：**
- 中文：按字符 + bigram（相邻两字组合）
- 英文：按空格分词
- 去重后返回 token 列表

**评分公式：**
```
score = sum(count(token, chunk.text) for token in question_tokens)
```

### 2.2 answer — 回答生成模块

```python
def answer(question: str, top_chunks: list[dict]) -> dict:
    """
    基于检索结果生成回答

    Args:
        question: 用户输入的问题
        top_chunks: retrieve 返回的相关片段

    Returns:
        dict: {'answer': str, 'sources': list[str]}
            - answer: LLM 生成的回答文本
            - sources: 引用的来源编号列表，如 ['faq-02', 'faq-05']
    """
```

**处理流程：**

```mermaid
flowchart LR
    A["question + top_chunks"] --> B["build_prompt: 拼接 Prompt"]
    B --> C["call_llm: 调用 LLM"]
    C --> D["extract_sources: 正则提取 faq-XX"]
    D --> E["return answer + sources"]
```

**Prompt 模板：**
```
你是 Day1 AI Native 训练营的课程助手。你只基于提供的课程 FAQ 资料回答问题。

--- 以下是参考资料 ---
{top_chunks 的内容，按 [faq-XX] 格式排列}
--- 参考资料结束 ---

用户问题：{question}

请基于以上参考资料回答。要求：
1. 只使用参考资料中的信息，不要编造
2. 如果参考资料中没有相关信息，明确回复"资料中没有找到依据"
3. 回答末尾注明来源编号，格式：来源: [faq-XX]
```

### 2.3 main — 入口模块

```python
def main():
    """
    CLI 入口：解析参数，加载数据，调用 retrieve 和 answer

    用法：
        python3 src/main.py "问题"      # 单次问答
        python3 src/main.py             # 交互模式
    """
```

## 3. 切片策略

| 项目 | 说明 |
|------|------|
| 切片单位 | 每个 `## [faq-XX]` 标题段 |
| chunk 结构 | `{'id': '[faq-XX]', 'text': '完整FAQ内容'}` |
| 切片方法 | 正则 `\n(?=##\s+\[faq-\d{2}\])` 拆分 |
| chunk 数量 | 10 个（与 FAQ 条数一致） |

## 4. 拒答规则

**触发条件（满足任一）：**
- `len(top_chunks) == 0` — 没有 chunk 得分 ≥ 阈值
- 最高得分 < `SCORE_THRESHOLD`（2.0）

**拒答响应：**
> 资料中没有找到依据。本助手仅能回答 Day1 AI Native 训练营相关问题。

## 5. 模块依赖关系

```mermaid
graph TD
    main["main.py"] --> retrieve["retrieve.py"]
    main --> answer["answer.py"]
    answer --> llm["call_llm: LLM API / 本地 fallback"]
    retrieve -.-> chunks["chunks: FAQ 切片数据"]
    answer -.-> top_chunks["top_chunks: 检索结果"]
```

## 6. 接口适配方案

| 接口 | S4 空签名 | S6 设计 | S7 实现 |
|------|----------|---------|---------|
| `retrieve(question, chunks)` | `return []` | 检索 Top3 相关 chunk | 关键词分词 + 命中计数 |
| `answer(question, top_chunks)` | `return {'answer':'','sources':[]}` | Prompt 拼接 + LLM 调用 | 完整 RAG 回答生成 |
