# answer.py — RAG 回答生成模块
#
# S4 空签名版本（学生从这里开始）：
#   def answer(question, top_chunks): return {'answer': '', 'sources': []}
#
# S7 完整实现版本（以下代码）：

"""
基于检索到的 chunk 生成回答

接口契约（S4 定义，S6 按此设计，S7 实现）：
  answer(question: str, top_chunks: list[dict]) -> dict

实现策略：
  1. 如果 top_chunks 为空 → 拒答
  2. 拼接 Prompt：系统指令 + Context（Top3 chunk）+ 用户问题
  3. 调用 LLM（或本地 mock）生成回答
  4. 提取来源编号
  5. 返回 {"answer": str, "sources": list[str]}
"""

import os
import sys
import re
import json
import urllib.request
import urllib.error


def build_prompt(system_prompt, context, question):
    """构建发送给 LLM 的 Prompt"""
    return '\n'.join([
        system_prompt,
        '',
        '--- 以下是参考资料 ---',
        context,
        '--- 参考资料结束 ---',
        '',
        f'用户问题：{question}',
        '',
        '请基于以上参考资料回答。要求：',
        '1. 只使用参考资料中的信息，不要编造',
        '2. 如果参考资料中没有相关信息，明确回复"资料中没有找到依据"',
        '3. 回答末尾注明来源编号，格式：来源: [faq-XX]',
    ])


def refuse_answer():
    """生成拒答回复"""
    return {
        'answer': '资料中没有找到依据。本助手仅能回答 Day1 AI Native 训练营相关问题。',
        'sources': [],
    }


def call_llm(prompt, top_chunks):
    """调用 LLM 生成回答

    优先使用环境变量 LLM_API_KEY 调用真实 API。
    如果 LLM_API_KEY 未设置，使用本地关键词匹配模式。
    """
    # 尝试使用真实 LLM API
    api_key = os.environ.get('LLM_API_KEY', '')
    if api_key:
        try:
            api_base = os.environ.get('LLM_API_BASE', 'https://api.openai.com/v1')
            model = os.environ.get('LLM_MODEL', 'gpt-4o-mini')

            data = json.dumps({
                'model': model,
                'messages': [{'role': 'user', 'content': prompt}],
                'temperature': 0.1,
            }).encode('utf-8')

            req = urllib.request.Request(
                f'{api_base}/chat/completions',
                data=data,
                headers={
                    'Content-Type': 'application/json',
                    'Authorization': f'Bearer {api_key}',
                },
            )

            with urllib.request.urlopen(req) as resp:
                result = json.loads(resp.read().decode('utf-8'))
                answer_text = result['choices'][0]['message']['content'].strip()

                # 提取来源编号
                sources = list(set(re.findall(r'\[faq-\d{2}\]', answer_text)))
                return {'answer': answer_text, 'sources': sources}

        except Exception as err:
            print(f'LLM API 调用失败，切换到本地模式: {err}', file=sys.stderr)


    # === 本地 fallback：基于关键词的简单回答生成 ===
    # 这不调用真实 LLM，而是基于检索结果拼装回答
    sources = [c['id'] for c in top_chunks]
    combined_text = '\n\n'.join(c['text'] for c in top_chunks)

    # 提取每个 FAQ 的核心描述（第一个段落）
    excerpts = []
    for c in top_chunks:
        first_para = c['text'].split('\n\n')[0] if '\n\n' in c['text'] else c['text']
        title = re.sub(r'^##\s*\[faq-\d{2}\]\s*', '', first_para)
        excerpts.append(f'**{title}**')

    answer = '\n'.join([
        '基于课程资料，相关 FAQ 条目如下：',
        '',
    ] + [f'{i+1}. {e}' for i, e in enumerate(excerpts)] + [
        '',
        f'详细内容请参阅：{combined_text[:500]}...',
        '',
        f'来源: {", ".join(sources)}',
    ])

    return {'answer': answer, 'sources': sources}


def answer(question, top_chunks):
    """生成回答（主入口）

    Args:
        question: 用户问题
        top_chunks: 检索到的相关 chunk

    Returns:
        dict: {"answer": str, "sources": list[str]}
    """
    # 空输入处理
    if not question or question.strip() == '':
        return {'answer': '请输入您的问题。', 'sources': []}

    # 拒答分支：没有检索到相关内容
    if not top_chunks:
        return refuse_answer()

    system_prompt = '你是 Day1 AI Native 训练营的课程助手。你只基于提供的课程 FAQ 资料回答问题。如果资料中没有相关信息，必须明确拒答。'
    context = '\n\n---\n\n'.join(f'[{c["id"]}]\n{c["text"]}' for c in top_chunks)
    prompt = build_prompt(system_prompt, context, question)

    return call_llm(prompt, top_chunks)
