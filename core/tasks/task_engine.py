"""
###############################################################################
#
# FRIDAY OS
#
# Task Engine
#
###############################################################################
"""

from __future__ import annotations

from core.tasks.task import Task
from core.tasks.task_graph import TaskGraph


class TaskEngine:

    ###########################################################################
    # Build Task Graph
    ###########################################################################

    def build_tasks(
        self,
        plan,
    ) -> TaskGraph:

        graph = TaskGraph()

        graph.add(

            Task(

                controller=plan.controller,

                method=plan.method,

                target=plan.target,

                parameters=dict(plan.parameters),

                requires_confirmation=plan.requires_confirmation,

                requires_internet=plan.requires_internet,

            )

        )

        return graph