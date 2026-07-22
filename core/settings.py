"""
===============================================================================

FRIDAY OS

Settings Manager

Loads and saves all user configuration.

===============================================================================
"""

from __future__ import annotations

import json
import os
from copy import deepcopy


class Settings:

    ###########################################################################
    # Constructor
    ###########################################################################

    def __init__(self):

        self.directory = "config"

        self.file = os.path.join(
            self.directory,
            "settings.json",
        )

        self.defaults = {

            ###################################################################
            # Application
            ###################################################################

            "application": {

                "first_launch": True,

                "check_updates": True,

                "start_fullscreen": False,

                "restore_session": True,

                "language": "en",

            },

            ###################################################################
            # Theme
            ###################################################################

            "Theme": {

                "mode": "dark",

                "accent": "#00D9FF",

                "animations": True,

                "blur": True,

                "fps": 60,

            },

            ###################################################################
            # Voice
            ###################################################################

            "voice": {

                "enabled": True,

                "wake_word": "friday",

                "voice_name": "default",

                "volume": 100,

                "speed": 1.0,

            },

            ###################################################################
            # AI
            ###################################################################

            "ai": {

                "provider": "ollama",

                "model": "llama3",

                "temperature": 0.7,

                "memory": True,

                "internet": True,

            },

            ###################################################################
            # VS Code
            ###################################################################

            "vscode": {

                "path": "",

                "auto_open": True,

            },

            ###################################################################
            # Terminal
            ###################################################################

            "terminal": {

                "shell": "zsh",

                "auto_clear": False,

            },

            ###################################################################
            # Window
            ###################################################################

            "window": {

                "width": 1700,

                "height": 950,

                "x": 100,

                "y": 100,

                "maximized": False,

            }

        }

        self.data = deepcopy(self.defaults)

    ###########################################################################
    # Load
    ###########################################################################

    def load(self):

        os.makedirs(
            self.directory,
            exist_ok=True,
        )

        if not os.path.exists(self.file):

            self.save()

            return

        try:

            with open(
                self.file,
                "r",
                encoding="utf-8",
            ) as file:

                self.data = json.load(file)

        except Exception:

            self.data = deepcopy(
                self.defaults
            )

            self.save()

    ###########################################################################
    # Save
    ###########################################################################

    def save(self):

        with open(
            self.file,
            "w",
            encoding="utf-8",
        ) as file:

            json.dump(
                self.data,
                file,
                indent=4,
            )

    ###########################################################################
    # Get
    ###########################################################################

    def get(self, *keys):

        current = self.data

        for key in keys:

            current = current[key]

        return current

    ###########################################################################
    # Set
    ###########################################################################

    def set(self, value, *keys):

        current = self.data

        for key in keys[:-1]:

            current = current[key]

        current[keys[-1]] = value

        self.save()

    ###########################################################################
    # Reset
    ###########################################################################

    def reset(self):

        self.data = deepcopy(
            self.defaults
        )

        self.save()

    ###########################################################################
    # Dictionary
    ###########################################################################

    def dictionary(self):

        return self.data