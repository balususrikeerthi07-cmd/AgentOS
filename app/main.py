
from app.graph import graph


def main():
    task = input("Enter your task: ")

    result = graph.invoke({
        "task": task,
        "plan": "",
        "analysis": "",
        "result": ""
    })

    print("\n--- AgentOS Result ---")
    print(result["result"])


if __name__ == "__main__":
    main()
