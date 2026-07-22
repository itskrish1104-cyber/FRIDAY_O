"""
###############################################################################
#
# FRIDAY OS
#
# Context Manager
#
# Maintains the current working context of FRIDAY.
#
###############################################################################
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from typing import Any


###############################################################################
# Session Context
###############################################################################

@dataclass(slots=True)
class SessionContext:

    # Current session

    session_id: str = "default"

    created_at: datetime = field(
        default_factory=datetime.now
    )

    ###########################################################################
    # User
    ###########################################################################

    user_name: str = "User"

    preferred_language: str = "en"

    ###########################################################################
    # Conversation
    ###########################################################################

    last_command: str = ""

    last_response: str = ""

    ###########################################################################
    # Current State
    ###########################################################################

    current_application: str = ""

    current_window: str = ""

    current_file: str = ""

    current_directory: str = ""

    ###########################################################################
    # Runtime Memory
    ###########################################################################

    variables: dict[str, Any] = field(
        default_factory=dict
    )

    ###########################################################################
    # Task
    ###########################################################################

    active_task: str = ""

    ###########################################################################
    # Flags
    ###########################################################################

    internet_available: bool = True

    assistant_awake: bool = True


###############################################################################
# Context Manager
###############################################################################

class ContextManager:

    """
    Stores everything FRIDAY currently knows about
    the running session.
    """

    def __init__(self):

        self.context = SessionContext()

    ###########################################################################
    # Commands
    ###########################################################################

    def set_last_command(
        self,
        command: str,
    ):

        self.context.last_command = command

    def get_last_command(self):

        return self.context.last_command

    ###########################################################################
    # Responses
    ###########################################################################

    def set_last_response(
        self,
        response: str,
    ):

        self.context.last_response = response

    def get_last_response(self):

        return self.context.last_response

    ###########################################################################
    # Current Application
    ###########################################################################

    def set_current_application(
        self,
        app: str,
    ):

        self.context.current_application = app

    def get_current_application(self):

        return self.context.current_application

    ###########################################################################
    # Variables
    ###########################################################################

    def remember(
        self,
        key: str,
        value: Any,
    ):

        self.context.variables[key] = value

    def recall(
        self,
        key: str,
        default=None,
    ):

        return self.context.variables.get(
            key,
            default
        )

    ###########################################################################
    # Reset
    ###########################################################################

    def clear(self):

        self.context = SessionContext()