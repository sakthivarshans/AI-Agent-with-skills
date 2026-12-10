"""SKILL REGISTRY: finds every skills/<name>/SKILL.md.

A SKILL.md has 2 parts:
    ---                      <- HEADER (name, description, keywords, tools)
    name: math
    ---
    # instructions...        <- BODY (the manual)

Progressive disclosure:
    1. The LLM first sees only name + description   (cheap)
    2. The BODY is read only when the skill is loaded (get_body)
    3. The skill's tools are shown only after that
"""
import yaml
from .config import SKILLS_DIR


def load_skills():
    """Read only the HEADER of each skill. Returns {name: header_dict}."""
    skills = {}
    for path in sorted(SKILLS_DIR.glob("*/SKILL.md")):
        header = path.read_text(encoding="utf-8").split("---")[1]
        info = yaml.safe_load(header)
        info["path"] = path
        skills[info["name"]] = info
    return skills


def get_body(skill):
    """Read the manual part (after the header) of one skill."""
    return skill["path"].read_text(encoding="utf-8").split("---", 2)[2].strip()


def catalog(skills):
    """The short list the LLM always sees."""
    return "\n".join(f"- {s['name']}: {s['description']}" for s in skills.values())
