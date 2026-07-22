"""
###############################################################################
#
# FRIDAY OS
#
# App Discovery
#
###############################################################################
"""

from __future__ import annotations

from difflib import get_close_matches
from pathlib import Path


class AppDiscovery:

    ###########################################################################
    # Constructor
    ###########################################################################

    def __init__(self):

        self._cache = {}

        self.refresh()

    ###########################################################################
    # Refresh Cache
    ###########################################################################

    def refresh(self):

        self._cache.clear()

        search_paths = [
            Path("/Applications"),
            Path.home() / "Applications",
        ]

        for directory in search_paths:

            if not directory.exists():
                continue

            for app in directory.glob("*.app"):

                self._cache[app.stem.lower()] = app.stem

    ###########################################################################
    # Find Application
    ###########################################################################

    def find(
        self,
        name: str,
    ):

        name = name.lower().strip()

        #
        # Exact match
        #

        if name in self._cache:

            return self._cache[name]

        #
        # Partial match
        #

        for app in self._cache:

            if name in app:

                return self._cache[app]

        #
        # Reverse partial match
        #

        for app in self._cache:

            if app in name:

                return self._cache[app]

        #
        # Fuzzy match
        #

        matches = get_close_matches(
            name,
            self._cache.keys(),
            n=1,
            cutoff=0.55,
        )

        if matches:

            return self._cache[matches[0]]

        return None

    ###########################################################################
    # Installed Applications
    ###########################################################################

    def installed_apps(self):

        return sorted(self._cache.values())