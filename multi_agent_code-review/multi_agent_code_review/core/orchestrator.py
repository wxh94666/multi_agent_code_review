from agents.analyzer_agent import AnalyzerAgent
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

        print("\n=== 代码重构 ===")
        new_code = self.refactor.run(code)
        print(new_code)

        print("\n=== 多 Agent 评审 ===")
        review1 = self.reviewer1.run(new_code)
        review2 = self.reviewer2.run(new_code)

        print("Reviewer1:", review1)
        print("Reviewer2:", review2)

        print("\n=== 仲裁结果 ===")
        final = self.judge.run(review1 + "\n" + review2)
        print(final)

        return {
            "analysis": analysis,
            "refactored_code": new_code,
            "final_review": final
        }
