"""
###############################################################################
#
# FRIDAY OS
#
# Browser Controller
#
###############################################################################
"""

from __future__ import annotations

from core.models.result import Result
from core.platform.platform_manager import PlatformManager


class BrowserController:

    def __init__(self):

        self.platform = PlatformManager.get_platform()

    ###########################################################################
    # Open Website
    ###########################################################################

    def open(
        self,
        target: str,
        **kwargs,
    ) -> Result:

        return self.platform.open_website(target)

    ###########################################################################
    # Search Web
    ###########################################################################

    def search(
        self,
        target: str,
        **kwargs,
    ) -> Result:

        return self.platform.search_web(target)