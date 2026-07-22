"""
###############################################################################
#
# Platform Manager
#
###############################################################################
"""

import platform

from core.platform.macos import MacOSPlatform


class PlatformManager:

    @staticmethod
    def get_platform():

        system = platform.system()

        if system == "Darwin":
            return MacOSPlatform()

        raise NotImplementedError(
            f"{system} not supported yet."
        )