# config/llm_client.py

import os

from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()


class OpenAICompatibleClient:

    def __init__(self):
        self.model = os.getenv("MODEL_NAME")

        self.client = OpenAI(
            api_key=os.getenv("DASHSCOPE_API_KEY"),
            base_url=os.getenv("BASE_URL")
        )

    def generate(
        self,
        prompt: str,
        system_prompt: str
    ) -> str:

        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {
                        "role": "system",
                        "content": system_prompt
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                stream=False
            )

            return response.choices[0].message.content

        except Exception as e:
            return f"LLM调用失败: {e}"


class HelloAgentsLLM:
    pass