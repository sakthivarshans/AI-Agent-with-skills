"""TOOLS FILE - 26 plain Python functions turned into LangChain tools with @tool.

KEY IDEA: a tool is just  (name + docstring description + typed arguments + function body).
The LLM never sees your Python code. It only sees name / description / argument schema.
That is why good docstrings = better tool choice.

Which tools belong to which skill is NOT decided here. It is declared in each
skills/<name>/SKILL.md  (`tools:` list). This keeps tools and skills decoupled.
"""
import ast, base64, hashlib, json, math, operator, random, re, secrets, string, statistics
from datetime import datetime, timedelta
from pathlib import Path
from langchain.tools import tool
from .config import SANDBOX_DIR

SANDBOX_DIR.mkdir(exist_ok=True)

# ---------------------------------------------------------------- MATH (4)
_OPS = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul,
        ast.Div: operator.truediv, ast.Pow: operator.pow, ast.Mod: operator.mod,
        ast.USub: operator.neg, ast.FloorDiv: operator.floordiv}

def _eval(node):
    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)): return node.value
    if isinstance(node, ast.BinOp): return _OPS[type(node.op)](_eval(node.left), _eval(node.right))
    if isinstance(node, ast.UnaryOp): return _OPS[type(node.op)](_eval(node.operand))
    raise ValueError("unsupported expression")

@tool
def calculator(expression: str) -> str:
    """Safely evaluate an arithmetic expression like '(12+3)*4/5'. Supports + - * / ** % //."""
    return str(_eval(ast.parse(expression, mode="eval").body))

@tool
def percentage(part: float, whole: float) -> str:
    """Return what percent `part` is of `whole`."""
    return f"{part / whole * 100:.2f}%"

@tool
def statistics_summary(numbers: list[float]) -> str:
    """Return mean, median, min, max and standard deviation of a list of numbers."""
    return json.dumps({"mean": statistics.mean(numbers), "median": statistics.median(numbers),
                       "min": min(numbers), "max": max(numbers),
                       "stdev": statistics.pstdev(numbers)})

@tool
def is_prime(n: int) -> str:
    """Check whether an integer is a prime number."""
    if n < 2: return f"{n} is not prime"
    return f"{n} is {'prime' if all(n % i for i in range(2, int(math.sqrt(n)) + 1)) else 'not prime'}"

# ---------------------------------------------------------------- TEXT (4)
@tool
def word_count(text: str) -> str:
    """Count words, characters and lines in a piece of text."""
    return json.dumps({"words": len(text.split()), "chars": len(text), "lines": len(text.splitlines()) or 1})

@tool
def change_case(text: str, mode: str) -> str:
    """Change text case. mode must be one of: upper, lower, title."""
    return {"upper": text.upper(), "lower": text.lower(), "title": text.title()}.get(mode, "mode must be upper|lower|title")

@tool
def extract_emails(text: str) -> str:
    """Extract all e-mail addresses found in a text."""
    return json.dumps(re.findall(r"[\w.+-]+@[\w-]+\.[\w.-]+", text))

@tool
def reverse_text(text: str) -> str:
    """Reverse a string character by character."""
    return text[::-1]

# ---------------------------------------------------------------- DATETIME (4)
@tool
def current_datetime() -> str:
    """Get the current local date and time (ISO format)."""
    return datetime.now().isoformat(timespec="seconds")

@tool
def days_between(start: str, end: str) -> str:
    """Number of days between two dates written as YYYY-MM-DD."""
    d = (datetime.fromisoformat(end) - datetime.fromisoformat(start)).days
    return f"{d} days"

@tool
def add_days(date: str, days: int) -> str:
    """Add (or subtract if negative) days to a YYYY-MM-DD date."""
    return (datetime.fromisoformat(date) + timedelta(days=days)).strftime("%Y-%m-%d")

@tool
def day_of_week(date: str) -> str:
    """Return the weekday name for a YYYY-MM-DD date."""
    return datetime.fromisoformat(date).strftime("%A")

