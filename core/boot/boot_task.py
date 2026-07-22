"""
===============================================================================

FRIDAY OS V6

Boot Task

Represents a single initialization task during startup.

===============================================================================
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Callable
from typing import Optional


@dataclass(slots=True)
class BootTask:
    """
    One startup task.
    """

    ###########################################################################
    # Information
    ###########################################################################

    name: str

    description: str

    callback: Callable[[], bool]

    ###########################################################################
    # Runtime
    ###########################################################################

    completed: bool = False

    success: bool = False

    error: Optional[str] = None

    ###########################################################################
    # Execute
    ###########################################################################

    def run(self) -> bool:

        try:

            self.success = bool(

                self.callback()

            )

            self.completed = True

            return self.success

        except Exception as e:

            self.completed = True

            self.success = False

            self.error = str(e)

            return False

    ###########################################################################
    # Reset
    ###########################################################################

    def reset(self):

        self.completed = False

        self.success = False

        self.error = None