import logging
from core.agent import BaseAgent
from core.coding_prompt import CODING_AGENT_SYSTEM_PROMPT
from core.schemas import CodingTaskResult

logger: logging.Logger = logging.getLogger("agent-coding")


class CodingAgent(BaseAgent):
    """AI agent that interacts with Pydantic AI models and tools for coding tasks."""

    def __init__(self, model_name: str) -> None:
        super().__init__(model_name)
        self.system_prompt: str = CODING_AGENT_SYSTEM_PROMPT
