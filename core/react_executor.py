import json

from core.llm import get_llm
from config import MCP_SERVER_URL

from mcp import ClientSession
from mcp.client.streamable_http import streamablehttp_client


async def call_mcp_tool(tool_name, arguments):
    async with streamablehttp_client(MCP_SERVER_URL) as streams:
        read_stream, write_stream, _ = streams

        async with ClientSession(
            read_stream,
            write_stream
        ) as session:

            await session.initialize()

            result = await session.call_tool(
                tool_name,
                arguments=arguments
            )

            return result.content


async def run_react(resume_text, user_question):
    llm = get_llm()

    planner_prompt = f"""
You are a ReAct-style career assistant.

Choose exactly one tool for the user's request.

Available tools:
1. count_resume_words
2. extract_resume_keywords
3. get_job_roles

Return ONLY valid JSON.

For count_resume_words:
{{"action": "count_resume_words", "arguments": {{}}}}

For extract_resume_keywords:
{{"action": "extract_resume_keywords", "arguments": {{}}}}

For get_job_roles:
{{"action": "get_job_roles", "arguments": {{}}}}

If no tool is relevant:
{{"action": "none", "arguments": {{}}}}

User request:
{user_question}
"""

    plan_response = llm.invoke(planner_prompt)

    try:
        plan = json.loads(plan_response.content)
    except (json.JSONDecodeError, TypeError):
        return "I couldn't understand the requested tool action."

    action = plan.get("action")
    allowed_tools = {
        "count_resume_words",
        "extract_resume_keywords",
        "get_job_roles"
    }

    if action not in allowed_tools:
        return "No suitable MCP tool was selected."

    arguments = {}

    if action in {
        "count_resume_words",
        "extract_resume_keywords"
    }:
        arguments["resume_text"] = resume_text

    observation = await call_mcp_tool(action, arguments)

    final_prompt = f"""
You are a helpful career assistant.

User request:
{user_question}

Selected tool:
{action}

Tool observation:
{observation}

Explain the result clearly and simply.
Do not invent additional results.
"""

    final_response = llm.invoke(final_prompt)

    return final_response.content