import os
import zipfile

base_path = "multi_agent_code_review"
os.makedirs(base_path + "/agents", exist_ok=True)
os.makedirs(base_path + "/core", exist_ok=True)
os.makedirs(base_path + "/utils", exist_ok=True)

files = {
    "agents/base_agent.py": """class BaseAgent:
    def __init__(self, name):
        self.name = name

    def run(self, input_data):
        raise NotImplementedError
""",
    "utils/llm.py": """import os
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def call_llm(prompt):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.3
    )
    return response.choices[0].message.content
""",
    "agents/analyzer_agent.py": """from agents.base_agent import BaseAgent
from utils.llm import call_llm

class AnalyzerAgent(BaseAgent):
    def run(self, code):
        prompt = f\"\"\"
你是代码审查专家，请分析以下代码问题：
- 代码坏味道
- 性能问题
- 安全隐患

代码：
{code}
\"\"\"
        return call_llm(prompt)
""",
    "agents/refactor_agent.py": """from agents.base_agent import BaseAgent
from utils.llm import call_llm

class RefactorAgent(BaseAgent):
    def run(self, code):
        prompt = f\"\"\"
请对以下代码进行重构：
要求：
- 提高可读性
- 优化结构
- 保持功能一致

只返回代码：

{code}
\"\"\"
        return call_llm(prompt)
""",
    "agents/review_agent.py": """from agents.base_agent import BaseAgent
from utils.llm import call_llm

class ReviewAgent(BaseAgent):
    def run(self, code):
        prompt = f\"\"\"
你是严格的代码评审员，请给出评分（0-100）并说明理由：

代码：
{code}

输出格式：
Score: xx
Reason: xxx
\"\"\"
        return call_llm(prompt)
""",
    "agents/judge_agent.py": """from agents.base_agent import BaseAgent
from utils.llm import call_llm

class JudgeAgent(BaseAgent):
    def run(self, reviews):
        prompt = f\"\"\"
以下是多个评审结果，请综合判断最终评分：

{reviews}

输出：
Final Score: xx
Conclusion: xxx
\"\"\"
        return call_llm(prompt)
""",
    "core/orchestrator.py": """from agents.analyzer_agent import AnalyzerAgent
from agents.refactor_agent import RefactorAgent
from agents.review_agent import ReviewAgent
from agents.judge_agent import JudgeAgent

class Orchestrator:
    def __init__(self):
        self.analyzer = AnalyzerAgent("Analyzer")
        self.refactor = RefactorAgent("Refactor")
        self.reviewer1 = ReviewAgent("Reviewer1")
        self.reviewer2 = ReviewAgent("Reviewer2")
        self.judge = JudgeAgent("Judge")

    def run(self, code):
        print("=== 原始代码分析 ===")
        analysis = self.analyzer.run(code)
        print(analysis)

        print("\\n=== 代码重构 ===")
        new_code = self.refactor.run(code)
        print(new_code)

        print("\\n=== 多 Agent 评审 ===")
        review1 = self.reviewer1.run(new_code)
        review2 = self.reviewer2.run(new_code)

        print("Reviewer1:", review1)
        print("Reviewer2:", review2)

        print("\\n=== 仲裁结果 ===")
        final = self.judge.run(review1 + "\\n" + review2)
        print(final)

        return {
            "analysis": analysis,
            "refactored_code": new_code,
            "final_review": final
        }
""",
    "main.py": """from core.orchestrator import Orchestrator

if __name__ == "__main__":
    code = \"\"\"
def add(a,b):
    return a+b

def calc():
    result = add(1,2)
    print(result)
\"\"\"

    orchestrator = Orchestrator()
    orchestrator.run(code)
""",
    "requirements.txt": "openai\n"
}

# 写入文件
for path, content in files.items():
    full_path = os.path.join(base_path, path)
    os.makedirs(os.path.dirname(full_path), exist_ok=True)
    with open(full_path, "w", encoding="utf-8") as f:
        f.write(content)

# 打包 zip
zip_path = "multi_agent_code_review.zip"
with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
    for root, dirs, file_list in os.walk(base_path):
        for file in file_list:
            full_file_path = os.path.join(root, file)
            arcname = os.path.relpath(full_file_path, base_path)
            zipf.write(full_file_path, arcname)

print("✅ 项目已生成：multi_agent_code_review.zip")