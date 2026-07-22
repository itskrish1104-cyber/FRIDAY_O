"""
###############################################################################
#
# FRIDAY OS
#
# macOS Platform
#
###############################################################################
"""

from __future__ import annotations

import subprocess
import urllib.parse
from pathlib import Path

from core.discovery.app_discovery import AppDiscovery
from core.models.result import Result
from core.platform.base import BasePlatform


class MacOSPlatform(BasePlatform):

    ###########################################################################
    # Common aliases
    ###########################################################################

    APP_ALIASES = {
        "chrome": "Google Chrome",
        "google": "Google Chrome",
        "google chrome": "Google Chrome",

        "spotify": "Spotify",

        "vscode": "Visual Studio Code",
        "vs code": "Visual Studio Code",
        "visual studio code": "Visual Studio Code",

        "finder": "Finder",
        "terminal": "Terminal",
        "safari": "Safari",

        "calculator": "Calculator",
        "preview": "Preview",
        "textedit": "TextEdit",
    }

    ###########################################################################
    # Constructor
    ###########################################################################

    def __init__(self):

        self.discovery = AppDiscovery()

    ###########################################################################
    # Resolve Application
    ###########################################################################

    def _resolve_app(
        self,
        app_name: str,
    ):

        app_name = app_name.lower().strip()

        app = self.APP_ALIASES.get(app_name)

        if app:
            return app

        return self.discovery.find(app_name)

    ###########################################################################
    # Open Application
    ###########################################################################

    def open_application(
        self,
        app_name: str,
    ):

        app = self._resolve_app(app_name)

        if app is None:

            return Result(
                success=False,
                message=f"Application '{app_name}' not found."
            )

        try:

            subprocess.Popen(
                [
                    "open",
                    "-a",
                    app,
                ]
            )

            return Result(
                success=True,
                message=f"Opening {app}..."
            )

        except Exception as e:

            return Result(
                success=False,
                message=str(e),
            )

    ###########################################################################
    # Close Application
    ###########################################################################

    def close_application(
        self,
        app_name: str,
    ):

        app = self._resolve_app(app_name)

        if app is None:

            return Result(
                success=False,
                message=f"Application '{app_name}' not found."
            )

        try:

            subprocess.run(
                [
                    "pkill",
                    "-f",
                    app,
                ]
            )

            return Result(
                success=True,
                message=f"Closed {app}."
            )

        except Exception as e:

            return Result(
                success=False,
                message=str(e),
            )

    ###########################################################################
    # Create Folder
    ###########################################################################

    def create_folder(
        self,
        folder_name: str,
        location: str,
    ):

        try:

            folder = Path(location) / folder_name

            folder.mkdir(
                parents=True,
                exist_ok=True,
            )

            return Result(
                success=True,
                message=f"Created folder '{folder_name}'."
            )

        except Exception as e:

            return Result(
                success=False,
                message=str(e),
            )

    ###########################################################################
    # Create File
    ###########################################################################

    def create_file(
        self,
        file_name: str,
        location: str,
    ):

        try:

            file = Path(location) / file_name

            file.touch(
                exist_ok=True,
            )

            return Result(
                success=True,
                message=f"Created file '{file_name}'."
            )

        except Exception as e:

            return Result(
                success=False,
                message=str(e),
            )

    ###########################################################################
    # Open Website
    ###########################################################################

    def open_website(
        self,
        target: str,
    ):

        websites = {
            "google": "https://google.com",
            "youtube": "https://youtube.com",
            "github": "https://github.com",
            "chatgpt": "https://chatgpt.com",
            "gmail": "https://mail.google.com",
            "linkedin": "https://linkedin.com",
            "instagram": "https://instagram.com",
            "facebook": "https://facebook.com",
            "twitter": "https://x.com",
            "x": "https://x.com",
            "reddit": "https://reddit.com",
        }

        target = target.lower().strip()

        url = websites.get(target)

        if url is None:

            if target.startswith("http://") or target.startswith("https://"):

                url = target

            else:

                url = f"https://{target}"

        try:

            subprocess.Popen(
                [
                    "open",
                    url,
                ]
            )

            return Result(
                success=True,
                message=f"Opening {url}",
            )

        except Exception as e:

            return Result(
                success=False,
                message=str(e),
            )

    ###########################################################################
    # Search Web
    ###########################################################################

    def search_web(
        self,
        query: str,
    ):

        url = (
            "https://www.google.com/search?q="
            + urllib.parse.quote_plus(query)
        )

        try:

            subprocess.Popen(
                [
                    "open",
                    url,
                ]
            )

            return Result(
                success=True,
                message="Searching Google...",
            )

        except Exception as e:

            return Result(
                success=False,
                message=str(e),
            )

    ###########################################################################
    # Refresh Discovery Cache
    ###########################################################################

    def refresh_app_cache(self):

        self.discovery.refresh()

        return Result(
            success=True,
            message="Application cache refreshed.",
        )

    ###########################################################################
    # Installed Applications
    ###########################################################################

    def installed_applications(self):

        return self.discovery.installed_apps()