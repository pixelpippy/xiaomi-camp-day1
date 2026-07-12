# test_full.py — 完整测试脚本
# 使用 questions.json 中的问题进行真实测试

import sys
import os
import json

# 添加项目根目录到 path
base_dir = os.path.join(os.path.dirname(__file__), '..')
sys.path.insert(0, base_dir)

from src.main import load_chunks
from src.retrieve import retrieve
from src.answer import answer


def main():
    # 加载 FAQ
    faq_path = os.path.join(base_dir, 'data', 'course-faq.md')
    chunks = load_chunks(faq_path)
    print(f'加载 {len(chunks)} 个 FAQ chunk\n')

    # 加载测试问题
    with open(os.path.join(base_dir, 'tests', 'questions.json'), 'r', encoding='utf-8') as f:
        questions = json.load(f)

    # 运行测试
    results = []
    for i, q in enumerate(questions):
        question = q['question']
        expected_type = q['expected_type']
        expected_source = q.get('expected_source')
        
        print(f'--- 测试 {i+1}: {question} ---')
        
        # 检索
        top_chunks = retrieve(question, chunks)
        
        # 生成回答
        result = answer(question, top_chunks)
        
        answer_text = result['answer']
        sources = result['sources']
        print(f'  回答: {answer_text[:100]}...')
        print(f'  来源: {sources}')
        
        # 验证
        passed = True
        if expected_type == 'refuse':
            if '资料中没有找到依据' not in answer_text:
                passed = False
                print(f'  ❌ 应该拒答')
        elif expected_type == 'answer_with_source':
            if expected_source and expected_source not in str(sources):
                passed = False
                print(f'  ❌ 来源不匹配: 期望 {expected_source}')
        
        results.append({
            'question': question,
            'expected_type': expected_type,
            'actual_answer': answer_text,
            'sources': sources,
            'passed': passed
        })
        
        status = '✅' if passed else '❌'
        print(f'  {status} {"通过" if passed else "失败"}')
        print()

    # 统计
    passed_count = sum(1 for r in results if r['passed'])
    print('=' * 40)
    print(f'测试结果: {passed_count}/{len(results)} 通过')
    print('=' * 40)
    
    return results


if __name__ == '__main__':
    results = main()
    sys.exit(0 if all(r['passed'] for r in results) else 1)
