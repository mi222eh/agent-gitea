import logging
from typing import Any

logger: logging.Logger = logging.getLogger("coordinator-tools")


class CoordinatorTools:
    """Tools exposed to the Coordinator Agent for routing decisions."""

    def __init__(self) -> None:
        self.tool_called: bool = False
        self.action: str = "NO_ACTION"
        self.arguments: dict[str, Any] = {}

    def propose_plan(self, plan: str, issue_number: int) -> str:
        """Propose a step-by-step implementation plan to resolve the issue.
        Use this when a code change is needed but no plan has been proposed yet,
        or a plan was proposed but the human replied with feedback/changes.

        Args:
            plan: The detailed implementation plan.
            issue_number: The Gitea issue number.
        """
        logger.info(f"Coordinator tool 'propose_plan' called for issue #{issue_number}")
        self.tool_called = True
        self.action = "PROPOSE_PLAN"
        self.arguments = {"plan": plan, "issue_number": issue_number}
        return "Plan proposal recorded successfully."

    def start_implementation(self, approved_plan: str, issue_number: int) -> str:
        """Enqueue/start implementation of the approved plan.
        Use this ONLY if a plan was proposed and the human explicitly approved/greenlit it.

        Args:
            approved_plan: The plan that was approved, including any human feedback.
            issue_number: The Gitea issue number.
        """
        logger.info(f"Coordinator tool 'start_implementation' called for issue #{issue_number}")
        self.tool_called = True
        self.action = "EXECUTE_PLAN"
        self.arguments = {"approved_plan": approved_plan, "issue_number": issue_number}
        return "Implementation start recorded successfully."

    def answer_question(self, answer: str, issue_number: int) -> str:
        """Provide a clear, helpful response to a question or information request.
        Use this if the issue is just a question (no code changes needed).

        Args:
            answer: The clear, helpful answer to the question.
            issue_number: The Gitea issue number.
        """
        logger.info(f"Coordinator tool 'answer_question' called for issue #{issue_number}")
        self.tool_called = True
        self.action = "ANSWER_QUESTION"
        self.arguments = {"answer": answer, "issue_number": issue_number}
        return "Answer recorded successfully."

    def close_issue(self, comment: str, issue_number: int) -> str:
        """Close the issue.
        Use this if the human confirmed they are satisfied or gave approval to close.

        Args:
            comment: A polite final comment explaining the closing of the issue.
            issue_number: The Gitea issue number.
        """
        logger.info(f"Coordinator tool 'close_issue' called for issue #{issue_number}")
        self.tool_called = True
        self.action = "CLOSE_ISSUE"
        self.arguments = {"comment": comment, "issue_number": issue_number}
        return "Close issue action recorded successfully."

    def take_no_action(self) -> str:
        """Take no action on the issue.
        Use this if the issue is already resolved or cannot proceed.
        """
        logger.info("Coordinator tool 'take_no_action' called")
        self.tool_called = True
        self.action = "NO_ACTION"
        self.arguments = {}
        return "No action recorded successfully."
