"""
###############################################################################
#
# FRIDAY OS
#
# Target Resolver
#
###############################################################################
"""

from __future__ import annotations

from core.discovery.app_discovery import AppDiscovery
from core.resolver.website_resolver import WebsiteResolver


class TargetResolver:

    def __init__(self):

        self.apps = AppDiscovery()
        self.websites = WebsiteResolver()

    ###########################################################################
    # Is Application
    ###########################################################################

    def resolve_app(
        self,
        target: str,
    ):

        return self.apps.find(target)

    ###########################################################################
    # Is Website
    ###########################################################################

    def resolve_website(
        self,
        target: str,
    ):

        return self.websites.resolve(target)