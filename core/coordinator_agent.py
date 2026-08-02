import logging
from typing import Any, Callable
from pydantic_ai import Agent, RunContext
from pydantic_ai.exceptions import ModelRetry
from core.agent import BaseAgent
from core.prompts import COORDINATOR_SYSTEM_PROMPT
from core.coordinator_tools import CoordinatorTools
from core.schemas import CoordinatorDecision

logger: logging.Logger = logging.getLogger("agent-coordinator")


class CoordinatorNoToolCalledError(Exception):
    """Raised when the Coordinator Agent completes execution without calling any routing tool."""
    pass


class CoordinatorAgent(BaseAgent):
    """AI agent that coordinates Gitea issues and decides the next action using Pydantic AI."""

    def __init__(self, model_name: str) -> None:
        super().__init__(model_name)
        self.system_prompt: str = COORDINATOR_SYSTEM_PROMPT

    async def decide_action(
        self,
        mission: str,
        planning_tools: list[Callable[..., Any]],
        coord_tools: CoordinatorTools,
    ) -> str:
        """Run the Coordinator Agent and ensure a tool is called."""
        coord_tools_list: list[Callable[..., Any]] = [
            coord_tools.propose_plan,
            coord_tools.start_implementation,
            coord_tools.answer_question,
            coord_tools.close_issue,
            coord_tools.take_no_action,
        ]
        combined_tools: list[Callable[..., Any]] = planning_tools + coord_tools_list

        logger.info("Running CoordinatorAgent to decide action...")
        response_text: str = await self.run_with_tools(mission, combined_tools)

        if not coord_tools.tool_called:
            logger.warning("CoordinatorAgent did not call any tools!")
            raise CoordinatorNoToolCalledError(
                "CoordinatorAgent failed to call a routing tool during execution."
            )

        return response_text
