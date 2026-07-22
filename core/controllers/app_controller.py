"""
###############################################################################
#
# FRIDAY OS
#
# Application Controller
#
###############################################################################
"""

from core.platform.platform_manager import PlatformManager


class AppController:

    def __init__(self):

        self.platform = PlatformManager.get_platform()

    def open(self, app_name: str):

        return self.platform.open_application(app_name)

    def close(self, app_name: str):

        return self.platform.close_application(app_name)