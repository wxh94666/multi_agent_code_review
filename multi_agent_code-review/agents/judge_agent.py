from agents.base_agent import BaseAgent
from utils.llm import call_llm

class JudgeAgent(BaseAgent):
    def run(self, reviews):
        prompt = f"""
以下是多个评审结果，请综合判断最终评分：

{reviews}

输出：
Final Score: xx
Conclusion: xxx
"""
        return call_llm(prompt)
