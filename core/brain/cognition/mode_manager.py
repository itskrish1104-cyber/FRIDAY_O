"""
###############################################################################
#
# FRIDAY OS
#
# Mode Manager
#
# Detects which capabilities should be activated for a request.
#
###############################################################################
"""

from __future__ import annotations

from dataclasses import dataclass, field

from enum import Enum


###############################################################################
# Capability
###############################################################################

class Capability(Enum):

    GENERAL = "general"

    PROGRAMMING = "programming"

    MATHEMATICS = "mathematics"

    RESEARCH = "research"

    EDUCATION = "education"

    WRITING = "writing"

    PRODUCTIVITY = "productivity"

    SUPPORT = "support"

    CREATIVE = "creative"

    ARTIST_3D = "artist_3d"

    AUTOMATION = "automation"


###############################################################################
# Detection Result
###############################################################################

@dataclass(slots=True)
class ModeResult:

    capabilities: list[Capability] = field(default_factory=list)

    confidence: float = 0.0


###############################################################################
# Mode Manager
###############################################################################

class ModeManager:

    """
    Detect which expert capabilities FRIDAY should activate.
    """

    ###########################################################################
    # Constructor
    ###########################################################################

    def __init__(self):

        self._keywords = {

            Capability.PROGRAMMING: {

                "python",
                "java",
                "cpp",
                "c++",
                "javascript",
                "code",
                "coding",
                "program",
                "algorithm",
                "bug",
                "debug",
                "compile",
                "function",
                "class",
                "api",
                "github",

            },

            Capability.MATHEMATICS: {

                "solve",
                "equation",
                "integral",
                "matrix",
                "algebra",
                "geometry",
                "trigonometry",
                "math",
                "calculate",

            },

            Capability.RESEARCH: {

                "research",
                "find",
                "latest",
                "news",
                "internet",
                "google",
                "web",
                "search",

            },

            Capability.EDUCATION: {

                "teach",
                "explain",
                "understand",
                "chapter",
                "lesson",
                "notes",

            },

            Capability.WRITING: {

                "essay",
                "email",
                "letter",
                "story",
                "rewrite",
                "grammar",

            },

            Capability.PRODUCTIVITY: {

                "schedule",
                "calendar",
                "todo",
                "plan",
                "organize",

            },

            Capability.SUPPORT: {

                "sad",
                "stressed",
                "anxious",
                "worried",
                "confused",
                "lonely",

            },

            Capability.CREATIVE: {

                "design",
                "idea",
                "creative",
                "logo",
                "art",

            },

            Capability.ARTIST_3D: {

                "blender",
                "3d",
                "model",
                "render",
                "texture",
                "mesh",
                "rig",
                "animation",

            },

            Capability.AUTOMATION: {

                "automate",
                "workflow",
                "trigger",
                "macro",

            },

        }

    ###########################################################################
    # Detect
    ###########################################################################

    def detect(

        self,

        text: str,

    ) -> ModeResult:

        text = text.lower()

        detected = []

        for capability, keywords in self._keywords.items():

            if any(word in text for word in keywords):

                detected.append(capability)

        if not detected:

            detected.append(Capability.GENERAL)

        confidence = min(

            1.0,

            0.50 + (0.10 * len(detected))

        )

        return ModeResult(

            capabilities=detected,

            confidence=confidence,

        )