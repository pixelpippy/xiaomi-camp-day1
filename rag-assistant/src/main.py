# main.py — RAG CLI 助手入口
#
# S4 骨架版本（学生从这里开始）：
#   print('RAG Assistant Ready')
#   # hardcode 回答一个问题
#
# S7 完整实现版本（以下代码）：

import sys
import os

# 添加 src 目录到 path，支持从项目根目录运行
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from src.retrieve import retrieve
from src.answer import answer


# ============================================================
# 1. 加载和切片 course-faq.md
# ============================================================

def load_chunks(file_path):
    """加载 FAQ 文件并按 ## [faq-XX] 切片

    Args:
        file_path: course-faq.md 路径

    Returns:
        list[dict]: [{"id": "[faq-XX]", "text": "..."}, ...]
    """
    import re

    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # 按 ## [faq-XX] 标题切分
    sections = re.split(r'\n(?=##\s+\[faq-\d{2}\])', content)
    chunks = []

    for section in sections:
        m = re.search(r'\[faq-\d{2}\]', section)
        if m:
            chunks.append({
                'id': m.group(0),
                'text': section.strip(),
            })

    return chunks


# ============================================================
# 2. 主流程
# ============================================================

def process_question(question, chunks):
    print(f"问题: {question}")
    print('-' * 40)

    # Step 1: 检索
    top_chunks = retrieve(question, chunks)
    print(f"检索结果: {len(top_chunks)} 个相关 chunk")
    if top_chunks:
        for c in top_chunks:
            print(f"  {c['id']}: 得分相关")
    else:
        print('  (无相关结果，将拒答)')

    # Step 2: 生成回答
    result = answer(question, top_chunks)

    # Step 3: 输出结果
    print('-' * 40)
    print(f"回答:\n{result['answer']}")
    if result['sources']:
        print(f"\n来源: {', '.join(result['sources'])}")
    print('-' * 40)


def main():
    faq_path = os.path.join(os.path.dirname(__file__), '..', 'data', 'course-faq.md')

    # 检查 FAQ 文件是否存在
    if not os.path.exists(faq_path):
        print(f"错误：找不到 FAQ 文件 {faq_path}", file=sys.stderr)
        print('请确保 data/course-faq.md 存在', file=sys.stderr)
        sys.exit(1)

    # 加载并切片
    chunks = load_chunks(faq_path)
    print(f"已加载 {len(chunks)} 条 FAQ\n")

    # 获取用户问题
    question = sys.argv[1] if len(sys.argv) > 1 else None
    if not question:
        print('用法: python3 src/main.py "你的问题"')
        print('示例: python3 src/main.py "Day1要交什么？"')
        print('')
        print('交互模式启动中...（输入 exit 退出）')

        # 简单交互模式
        try:
            while True:
                q = input('\n> ')
                if q.lower() in ('exit', 'quit'):
                    print('再见！')
                    break
                process_question(q, chunks)
        except (EOFError, KeyboardInterrupt):
            print('\n再见！')
        return

    process_question(question, chunks)


if __name__ == '__main__':
    main()
