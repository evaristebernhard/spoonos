import os
from typing import Optional

from spoon_ai.agents import SpoonReactSkill
from spoon_ai.chat import ChatBot
from spoon_ai.tools import ToolManager

from tools import RepoTreeTool, ReadFileTool


def build_llm_from_env() -> ChatBot:
    provider = os.getenv("LLM_PROVIDER") or "deepseek"
    model = os.getenv("LLM_MODEL")
    base_url = os.getenv("LLM_BASE_URL")

    kwargs = {"llm_provider": provider}
    if model:
        kwargs["model_name"] = model
    if base_url:
        kwargs["base_url"] = base_url

    return ChatBot(**kwargs)


class RepoInsightSkillAgent(SpoonReactSkill):
    def __init__(self, llm: Optional[ChatBot] = None, **kwargs) -> None:
        if llm is None:
            llm = build_llm_from_env()

        tools = ToolManager([RepoTreeTool(), ReadFileTool()])

        skill_root = os.path.abspath(
            os.path.join(os.path.dirname(__file__), "..", ".agent", "skills")
        )
        kwargs.setdefault("skill_paths", [skill_root])
        kwargs.setdefault("auto_trigger_skills", True)
        kwargs.setdefault("tools", tools)

        super().__init__(llm=llm, **kwargs)

    async def initialize(self) -> None:
        await super().initialize()
        try:
            if "repo-insight" in self.list_skills():
                await self.activate_skill("repo-insight")
        except Exception:
            # Skill activation should not block basic agent usage.
            pass
