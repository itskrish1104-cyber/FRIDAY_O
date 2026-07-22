"""
###############################################################################
#
# FRIDAY OS
#
# File Service
#
###############################################################################
"""

from pathlib import Path

from core.models.result import Result
from core.filesystem.path_resolver import PathResolver


class FileService:

    ###########################################################################
    # Create Folder
    ###########################################################################

    def create_folder(
        self,
        folder_name: str,
        location: str | None = None,
    ) -> Result:

        try:

            base = PathResolver.resolve(location)

            folder = base / folder_name

            folder.mkdir(
                parents=True,
                exist_ok=True
            )

            return Result(
                success=True,
                message=f"Folder '{folder_name}' created.",
                data={
                    "path": str(folder)
                }
            )

        except Exception as e:

            return Result(
                success=False,
                message=str(e)
            )

    ###########################################################################
    # Create File
    ###########################################################################

    def create_file(
        self,
        file_name: str,
        location: str | None = None,
    ) -> Result:

        try:

            base = PathResolver.resolve(location)

            file = base / file_name

            file.touch(
                exist_ok=True
            )

            return Result(
                success=True,
                message=f"File '{file_name}' created.",
                data={
                    "path": str(file)
                }
            )

        except Exception as e:

            return Result(
                success=False,
                message=str(e)
            )