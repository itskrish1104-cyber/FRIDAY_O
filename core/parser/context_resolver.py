"""
###############################################################################
#
# FRIDAY OS
#
# Context Resolver
#
###############################################################################
"""

from __future__ import annotations

from core.models.intent import Intent


class ContextResolver:

    """
    Resolves contextual references such as:

        it
        there
        same place
        that folder
        that file
    """

    ###########################################################################
    # Constructor
    ###########################################################################

    def __init__(self):

        self.last_folder = None
        self.last_file = None
        self.last_location = None

    ###########################################################################
    # Update Context
    ###########################################################################

    def update(
        self,
        intent: Intent,
    ) -> None:

        item_type = intent.parameters.get("type")

        if item_type == "folder":

            self.last_folder = intent.target

            self.last_location = intent.parameters.get("location")

        elif item_type == "file":

            self.last_file = intent.target

    ###########################################################################
    # Resolve Intent
    ###########################################################################

    def resolve(
        self,
        intent: Intent,
    ) -> Intent:

        target = intent.target.lower()

        if target in ("it", "that folder"):

            if self.last_folder:

                intent.target = self.last_folder

        elif target == "that file":

            if self.last_file:

                intent.target = self.last_file

        location = intent.parameters.get("location")

        if isinstance(location, str):

            location = location.lower()

            if location in (

                "there",

                "same place",

                "it",

            ):

                if self.last_location:

                    intent.parameters["location"] = self.last_location

        return intent