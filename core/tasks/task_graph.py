"""
###############################################################################
#
# FRIDAY OS
#
# Task Graph
#
###############################################################################
"""

from __future__ import annotations

from dataclasses import dataclass, field

from core.tasks.task import Task


@dataclass(slots=True)
class TaskNode:

    task: Task

    depends_on: list[int] = field(default_factory=list)


class TaskGraph:

    def __init__(self):

        self.nodes: list[TaskNode] = []

    ###########################################################################
    # Add Task
    ###########################################################################

    def add(
        self,
        task: Task,
        depends_on: list[int] | None = None,
    ):

        self.nodes.append(

            TaskNode(

                task=task,

                depends_on=depends_on or []

            )

        )

    ###########################################################################
    # Iterator
    ###########################################################################

    def __iter__(self):

        return iter(self.nodes)