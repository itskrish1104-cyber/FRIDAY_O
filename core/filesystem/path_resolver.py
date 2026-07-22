"""
###############################################################################
#
# FRIDAY OS
#
# Path Resolver
#
###############################################################################
"""

from pathlib import Path


class PathResolver:

    SPECIAL_FOLDERS = {
        "desktop": Path.home() / "Desktop",
        "downloads": Path.home() / "Downloads",
        "documents": Path.home() / "Documents",
        "music": Path.home() / "Music",
        "pictures": Path.home() / "Pictures",
        "movies": Path.home() / "Movies",
        "home": Path.home(),
    }

    @classmethod
    def resolve(cls, location: str | None):

        if not location:
            return Path.cwd()

        location = location.strip().lower()

        if location in cls.SPECIAL_FOLDERS:
            return cls.SPECIAL_FOLDERS[location]

        return Path(location).expanduser()