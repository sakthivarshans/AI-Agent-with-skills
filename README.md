# Agent Lab - learn how an AI agent uses skills, tools and middleware

## Run
```bash
pip install -r requirements.txt
cp .env.example .env          # put your OPENROUTER_API_KEY and MODEL_NAME
python main.py --demo         # sample prompts
python main.py --mode rule    # or llm / hybrid
```
Logs go to the console AND `logs/agent.log`.

## File map
| File | Role |
|---|---|
| `agent_lab/llm.py` | The brain (ChatOpenAI pointed at OpenRouter) |
| `agent_lab/tools.py` | 26 tools (@tool functions) |
| `skills/*/SKILL.md` | Skill files: frontmatter (catalog) + body (manual) |
| `agent_lab/skill_registry.py` | Reads skills; implements the 3 disclosure levels |
| `agent_lab/selector.py` | Rule-based keyword classifier |
| `agent_lab/middleware.py` | SkillMiddleware + LoggingMiddleware + load_skill tool |
| `agent_lab/agent.py` | create_agent(...) wiring |

## Core concepts
1. **Skill != tool.** A skill is a *manual* (markdown) + a *group of tools*. A tool is a function.
2. **Progressive disclosure**: L1 catalog (always) -> L2 manual (on load) -> L3 tool schemas (after load).
3. **Who picks the skill?**  rule = keywords, llm = model calls `load_skill`, hybrid = rules first, LLM fallback.
4. **Who picks the tool?** ALWAYS the LLM, from the tool schemas it can currently see. Skills only shrink that list.

## Experiments
- Change `MIN_SCORE` in config.py (1 -> 2) and watch hybrid fall back to the LLM more often.
- Add a skill: create `skills/mine/SKILL.md` + a tool in tools.py + add it to ALL_TOOLS.
- Ask "add 5 and 7, then convert to hex" and watch multi-step loops.
