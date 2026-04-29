from agents.base_agent import BaseAgent
from utils.llm import call_llm

class AnalyzerAgent(BaseAgent):
    def run(self, code):
        prompt = f"""
你是代码审查专家，请分析以下代码问题：
- 代码坏味道
- 性能问题
- 安全隐患

代码：
{code}
"""
        return call_llm(prompt)
