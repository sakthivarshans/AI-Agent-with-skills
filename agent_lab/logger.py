"""One function: log("TAG", "message") prints to screen and saves to logs/agent.log."""
from datetime import datetime
from pathlib import Path

LOG_FILE = Path(__file__).resolve().parent.parent / "logs" / "agent.log"
LOG_FILE.parent.mkdir(exist_ok=True)


def log(tag, message):
    line = f"{datetime.now():%H:%M:%S} [{tag}] {message}"
    print(line)
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(line + "\n")
