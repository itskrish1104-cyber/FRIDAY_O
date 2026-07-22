"""
###############################################################################
#
# FRIDAY OS
#
# Resolver Engine
#
###############################################################################
"""

from __future__ import annotations

from core.resolver.resolved_target import ResolvedTarget
from core.resolver.target_resolver import TargetResolver


class ResolverEngine:

    ###########################################################################
    # Constructor
    ###########################################################################

    def __init__(self):

        self.targets = TargetResolver()

    ###########################################################################
    # Resolve
    ###########################################################################

    def resolve(
        self,
        target: str,
    ) -> ResolvedTarget:

        if self.targets.resolve_app(target):

            return ResolvedTarget(
                kind="application",
                value=target,
            )

        if self.targets.resolve_website(target):

            return ResolvedTarget(
                kind="website",
                value=target,
            )

        return ResolvedTarget(
            kind="text",
            value=target,
        )