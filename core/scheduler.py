"""
===============================================================================

FRIDAY OS V6

Scheduler

Lightweight task scheduler for periodic jobs.

===============================================================================
"""

from __future__ import annotations

import time


class Scheduler:

    ###########################################################################
    # Constructor
    ###########################################################################

    def __init__(self):

        self.tasks = []

    ###########################################################################
    # Register
    ###########################################################################

    def every(

        self,

        interval,

        callback,

        name=None,

    ):

        self.tasks.append(

            {

                "name": name or callback.__name__,

                "interval": interval,

                "callback": callback,

                "last": 0.0,

                "enabled": True,

            }

        )

    ###########################################################################
    # Update
    ###########################################################################

    def update(self):

        now = time.monotonic()

        for task in self.tasks:

            if not task["enabled"]:

                continue

            if now - task["last"] < task["interval"]:

                continue

            task["last"] = now

            try:

                task["callback"]()

            except Exception as error:

                print(

                    f"[Scheduler] {task['name']}: {error}"

                )

    ###########################################################################
    # Enable
    ###########################################################################

    def enable(

        self,

        name,

    ):

        for task in self.tasks:

            if task["name"] == name:

                task["enabled"] = True

    ###########################################################################
    # Disable
    ###########################################################################

    def disable(

        self,

        name,

    ):

        for task in self.tasks:

            if task["name"] == name:

                task["enabled"] = False

    ###########################################################################
    # Clear
    ###########################################################################

    def clear(self):

        self.tasks.clear()

    ###########################################################################
    # Snapshot
    ###########################################################################

    def snapshot(self):

        return [

            {

                "name": t["name"],

                "interval": t["interval"],

                "enabled": t["enabled"],

            }

            for t in self.tasks

        ]