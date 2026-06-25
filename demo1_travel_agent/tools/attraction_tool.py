# tools/attraction_tool.py
from dotenv import load_dotenv
import os

load_dotenv()
from tavily import TavilyClient


def get_attraction(city: str, weather: str) -> str:
    """
    根据城市和天气获取景点推荐
    """

    api_key = os.getenv("TAVILY_API_KEY")

    if not api_key:
        return "错误：未配置 TAVILY_API_KEY"

    tavily = TavilyClient(api_key=api_key)

    query = f"{city} 在 {weather} 天气下值得去的旅游景点推荐"

    try:
        response = tavily.search(
            query=query,
            search_depth="basic",
            include_answer=True
        )

        if response.get("answer"):
            return response["answer"]

        results = response.get("results", [])

        if not results:
            return "抱歉，没有找到相关景点推荐。"

        formatted_results = [
            f"- {item['title']}: {item['content']}"
            for item in results
        ]

        return "\n".join(formatted_results)

    except Exception as e:
        return f"Tavily 查询失败：{e}"