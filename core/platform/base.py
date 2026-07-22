"""
###############################################################################
#
# FRIDAY OS
#
# Base Platform
#
###############################################################################
"""

from __future__ import annotations

from abc import ABC, abstractmethod


class BasePlatform(ABC):

    ###########################################################################
    # Applications
    ###########################################################################

    @abstractmethod
    def open_application(self, app_name: str):
        ...

    @abstractmethod
    def close_application(self, app_name: str):
        ...

    ###########################################################################
    # Browser
    ###########################################################################

    @abstractmethod
    def open_website(self, target: str):
        ...

    @abstractmethod
    def search_web(self, query: str):
        ...

    ###########################################################################
    # Files
    ###########################################################################

    @abstractmethod
    def create_folder(self, folder_name: str, location: str):
        ...

    @abstractmethod
    def create_file(self, file_name: str, location: str):
        ...