"""
===============================================================================

FRIDAY OS

File: scene_manager.py

Purpose:
Owns and switches between every FRIDAY scene.

===============================================================================
"""

from __future__ import annotations

from PySide6.QtWidgets import QStackedWidget


class SceneManager(QStackedWidget):

    """
    Central scene controller.
    """

    ###########################################################################
    # Constructor
    ###########################################################################

    def __init__(self):

        super().__init__()

        self._scenes = {}

    ###########################################################################
    # Register
    ###########################################################################

    def register(

        self,

        name: str,

        scene,

    ) -> None:

        if name in self._scenes:

            raise ValueError(

                f"Scene '{name}' already exists."

            )

        self._scenes[name] = scene

        self.addWidget(scene)

    ###########################################################################
    # Switch
    ###########################################################################

    def show_scene(

        self,

        name: str,

    ) -> None:

        if name not in self._scenes:

            raise KeyError(

                f"Unknown scene '{name}'."

            )

        self.setCurrentWidget(

            self._scenes[name]

        )

    ###########################################################################
    # Current
    ###########################################################################

    def current_scene(self):

        widget = self.currentWidget()

        for name, scene in self._scenes.items():

            if scene is widget:

                return name

        return None

    ###########################################################################
    # Names
    ###########################################################################

    def scene_names(self):

        return tuple(

            self._scenes.keys()

        )