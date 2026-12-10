"""RULE-BASED selection: count how many of a skill's keywords appear in the prompt."""
import re
from .config import MIN_SCORE


def pick_skills(prompt, skills):
    words = " " + " ".join(re.findall(r"\w+|%", prompt.lower())) + " "   # "15%" -> " 15 % "
    scores = {name: sum(f" {kw} " in words for kw in s["keywords"]) for name, s in skills.items()}
    best = max(scores.values())
    if best < MIN_SCORE:                 # not confident (or nothing matched) -> pick nothing
        return [], scores
    return [name for name, score in scores.items() if score == best], scores
