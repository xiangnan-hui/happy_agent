from config.llm_client import HelloAgentsLLM
from agent.react_agent import ReActAgent
from agent.tool_executor import ToolExecutor

from tools.search_tool import search

tool_executor = ToolExecutor()

tool_executor.registerTool(
    "Search",
    "网页搜索工具",
    search
)

llm = HelloAgentsLLM()

agent = ReActAgent(
    llm_client=llm,
    tool_executor=tool_executor
)

agent.run(
    "华为最新手机型号及主要卖点"
)