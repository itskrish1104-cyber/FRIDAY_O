"""
###############################################################################
#
# FRIDAY OS
#
# Entity Extractor
#
###############################################################################
"""

from __future__ import annotations


class EntityExtractor:

    ###########################################################################
    # Constructor
    ###########################################################################

    def __init__(self):

        self.locations = {
            "desktop": "Desktop",
            "documents": "Documents",
            "downloads": "Downloads",
            "pictures": "Pictures",
            "music": "Music",
            "movies": "Movies",
            "home": "Home",
        }

    ###########################################################################
    # Extract
    ###########################################################################

    def extract(
        self,
        text: str,
    ):

        words = text.split()

        target_words = []

        parameters = {}

        skip = False

        for i, word in enumerate(words):

            if skip:
                skip = False
                continue

            ###############################################################
            # Location
            ###############################################################

            if word in ("on", "in"):

                if i + 1 < len(words):

                    location = words[i + 1].lower()

                    if location in self.locations:

                        parameters["location"] = self.locations[location]

                        skip = True

                        continue

            ###############################################################
            # Ignore helper words
            ###############################################################

            if word in {
                "called",
                "named",
                "folder",
                "file",
            }:

                continue

            target_words.append(word)

        target = " ".join(target_words).strip()

        return target, parameters