# ---------------------------------------------------------------- UNITS (3)
@tool
def convert_length(value: float, from_unit: str, to_unit: str) -> str:
    """Convert length. Units: m, km, cm, mm, mile, ft, inch."""
    f = {"m": 1, "km": 1000, "cm": 0.01, "mm": 0.001, "mile": 1609.344, "ft": 0.3048, "inch": 0.0254}
    return f"{value * f[from_unit] / f[to_unit]:.4f} {to_unit}"

@tool
def convert_weight(value: float, from_unit: str, to_unit: str) -> str:
    """Convert weight. Units: kg, g, lb, oz."""
    f = {"kg": 1, "g": 0.001, "lb": 0.45359237, "oz": 0.0283495}
    return f"{value * f[from_unit] / f[to_unit]:.4f} {to_unit}"

@tool
def convert_temperature(value: float, from_unit: str, to_unit: str) -> str:
    """Convert temperature between C, F and K."""
    c = value if from_unit == "C" else (value - 32) * 5 / 9 if from_unit == "F" else value - 273.15
    r = c if to_unit == "C" else c * 9 / 5 + 32 if to_unit == "F" else c + 273.15
    return f"{r:.2f} {to_unit}"

# ---------------------------------------------------------------- FILES (3)  (sandboxed!)
def _safe(name: str) -> Path:
    p = (SANDBOX_DIR / name).resolve()
    if SANDBOX_DIR.resolve() not in p.parents and p != SANDBOX_DIR.resolve():
        raise PermissionError("path escapes sandbox")
    return p

@tool
def list_files() -> str:
    """List files in the agent's sandbox folder."""
    return json.dumps(sorted(x.name for x in SANDBOX_DIR.iterdir()))

@tool
def read_file(filename: str) -> str:
    """Read a text file from the sandbox folder."""
    return _safe(filename).read_text(encoding="utf-8")[:4000]

@tool
def write_file(filename: str, content: str) -> str:
    """Write (overwrite) a text file in the sandbox folder."""
    _safe(filename).write_text(content, encoding="utf-8")
    return f"wrote {len(content)} chars to {filename}"

# ---------------------------------------------------------------- TODO (3)
_TODOS: list[dict] = []   # in-memory "database"

@tool
def add_todo(task: str) -> str:
    """Add a task to the to-do list."""
    _TODOS.append({"id": len(_TODOS) + 1, "task": task, "done": False})
    return f"added #{len(_TODOS)}: {task}"

@tool
def list_todos() -> str:
    """Show every task on the to-do list with its status."""
    return json.dumps(_TODOS) if _TODOS else "no tasks yet"

@tool
def complete_todo(task_id: int) -> str:
    """Mark a to-do task as done by its id."""
    for t in _TODOS:
        if t["id"] == task_id:
            t["done"] = True; return f"completed #{task_id}"
    return "id not found"

# ---------------------------------------------------------------- SECURITY / ENCODING (5)
@tool
def generate_password(length: int = 16) -> str:
    """Generate a strong random password of the given length."""
    alphabet = string.ascii_letters + string.digits + "!@#$%^&*"
    return "".join(secrets.choice(alphabet) for _ in range(length))

@tool
def hash_text(text: str, algorithm: str = "sha256") -> str:
    """Hash text with md5, sha1 or sha256 and return the hex digest."""
    return hashlib.new(algorithm, text.encode()).hexdigest()

@tool
def base64_encode(text: str) -> str:
    """Encode text to base64."""
    return base64.b64encode(text.encode()).decode()

@tool
def base64_decode(text: str) -> str:
    """Decode base64 text back to a normal string."""
    return base64.b64decode(text.encode()).decode()

@tool
def random_number(low: int, high: int) -> str:
    """Pick a random integer between low and high (inclusive)."""
    return str(random.randint(low, high))


ALL_TOOLS = [
    calculator, percentage, statistics_summary, is_prime,
    word_count, change_case, extract_emails, reverse_text,
    current_datetime, days_between, add_days, day_of_week,
    convert_length, convert_weight, convert_temperature,
    list_files, read_file, write_file,
    add_todo, list_todos, complete_todo,
    generate_password, hash_text, base64_encode, base64_decode, random_number,
]
TOOLS_BY_NAME = {t.name: t for t in ALL_TOOLS}
