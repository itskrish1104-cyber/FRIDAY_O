"""
###############################################################################
#
# FRIDAY OS
#
# Registry
#
# Central registry for controllers, skills, services and plugins.
#
###############################################################################
"""

from __future__ import annotations

from typing import Any


class Registry:
    """
    Central dependency registry.

    Every major component inside FRIDAY registers itself here.

    Example

        registry.register_controller(
            Controller.APP,
            AppController()
        )

        registry.get_controller(
            Controller.APP
        )

    """

    ###########################################################################
    # Constructor
    ###########################################################################

    def __init__(self):

        self._controllers: dict[Any, Any] = {}

        self._skills: dict[str, Any] = {}

        self._services: dict[str, Any] = {}

        self._plugins: dict[str, Any] = {}

    ###########################################################################
    # Controller
    ###########################################################################

    def register_controller(
        self,
        controller_type,
        controller
    ):

        self._controllers[controller_type] = controller

    def get_controller(
        self,
        controller_type
    ):

        return self._controllers.get(controller_type)

    ###########################################################################
    # Skills
    ###########################################################################

    def register_skill(
        self,
        name: str,
        skill
    ):

        self._skills[name.lower()] = skill

    def get_skill(
        self,
        name: str
    ):

        return self._skills.get(name.lower())

    ###########################################################################
    # Services
    ###########################################################################

    def register_service(
        self,
        name: str,
        service
    ):

        self._services[name.lower()] = service

    def get_service(
        self,
        name: str
    ):

        return self._services.get(name.lower())

    ###########################################################################
    # Plugins
    ###########################################################################

    def register_plugin(
        self,
        name: str,
        plugin
    ):

        self._plugins[name.lower()] = plugin

    def get_plugin(
        self,
        name: str
    ):

        return self._plugins.get(name.lower())

    ###########################################################################
    # Helpers
    ###########################################################################

    def controllers(self):

        return self._controllers

    def skills(self):

        return self._skills

    def services(self):

        return self._services

    def plugins(self):

        return self._plugins