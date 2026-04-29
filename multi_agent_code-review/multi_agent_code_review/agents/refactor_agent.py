from agents.base_agent import BaseAgent
from utils.llm import call_llm

class RefactorAgent(BaseAgent):
    def run(self, code):
        prompt = f"""
请对以下代码进行重构：
要求：
- 提高可读性
- 优化结构
- 保持功能一致

只返回代码：

{code}
"""
        return call_llm(prompt)
