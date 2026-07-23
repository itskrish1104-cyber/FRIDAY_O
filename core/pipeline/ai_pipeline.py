"""
###############################################################################
#
# FRIDAY OS
#
# AI Pipeline
#
###############################################################################
"""

from __future__ import annotations

from core.ai.planner.ai_planner import AIPlanner
from core.ai.converter.intent_converter import AIIntentConverter

from core.brain.planner import Planner
from core.brain.executor import Executor

from core.tasks.task_engine import TaskEngine


class AIPipeline:

    ###########################################################################
    # Constructor
    ###########################################################################

    def __init__(
        self,
        executor: Executor,
    ):

        self.ai = AIPlanner()

        self.converter = AIIntentConverter()

        self.planner = Planner()

        self.tasks = TaskEngine()

        self.executor = executor

    ###########################################################################
    # Execute
    ###########################################################################

    def execute(
        self,
        command: str,
    ):

        functions = self.ai.plan(command)

        results = []

        for function in functions:

            intent = self.converter.convert(function)

            plan = self.planner.create_plan(intent)

            graph = self.tasks.build_tasks(plan)

            for node in graph:

                results.append(

                    self.executor.execute(

                        node.task

                    )

                )

        return results