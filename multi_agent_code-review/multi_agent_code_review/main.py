from core.orchestrator import Orchestrator

if __name__ == "__main__":
    code = """
def add(a,b):
    return a+b

def calc():
    result = add(1,2)
    print(result)
"""

    orchestrator = Orchestrator()
    orchestrator.run(code)
