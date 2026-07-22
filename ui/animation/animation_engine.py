"""
===============================================================================

FRIDAY OS

Animation Engine

Uses the global Frame Scheduler.

===============================================================================
"""

from __future__ import annotations

from core.performance.frame_scheduler import FrameScheduler


class AnimationEngine:

    ###########################################################################
    # Singleton
    ###########################################################################

    _instance = None

    @classmethod
    def instance(cls):

        if cls._instance is None:

            cls._instance = cls()

        return cls._instance

    ###########################################################################
    # Constructor
    ###########################################################################

    def __init__(self):

        self.callbacks = []

        FrameScheduler.instance().frame.connect(
            self._update
        )

    ###########################################################################
    # Register
    ###########################################################################

    def register(
        self,
        callback,
    ):

        if callback not in self.callbacks:

            self.callbacks.append(
                callback
            )

    ###########################################################################
    # Remove
    ###########################################################################

    def unregister(
        self,
        callback,
    ):

        if callback in self.callbacks:

            self.callbacks.remove(
                callback
            )

    ###########################################################################
    # Update
    ###########################################################################

    def _update(
        self,
        dt,
    ):

        for callback in self.callbacks[:]:

            try:

                callback(dt)

            except Exception as e:

                print(
                    f"[AnimationEngine] {e}"
                )