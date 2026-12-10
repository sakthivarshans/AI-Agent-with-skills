"""MIDDLEWARE = small functions that run around the LLM and the tools.

  @before_agent     runs once when the user sends a message
  @wrap_model_call  runs around EVERY LLM call  (can change prompt + visible tools)
  @wrap_tool_call   runs around EVERY tool call
"""
from langchain.agents.middleware import before_agent, wrap_model_call, wrap_tool_call
from langchain.messages import AIMessage, HumanMessage, SystemMessage
from langchain.tools import tool

from .logger import log
from .selector import pick_skills
from .skill_registry import catalog, get_body, load_skills

skills = load_skills()


# The one tool the LLM can always use: "open the manual of a skill".
@tool
def load_skill(skill_name: str) -> str:
    """Load a skill by name (from the catalog) to read its instructions and unlock its tools."""
    if skill_name not in skills:
        return f"Unknown skill. Choose from: {list(skills)}"
    return get_body(skills[skill_name])


# ---------------------------------------------------------------- logging
@before_agent
def log_input(state, runtime):
    log("INPUT", state["messages"][-1].content)


@wrap_tool_call
def log_tool(request, handler):
    call = request.tool_call
    log("TOOL", f"running {call['name']}({call['args']})")
    result = handler(request)                        # actually run the tool
    log("TOOL", f"result: {str(result.content)[:200]}")
    return result


# ---------------------------------------------------------------- skills
def make_skill_middleware(mode):
    """mode: 'rule' | 'llm' | 'hybrid'"""

    @wrap_model_call
    def skill_picker(request, handler):
        messages = request.messages
        question = next(m.content for m in reversed(messages) if isinstance(m, HumanMessage))

        # 1) Which skills are active?
        active = []
        if mode in ("rule", "hybrid"):                       # rules decide
            active, scores = pick_skills(question, skills)
            if len(messages) == 1:                           # log once per question
                shown = {k: v for k, v in scores.items() if v}
                log("CLASSIFY", f"keyword scores {shown} -> rules chose {active}")
        if mode in ("llm", "hybrid"):                        # LLM decided earlier via load_skill
            for m in messages:
                if isinstance(m, AIMessage):
                    for call in m.tool_calls:
                        if call["name"] == "load_skill":
                            active.append(call["args"]["skill_name"])

        # 2) Build the prompt: catalog always, manuals of rule-chosen skills
        prompt = "You are a helpful assistant.\n\nSkill catalog:\n" + catalog(skills)
        if mode != "llm":
            for name, s in skills.items():
                if name in active:
                    prompt += f"\n\n## Active skill: {name}\n{get_body(s)}"

        # 3) Which tools can the LLM see?
        allowed = {t for name in active if name in skills for t in skills[name]["tools"]}
        if mode != "rule":
            allowed.add("load_skill")                        # LLM may load skills itself
        visible = [t for t in request.tools if t.name in allowed]
        log("TOOLS-VISIBLE", f"{len(visible)} of {len(request.tools)}: {[t.name for t in visible]}")

        # 4) Call the LLM with the smaller prompt and tool list
        response = handler(request.override(system_message=SystemMessage(prompt), tools=visible))
        ai = response.result[-1]
        if ai.tool_calls:
            log("LLM", f"wants to call: {[c['name'] for c in ai.tool_calls]}")
        else:
            log("ANSWER", ai.content)
        return response

    return skill_picker
