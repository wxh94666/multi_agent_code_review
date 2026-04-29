from agents.base_agent import BaseAgent
from utils.llm import call_llm

class ReviewAgent(BaseAgent):
    def run(self, code):
        prompt = f"""
你是严格的代码评审员，请给出评分（0-100）并说明理由：

代码：
{code}

输出格式：
Score: xx
Reason: xxx
"""
        return call_llm(prompt)
