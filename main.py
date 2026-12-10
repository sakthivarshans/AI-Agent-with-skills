"""Run:  python main.py              (chat)
        python main.py --mode rule  (rule | llm | hybrid)
"""
import sys
from agent_lab.agent import build_agent, ask
from agent_lab import config

mode = sys.argv[sys.argv.index("--mode") + 1] if "--mode" in sys.argv else config.SELECTION_MODE
agent = build_agent(mode)
print(f"Agent ready (mode={mode}). Type 'exit' to quit.")

while True:
    prompt = input("\nYou> ").strip()
    if prompt == "exit":
        break
    if prompt:
        ask(agent, prompt)
