# retrieve_zwz.py — RAG 检索模块（完整实现 + 手动测试）
#
# 包含三个核心函数：
#   1. tokenize()   — 字符 + bigram 分词，去重
#   2. score_chunk() — token 命中计数
#   3. retrieve()   — sort + filter + Top3
#
# 手动测试：python3 src/retrieve_zwz.py

import re
import os

SCORE_THRESHOLD = 2.0


# ==========================================
# 1. tokenize() — 字符 + bigram 分词，去重
# ==========================================
def tokenize(text):
    """
    简单中文分词：字符级 + bigram（双字组合），去重返回

    Args:
        text: 输入文本（中文或英文）

    Returns:
        list[str]: 去重后的 token 列表

    示例：
        tokenize("证据文件") → ['证', '据', '文', '件', '证据', '据文', '文件']
    """
    # 去除标点，转小写
    cleaned = re.sub(
        r'[，。！？、；：""''（）【】《》\n\r,.!?;:\'"()\[\]{}]',
        ' ', text.lower()
    ).strip()

    # 单字列表
    chars = list(cleaned.replace(' ', ''))
    tokens = list(chars)

    # 生成 bigram（相邻两字组合）
    for i in range(len(chars) - 1):
        tokens.append(chars[i] + chars[i + 1])

    # 去重返回
    return list(set(tokens))


# ==========================================
# 2. score_chunk() — token 命中计数
# ==========================================
def score_chunk(question_tokens, chunk_text):
    """
    计算单个 chunk 的命中分数

    评分公式：score = sum(count(token, chunk_text) for token in question_tokens)

    Args:
        question_tokens: 问题的分词结果
        chunk_text: chunk 文本内容

    Returns:
        float: 命中分数（越高越相关）

    示例：
        score_chunk(['证据', '文件'], '6类证据文件：spec.md') → 2
    """
    score = 0
    for token in question_tokens:
        # 统计 token 在 chunk 中出现的次数（忽略大小写）
        count = chunk_text.lower().count(token.lower())
        score += count
    return score


# ==========================================
# 3. retrieve() — sort + filter + Top3
# ==========================================
def retrieve(question, chunks):
    """
    检索最相关的 chunk

    流程：
        1. tokenize(question) → question_tokens
        2. 遍历所有 chunk，计算 score_chunk
        3. 按 score 降序排序
        4. 过滤 score < SCORE_THRESHOLD 的 chunk
        5. 返回 Top3

    Args:
        question: 用户问题
        chunks: 所有 chunk [{"id": str, "text": str}, ...]

    Returns:
        list[dict]: Top3 相关 chunk（每个含 id 和 text）

    示例：
        retrieve('Day1要交什么？', chunks) → [{'id': '[faq-02]', 'text': '...'}]
    """
    if not question or question.strip() == '':
        return []

    # 1. 分词
    question_tokens = tokenize(question)

    # 2. 计算每个 chunk 的得分
    scored = []
    for chunk in chunks:
        s = score_chunk(question_tokens, chunk['text'])
        scored.append({'id': chunk['id'], 'text': chunk['text'], 'score': s})

    # 3. 按得分降序排序
    scored.sort(key=lambda c: c['score'], reverse=True)

    # 4. 过滤低于阈值的 chunk
    above_threshold = [c for c in scored if c['score'] >= SCORE_THRESHOLD]

    # 5. 返回 Top3（去掉 score 字段）
    return [{'id': c['id'], 'text': c['text']} for c in above_threshold[:3]]


# ==========================================
# 辅助函数：加载 FAQ 切片
# ==========================================
def load_faq(path):
    """加载 course-faq.md 并切片"""
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()

    # 按 ## [faq-XX] 标题切片
    parts = re.split(r'\n(?=##\s+\[faq-\d{2}\])', content)
    chunks = []
    for part in parts:
        # 提取 faq-XX 作为 id
        match = re.search(r'\[faq-(\d{2})\]', part)
        if match:
            chunks.append({
                'id': f'[faq-{match.group(1)}]',
                'text': part.strip()
            })
    return chunks


# ==========================================
# 手动测试
# ==========================================
if __name__ == '__main__':
    print('=' * 60)
    print('RAG 检索模块 — 手动测试')
    print('=' * 60)

    # 1. 测试 tokenize()
    print('\n--- 测试 1: tokenize() ---')
    test_texts = [
        'Day1要交什么？',
        '什么是RAG？',
        '证据文件',
        'How are you?'
    ]
    for text in test_texts:
        tokens = tokenize(text)
        print(f'  输入: "{text}"')
        print(f'  输出: {tokens}')
        print()

    # 2. 测试 score_chunk()
    print('--- 测试 2: score_chunk() ---')
    chunk_text = '[faq-02] 6类证据文件分别是：spec.md、design.md、ai-log.md、test-record.md、README.md、reflection.md'
    test_tokens_list = [
        ['证据', '文件'],
        ['rag'],
        ['奖学金'],
        ['spec', 'md']
    ]
    for tokens in test_tokens_list:
        s = score_chunk(tokens, chunk_text)
        print(f'  tokens: {tokens}')
        print(f'  chunk: "{chunk_text[:50]}..."')
        print(f'  score: {s}')
        print()

    # 3. 测试 retrieve()
    print('--- 测试 3: retrieve() ---')

    # 加载 FAQ
    faq_path = os.path.join(os.path.dirname(__file__), '..', 'data', 'course-faq.md')
    if os.path.exists(faq_path):
        chunks = load_faq(faq_path)
        print(f'  加载 {len(chunks)} 个 FAQ chunk')

        # 测试问题
        test_questions = [
            'Day1要交什么？',
            '什么是RAG？',
            '6类证据文件是什么？',
            '今天天气怎么样？',  # 应该拒答
        ]

        for q in test_questions:
            print(f'\n  问题: "{q}"')
            top_chunks = retrieve(q, chunks)
            if top_chunks:
                for c in top_chunks:
                    print(f'    → {c["id"]}: {c["text"][:60]}...')
            else:
                print(f'    → 拒答: 资料中没有找到依据')
    else:
        print(f'  警告: 未找到 {faq_path}，跳过 retrieve 测试')

    print('\n' + '=' * 60)
    print('测试完成')
    print('=' * 60)
