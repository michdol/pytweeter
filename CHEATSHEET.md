# Developer Cheatsheet (`pytest` & `uv`)

When you run `pytest` on a starter project, seeing a wall of red tracebacks is normal—and overwhelming. Use these flags to focus on **one test at a time** until everything turns green.

---

## 1. Running Tests Without Getting Overwhelmed (`pytest`)

| Command | What it does | When to use it |
| :--- | :--- | :--- |
| `uv run pytest -x` | **Stop on first failure** (`--exitfirst`) | **Your #1 command.** Fix one test at a time instead of reading 20 errors. |
| `uv run pytest -x --tb=short` | Stop on first failure + **short tracebacks** | Hides noisy library frames and shows only the line that failed. |
| `uv run pytest --tb=line` | **One line per failure** | Quick overview of which file/line failed across the whole suite. |
| `uv run pytest -k "test_create_user"` | Run **only tests matching a name** | Focus exclusively on the single method you are currently writing. |
| `uv run pytest tests/test_service.py` | Run **one specific test file** | Ignore tweet tests while working on user tests. |
| `uv run pytest --lf` | **Last Failed** (`--last-failed`) | Re-run only the tests that failed on your previous run. |
| `uv run pytest -s` | **Show `print()` statements** | By default pytest hides `print()`; `-s` lets you see debug prints. |
| `uv run pytest --pdb` | **Drop into Python debugger on failure** | Inspect variables interactively at the exact line where a test crashed. |

### Switching Database Backends (Stages 1–3)
```bash
uv run pytest --db=inmemory     # Stage 1 (default)
uv run pytest --db=rawsql       # Stage 2
uv run pytest --db=sqlalchemy   # Stage 3
uv run pytest --db=all          # Run against all 3 databases!
```

---

## 2. Managing Your Environment (`uv`)

You do not need to manually activate `.venv`—always prefix commands with `uv run`.

| Command | What it does |
| :--- | :--- |
| `uv sync` | Creates `.venv`, installs dependencies, and installs `tweeter` in editable mode. |
| `uv run python -m tweeter.main` | Runs your `main.py` module directly (triggers `if __name__ == "__main__":`). |
| `uv add <package>` | Installs a new library and adds it to `pyproject.toml` (e.g., `uv add ruff`). |
| `uv run python` | Opens an interactive Python REPL where `from tweeter...` imports work. |

---

## 3. Useful Python Debugging Tricks

### Inspect Any Object Quickly
Drop `breakpoint()` anywhere in your code and run `uv run pytest -s`. Execution will pause right there:
* `p variable_name` -> print a variable's value
* `n` -> step to the **n**ext line
* `c` -> **c**ontinue running
* `q` -> **q**uit debugger

### Check Your SQLite Database File from the Terminal (Stage 2 & 3)
If you write to a real `.db` file (e.g., `tweeter.db`) instead of `:memory:`, inspect its tables and rows directly:
```bash
sqlite3 tweeter.db ".schema"                  # View your CREATE TABLE statements
sqlite3 tweeter.db "SELECT * FROM users;"     # View saved rows
```

---

## 4. Recommended Workflow Loop
1. Run `uv run pytest -x --tb=short`
2. Read the **single** failing test at the top.
3. Implement just enough code to make that one test pass.
4. Repeat until the output is completely green.
