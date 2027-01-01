from pathlib import Path
import re

for locale in ('en', 'zh'):
    source = Path(f'content/tutorials/langchain-basics/{locale}.mdx').read_text()
    blocks = re.findall(r'```python\n(.*?)```', source, re.S)
    assert len(blocks) == 2
    for block in blocks:
        scope = {}
        exec(block, scope)
    run = scope['assistant'].invoke
    assert run({'article': '', 'keyword': 'x'}) == {'summary': '', 'answer': 'Not found'}
    assert run({'article': '甲\n乙', 'keyword': ' '})['answer'] == 'Not found'
    assert run({'article': '甲\n乙\n丙', 'keyword': '丙'})['answer'] == '[3] 丙'
