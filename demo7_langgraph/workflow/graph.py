from langgraph.graph import (
    StateGraph,
    START,
    END
)

from workflow.state import SearchState

from workflow.nodes import (
    understand_query_node,
    tavily_search_node,
    generate_answer_node
)

def create_graph():
    builder = StateGraph(
        SearchState
    )
    builder.add_node(
        "understand",
        understand_query_node
    )

    builder.add_node(
        "search",
        tavily_search_node
    )

    builder.add_node(
        "answer",
        generate_answer_node
    )

    builder.add_edge(
        START,
        "understand"
    )

    builder.add_edge(
        "understand",
        "search"
    )

    builder.add_edge(
        "search",
        "answer"
    )

    builder.add_edge(
        "answer",
        END
    )
    return builder.compile()