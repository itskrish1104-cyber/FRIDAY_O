"""
===============================================================================

FRIDAY OS

Logger

Central logging system.

===============================================================================
"""

from __future__ import annotations

import logging
import os
from datetime import datetime


class Logger:

    ###########################################################################
    # Constructor
    ###########################################################################

    def __init__(self):

        #
        # Log Directory
        #

        self.log_directory = "logs"

        os.makedirs(
            self.log_directory,
            exist_ok=True,
        )

        #
        # Log File
        #

        timestamp = datetime.now().strftime(
            "%Y-%m-%d_%H-%M-%S"
        )

        logfile = os.path.join(
            self.log_directory,
            f"friday_{timestamp}.log",
        )

        #
        # Python Logger
        #

        self.logger = logging.getLogger(
            "FRIDAY_OS"
        )

        self.logger.setLevel(
            logging.DEBUG
        )

        #
        # Prevent duplicate handlers
        #

        if self.logger.handlers:
            return

        #
        # File Handler
        #

        file_handler = logging.FileHandler(
            logfile,
            encoding="utf-8",
        )

        file_handler.setLevel(
            logging.DEBUG
        )

        #
        # Console Handler
        #

        console_handler = logging.StreamHandler()

        console_handler.setLevel(
            logging.INFO
        )

        #
        # Formatter
        #

        formatter = logging.Formatter(

            "[%(asctime)s] "

            "[%(levelname)s] "

            "%(message)s",

            "%H:%M:%S",

        )

        file_handler.setFormatter(
            formatter
        )

        console_handler.setFormatter(
            formatter
        )

        self.logger.addHandler(
            file_handler
        )

        self.logger.addHandler(
            console_handler
        )

        self.info(
            "Logger Initialized"
        )

    ###########################################################################
    # Info
    ###########################################################################

    def info(
        self,
        message,
    ):

        self.logger.info(
            message
        )

    ###########################################################################
    # Warning
    ###########################################################################

    def warning(
        self,
        message,
    ):

        self.logger.warning(
            message
        )

    ###########################################################################
    # Error
    ###########################################################################

    def error(
        self,
        message,
    ):

        self.logger.error(
            message
        )

    ###########################################################################
    # Debug
    ###########################################################################

    def debug(
        self,
        message,
    ):

        self.logger.debug(
            message
        )

    ###########################################################################
    # Critical
    ###########################################################################

    def critical(
        self,
        message,
    ):

        self.logger.critical(
            message
        )

    ###########################################################################
    # Exception
    ###########################################################################

    def exception(
        self,
        message,
    ):

        self.logger.exception(
            message
        )