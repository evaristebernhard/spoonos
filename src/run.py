import argparse
import asyncio
import os
import sys

from dotenv import load_dotenv

from agent import RepoInsightSkillAgent


DEFAULT_REPO_PATH = os.getenv(
    "DEFAULT_REPO_PATH",
    r"c:\Users\jiang\Desktop\web2w\challenge-tokenization",
)

DEFAULT_QUESTION_TEMPLATE = """Analyze the repository at: {path}

Produce a concise report with these sections:
- Overview
- Key Modules
- Entry Points and Dependencies
- Risks or Gaps
- How to Run
"""


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="SpoonOS Repo Insight Agent")
    parser.add_argument(
        "--path",
        default=DEFAULT_REPO_PATH,
        help="Path to the repository to analyze",
    )
    parser.add_argument(
        "--question",
        default="",
        help="Custom question/prompt for the agent",
    )
    parser.add_argument(
        "--out",
        default="",
        help="Output markdown file path",
    )
    return parser


async def run_agent(repo_path: str, question: str) -> str:
    agent = RepoInsightSkillAgent()
    for attr in ("max_steps", "max_iterations"):
        try:
            setattr(agent, attr, 10)
        except Exception:
            pass
    await agent.initialize()

    prompt = question or DEFAULT_QUESTION_TEMPLATE.format(path=repo_path)
    return await agent.run(prompt)


async def main() -> int:
    load_dotenv()

    parser = build_parser()
    args = parser.parse_args()

    repo_path = os.path.abspath(args.path)
    if not os.path.exists(repo_path):
        print(f"Error: path does not exist: {repo_path}", file=sys.stderr)
        return 2

    result = await run_agent(repo_path, args.question)
    print(result)

    if args.out:
        out_path = os.path.abspath(args.out)
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as handle:
            handle.write(result)
        print(f"\nSaved report to: {out_path}")

    return 0


if __name__ == "__main__":
    raise SystemExit(asyncio.run(main()))
