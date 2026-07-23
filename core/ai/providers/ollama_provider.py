"""
###############################################################################
#
# FRIDAY OS
#
# Ollama Provider
#
###############################################################################
"""

from __future__ import annotations

import os

import ollama

from dotenv import load_dotenv

from core.ai.base_provider import BaseAIProvider


load_dotenv()


class OllamaProvider(BaseAIProvider):

    ###########################################################################
    # Constructor
    ###########################################################################

    def __init__(self):

        self.model = os.getenv(
            "OLLAMA_MODEL",
            "llama3.2:latest",
        )

    ###########################################################################
    # Chat
    ###########################################################################

    def chat(
        self,
        prompt: str,
    ) -> str:

        response = ollama.chat(

            model=self.model,

            messages=[

                {
                    "role": "user",
                    "content": prompt,
                }

            ],

        )

        return response["message"]["content"]