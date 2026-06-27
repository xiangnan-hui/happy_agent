from workflow.graph import create_graph

from langchain_core.messages import HumanMessage

graph = create_graph()

while True:
    query = input(
        "\n请输入问题："
    )

    if query == "quit":
        break

    result = graph.invoke(
        {
            "messages": [
                HumanMessage(
                    content=query
                )
            ]
        }
    )

    print("\n最终答案：")
    print(
        result["final_answer"]
    )