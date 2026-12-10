"""THE AGENT: brain + tools + middleware, glued together by create_agent()."""
from langchain.agents import create_agent

from .config import SELECTION_MODE
from .llm import llm
from .middleware import load_skill, log_input, log_tool, make_skill_middleware
from .tools import ALL_TOOLS


def build_agent(mode=SELECTION_MODE):
    return create_agent(
        model=llm,                                    # the brain
        tools=ALL_TOOLS + [load_skill],               # 26 tools + the skill loader
        middleware=[log_input, log_tool, make_skill_middleware(mode)],
    )


def ask(agent, prompt):
    result = agent.invoke({"messages": [{"role": "user", "content": prompt}]})
    return result["messages"][-1].content
