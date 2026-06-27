from typing import TypedDict
from typing import Annotated

from langgraph.graph.message import add_messages


class SearchState(TypedDict):

    messages: Annotated[list, add_messages]

    user_query: str

    search_query: str

    search_results: str

    final_answer: str

    step: str

    city:str