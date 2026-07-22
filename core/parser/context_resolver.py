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
    Resolves references such as:

        it
        there
        here
        that folder
        that file
        same place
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
    ):

        item_type = intent.parameters.get("type")

        if item_type == "folder":

            self.last_folder = intent.target

            self.last_location = intent.parameters.get("location")

        elif item_type == "file":

            self.last_file = intent.target

    ###########################################################################
    # Resolve
    ###########################################################################

    def resolve(
        self,
        intent: Intent,
    ) -> Intent:

        location = intent.parameters.get("location")

        if location in (
            "it",
            "there",
            "same place",
            "that folder",
        ):

            if self.last_folder:

                if self.last_location:

                    location = (
                        f"{self.last_location}/{self.last_folder}"
                    )

                else:

                    location = self.last_folder

                intent.parameters["location"] = location

        return intent