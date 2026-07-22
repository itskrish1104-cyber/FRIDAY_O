"""
###############################################################################
#
# FRIDAY OS
#
# File Controller
#
###############################################################################
"""

from __future__ import annotations

from core.filesystem.file_service import FileService


class FileController:

    ###########################################################################
    # Constructor
    ###########################################################################

    def __init__(self):

        self.files = FileService()

    ###########################################################################
    # Create Folder
    ###########################################################################

    def create_folder(
        self,
        target: str,
        **kwargs,
    ):

        location = kwargs.get("location", "Desktop")

        return self.files.create_folder(
            folder_name=target,
            location=location,
        )

    ###########################################################################
    # Create File
    ###########################################################################

    def create_file(
        self,
        target: str,
        **kwargs,
    ):

        location = kwargs.get("location", "Desktop")

        return self.files.create_file(
            file_name=target,
            location=location,
        )