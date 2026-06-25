import re

from dotenv import load_dotenv

from config.llm_client import OpenAICompatibleClient
from prompts.travel_agent_prompt import AGENT_SYSTEM_PROMPT
from agent.tool_registry import available_tools

# 加载 .env
load_dotenv()

# 初始化 LLM
llm = OpenAICompatibleClient()


def main():
    # 用户输入
    user_prompt = (
        "你好，请帮我查询一下今天北京的天气，"
        "然后根据天气推荐一个合适的旅游景点。"
    )

    prompt_history = [
        f"用户请求: {user_prompt}"
    ]

    print(f"用户输入: {user_prompt}\n")
    print("=" * 50)

    # Agent循环
    for i in range(5):

        print(f"\n--- 循环 {i + 1} ---\n")

        # 构建上下文
        full_prompt = "\n".join(prompt_history)

        # 调用LLM
        llm_output = llm.generate(
            prompt=full_prompt,
            system_prompt=AGENT_SYSTEM_PROMPT
        )

        # 防止模型一次输出多个 Thought-Action
        match = re.search(
            r'(Thought:.*?Action:.*?)(?=\n\s*(?:Thought:|Action:|Observation:)|\Z)',
            llm_output,
            re.DOTALL
        )

        if match:
            truncated = match.group(1).strip()

            if truncated != llm_output.strip():
                llm_output = truncated
                print("已截断多余 Thought-Action")

        print("模型输出：")
        print(llm_output)
        print()

        prompt_history.append(llm_output)

        # 提取 Action
        action_match = re.search(
            r"Action:\s*(.*)",
            llm_output,
            re.DOTALL
        )

        if not action_match:
            observation = (
                "错误：未解析到 Action 字段，"
                "请严格按照 Thought / Action 格式输出。"
            )

            observation_str = f"Observation: {observation}"

            print(observation_str)
            print("=" * 50)

            prompt_history.append(observation_str)

            continue

        action_str = action_match.group(1).strip()

        # Finish
        if action_str.startswith("Finish"):

            finish_match = re.match(
                r"Finish\[(.*)\]",
                action_str,
                re.DOTALL
            )

            if finish_match:
                final_answer = finish_match.group(1)

                print("\n任务完成")
                print("=" * 50)
                print(final_answer)

                break

        # Tool调用
        try:

            tool_name = re.search(
                r"(\w+)\(",
                action_str
            ).group(1)

            args_str = re.search(
                r"\((.*)\)",
                action_str
            ).group(1)

            kwargs = dict(
                re.findall(
                    r'(\w+)="([^"]*)"',
                    args_str
                )
            )

            if tool_name in available_tools:

                observation = available_tools[tool_name](**kwargs)

            else:

                observation = (
                    f"错误：未定义工具 '{tool_name}'"
                )

        except Exception as e:

            observation = (
                f"工具执行失败：{e}"
            )

        # Observation
        observation_str = f"Observation: {observation}"

        print(observation_str)
        print("=" * 50)

        prompt_history.append(observation_str)

    else:
        print("达到最大循环次数，任务终止。")


if __name__ == "__main__":
    main()