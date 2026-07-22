"""
###############################################################################
#
# FRIDAY OS
#
# Website Resolver
#
###############################################################################
"""

from __future__ import annotations


class WebsiteResolver:

    KNOWN_WEBSITES = {
        "google": "https://google.com",
        "youtube": "https://youtube.com",
        "github": "https://github.com",
        "chatgpt": "https://chatgpt.com",
        "gmail": "https://mail.google.com",
        "reddit": "https://reddit.com",
        "linkedin": "https://linkedin.com",
        "facebook": "https://facebook.com",
        "instagram": "https://instagram.com",
        "twitter": "https://x.com",
        "x": "https://x.com",
        "netflix": "https://netflix.com",
        "amazon": "https://amazon.com",
        "stackoverflow": "https://stackoverflow.com",
        "wikipedia": "https://wikipedia.org",
    }

    ###########################################################################
    # Resolve
    ###########################################################################

    def resolve(
        self,
        target: str,
    ) -> str | None:

        target = target.lower().strip()

        #
        # Known websites
        #

        if target in self.KNOWN_WEBSITES:
            return self.KNOWN_WEBSITES[target]

        #
        # Domain provided
        #

        if "." in target:
            if target.startswith(("http://", "https://")):
                return target

            return f"https://{target}"

        return None