"""
===============================================================================

FRIDAY OS V6

Application Entry Point

===============================================================================
"""

from __future__ import annotations

from core.application import Application


def main():

    application = Application()

    return application.start()


if __name__ == "__main__":

    raise SystemExit(main())