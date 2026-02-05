# SpoonOS ReAct Skill Agent MVP - Repo Insight

Minimal ReAct agent using SpoonOS with a custom Skill and two local tools to generate a repository analysis report.

## Requirements

- Python 3.12+
- A DeepSeek API key (or a compatible provider)

## Setup

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Create `.env` from the template and set your key:

```powershell
Copy-Item .env.example .env
```

Edit `.env`:

```
DEEPSEEK_API_KEY=your_key_here
```

Optional overrides:

```
LLM_PROVIDER=
LLM_MODEL=
LLM_BASE_URL=
```

## Run

Default repo target is `c:\Users\jiang\Desktop\web2w\challenge-tokenization`.

```powershell
python src\run.py --out outputs\report.md
```

Analyze a different repo:

```powershell
python src\run.py --path ..\my_first_dapp --out outputs\report.md
```

Custom prompt:

```powershell
python src\run.py --path ..\my_hardhat_project --question "Summarize the repo and key entry points" --out outputs\report.md
```

## How It Works

- Skill definition: `.agent\skills\repo-insight\SKILL.md`
- Tools:
  - `repo_tree` scans the directory structure with depth and entry limits
  - `read_file` reads text files with extension and size limits

The agent uses the skill to decide which tools to call and how to format the report.

## Notes

- `read_file` allows common source and config extensions by default and truncates large files.
- If you want to use a different LLM provider, set `LLM_PROVIDER` and optional `LLM_MODEL`/`LLM_BASE_URL` in `.env`.
