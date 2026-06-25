from config.llm_client import HelloAgentsLLM
from agent.tool_executor import ToolExecutor
from prompts.react_prompt import REACT_PROMPT_TEMPLATE
import re


class ReActAgent:

    def __init__(
            self,
            llm_client: HelloAgentsLLM,
            tool_executor: ToolExecutor,
            max_steps: int = 5
    ):
        self.llm_client = llm_client
        self.tool_executor = tool_executor
        self.max_steps = max_steps
        self.history = []

    def run(self, question: str):
        """
        运行ReAct智能体来回答一个问题。
        """
        self.history = []
        current_step = 0

        while current_step < self.max_steps:
            current_step += 1

            print(f"--- 第 {current_step} 步 ---")

            # 1. 构造 Prompt
            tools_desc = self.tool_executor.getAvailableTools()
            history_str = "\n".join(self.history)

            prompt = REACT_PROMPT_TEMPLATE.format(
                tools=tools_desc,
                question=question,
                history=history_str
            )

            # 2. 调用 LLM
            messages = [
                {
                    "role": "user",
                    "content": prompt
                }
            ]

            response_text = self.llm_client.think(messages=messages)

            if not response_text:
                print("错误: LLM未能返回有效响应。")
                break

            # 3. 解析输出
            thought, action = self._parse_output(response_text)

            if thought:
                print(f"💭 思考: {thought}")

            if not action:
                print("警告: 未能解析出有效Action，流程终止。")
                break

            # 4. Finish
            if action.startswith("Finish"):

                match = re.match(
                    r"Finish\[(.*)\]",
                    action,
                    re.DOTALL
                )

                if match:
                    final_answer = match.group(1)

                    print(f"\n🎉 最终答案:")
                    print(final_answer)

                    return final_answer

                print("Finish格式解析失败")
                return None

            # 5. 解析 Tool Action
            tool_name, tool_input = self._parse_action(action)

            if not tool_name or not tool_input:
                print(f"无效Action格式: {action}")
                continue

            print(f"🎬 行动: {tool_name}[{tool_input}]")

            # 6. 执行 Tool
            tool_function = self.tool_executor.getTool(tool_name)

            if not tool_function:
                observation = f"错误: 未找到名为 '{tool_name}' 的工具。"
            else:
                observation = tool_function(tool_input)

            # 7. Observation
            print(f"👀 观察: {observation}")

            # 8. 写入历史
            self.history.append(f"Action: {action}")
            self.history.append(f"Observation: {observation}")

        print("已达到最大步数，流程终止。")

        return None

    def _parse_output(self, text: str):
        """
        解析LLM输出，提取 Thought 和 Action
        """

        thought_match = re.search(
            r"Thought:\s*(.*?)(?=\nAction:|$)",
            text,
            re.DOTALL
        )

        action_match = re.search(
            r"Action:\s*(.*?)$",
            text,
            re.DOTALL
        )

        thought = (
            thought_match.group(1).strip()
            if thought_match else None
        )

        action = (
            action_match.group(1).strip()
            if action_match else None
        )

        return thought, action

    def _parse_action(self, action_text: str):
        """
        解析 Action
        Search[xxx]
        """

        match = re.match(
            r"(\w+)\[(.*)\]",
            action_text,
            re.DOTALL
        )

        if match:
            return match.group(1), match.group(2)

        return None, None