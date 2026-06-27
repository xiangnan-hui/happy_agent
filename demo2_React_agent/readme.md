# ReAct Agent

## 项目简介

本项目基于《Hello Agents》教程实现一个经典 ReAct（Reason + Act）智能体。

Agent 能够：

* 理解用户问题
* 自主规划步骤（Thought）
* 调用外部工具（Action）
* 获取工具返回结果（Observation）
* 多轮推理后输出最终答案（Finish）

当前已实现：

* OpenAI Compatible LLM 接入（Qwen3-Max）
* ReAct Prompt
* Tool Executor
* Search Tool（SerpApi）
* 多轮 Thought-Action-Observation 循环

---

## 技术栈

* Python
* OpenAI SDK
* Qwen3-Max
* SerpApi
* dotenv

---

## 项目结构

```text
React_agent/
│
├── agent/
│   ├── react_agent.py
│   └── tool_executor.py
│
├── config/
│   └── llm_client.py
│
├── prompts/
│   └── react_prompt.py
│
├── tools/
│   └── search_tool.py
│
├── .env
│
├── app.py
│
└── README.md
```

---

## 运行方式

安装依赖：

```bash
pip install -r requirements.txt
```

配置 `.env`：

```env
LLM_API_KEY=xxx
LLM_BASE_URL=xxx
LLM_MODEL_ID=qwen3-max

SERPAPI_API_KEY=xxx
```

运行：

```bash
python app.py
```

---

## ReAct工作流程

用户问题

↓

Thought

↓

Action

↓

Tool Call

↓

Observation

↓

Thought

↓

Finish

---

## 学习收获

* 理解 ReAct Agent 原理
* 理解 Tool Calling 机制
* 理解 Prompt Engineering
* 理解 Agent 循环执行逻辑
* 为后续 LangGraph、Happy Agents、Agentic RAG 学习打下基础
