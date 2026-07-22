"""
===============================================================================

FRIDAY OS V6

Main Window

Permanent application shell.

Every major screen is hosted inside the Scene Stack.

===============================================================================
"""

from __future__ import annotations

from PySide6.QtCore import Qt
from ui.boot.boot_page import BootPage


from PySide6.QtWidgets import (
    QFrame,
    QHBoxLayout,
    QLabel,
    QSizePolicy,
    QStackedWidget,
    QVBoxLayout,
    QWidget,
)

from ui.v6.window.base_window import BaseWindow

# -------------------------------------------------------------------------
# Current Pages
# -------------------------------------------------------------------------

from ui.presentation.presentation_page import PresentationPage
from ui.scenes.home.home_scene import HomeScene


class MainWindow(BaseWindow):

    ###########################################################################
    # Constructor
    ###########################################################################

    def __init__(self):

        super().__init__()

        self.setWindowTitle("FRIDAY OS V6")

        self.resize(

            1700,

            950,

        )

        self.setMinimumSize(

            1400,

            800,

        )

        ###############################################################

        self.sidebar = None

        self.workspace = None

        self.topbar = None

        self.scene_stack = None

        self.boot_page = None

        self.presentation_page = None

        self.home_scene = None

        ###############################################################

        self._build()

    ###########################################################################
    # Build
    ###########################################################################

    def _build(self):

        ###############################################################
        # Root
        ###############################################################

        root = QHBoxLayout()

        root.setContentsMargins(

            0,

            0,

            0,

            0,

        )

        root.setSpacing(0)

        ###############################################################
        # Sidebar
        ###############################################################

        self.sidebar = self._create_sidebar()

        ###############################################################
        # Workspace
        ###############################################################

        self.workspace = QWidget()

        workspace_layout = QVBoxLayout(

            self.workspace

        )

        workspace_layout.setContentsMargins(

            0,

            0,

            0,

            0,

        )

        workspace_layout.setSpacing(0)

        ###############################################################
        # Top Bar
        ###############################################################

        self.topbar = self._create_topbar()

        ###############################################################
        # Scene Stack
        ###############################################################

        self.scene_stack = QStackedWidget()

        self.scene_stack.setObjectName(

            "SceneStack"

        )

        ###############################################################
        # Pages
        ###############################################################

        #
        # Boot Page
        # (Temporary placeholder until Boot UI is built)
        #

        self.boot_page = BootPage()

        ###############################################################

        self.home_scene = HomeScene()

        self.presentation_page = PresentationPage()

        ###############################################################
        # Register Pages
        ###############################################################

        self.scene_stack.addWidget(
        

            self.presentation_page

        )

        self.scene_stack.addWidget(

            self.boot_page

)

        self.scene_stack.addWidget(

            self.home_scene

        )

        ###############################################################
        # Assemble Workspace
        ###############################################################

        workspace_layout.addWidget(

            self.topbar

        )

        workspace_layout.addWidget(

            self.scene_stack,

            1,

        )

        ###############################################################
        # Assemble Window
        ###############################################################

        root.addWidget(

            self.sidebar

        )

        root.addWidget(

            self.workspace,

            1,

        )

        self.body().addLayout(

            root

        )

        ###############################################################
        # Default
        ###############################################################

        self.show_presentation()

    ###########################################################################
    # Sidebar
    ###########################################################################

    def _create_sidebar(self):

        frame = QFrame()

        frame.setObjectName(

            "Sidebar"

        )

        frame.setFixedWidth(90)

        layout = QVBoxLayout(frame)

        layout.setContentsMargins(

            10,

            20,

            10,

            20,

        )

        layout.setSpacing(20)

        ###############################################################

        logo = QLabel("⚡")

        logo.setAlignment(Qt.AlignCenter)

        logo.setStyleSheet("""
font-size:28px;
color:#00F5FF;
background:transparent;
""")

        layout.addStretch()

        return frame

    ###########################################################################
    # Top Bar
    ###########################################################################

    def _create_topbar(self):

        frame = QFrame()

        frame.setObjectName(

            "TopBar"

        )

        frame.setFixedHeight(72)

        layout = QHBoxLayout(frame)

        layout.setContentsMargins(

            24,

            0,

            24,

            0,

        )

        ###############################################################

        title = QLabel(

            "FRIDAY OS V6"

        )

        layout.addWidget(title)

        layout.addStretch()

        return frame

    ###########################################################################
    # Boot Placeholder
    ###########################################################################


        #############################################################
    
    ###########################################################################
    # Navigation
    ###########################################################################

    def show_boot(self):
        """
        Display the boot page.
        """

        if self.scene_stack is not None:

            self.scene_stack.setCurrentWidget(

                self.boot_page

            )

    ###########################################################################
    # Home
    ###########################################################################

    def show_home(self):
        """
        Display the Home Scene.
        """
        if self.scene_stack is not None:

           self.scene_stack.setCurrentWidget(

               self.home_scene

        )

    ###########################################################################
    # Current Page
    ###########################################################################

    def current_page(self):

        return self.scene_stack.currentWidget()

    ###########################################################################
    # API
    ###########################################################################

    def home_scene_widget(self):

        return self.home_scene

    ###########################################################################
    # API
    ###########################################################################

    def boot_page_widget(self):

        return self.boot_page

    ###########################################################################
    # API
    ###########################################################################

    def sidebar_widget(self):

        return self.sidebar

    ###########################################################################
    # API
    ###########################################################################

    def workspace_widget(self):

        return self.workspace

    ###########################################################################
    # API
    ###########################################################################

    def topbar_widget(self):

        return self.topbar

    ###########################################################################
    # API
    ###########################################################################

    def stack_widget(self):

        return self.scene_stack

    ###########################################################################
    # Future Navigation
    ###########################################################################

    def add_page(

        self,

        page: QWidget,

    ):

        """
        Register a future page
        (Projects, Settings, Forge Studio, etc.)
        """

        self.scene_stack.addWidget(

            page

        )

    ###########################################################################
    # Future Navigation
    ###########################################################################

    def show_page(

        self,

        page: QWidget,

    ):

        """
        Display any registered page.
        """

        self.scene_stack.setCurrentWidget(

            page

        )

    ###########################################################################
    # Window Ready
    ###########################################################################

    def initialize(self):

        """
        Reserved for future initialization.

        BootManager will call this.
        """

        pass

    ###########################################################################
    # Shutdown
    ###########################################################################

    def shutdown(self):

        """
        Reserved for future shutdown.

        ServiceManager will call this.
        """

        pass

    ###########################################################################
    # Theme Refresh
    ###########################################################################

    def refresh_theme(self):

        """
        Future theme reload support.
        """

        self.update()

    ###########################################################################
    # Resize
    ###########################################################################

    def resizeEvent(

        self,

        event,

    ):

        super().resizeEvent(event)

    ###########################################################################
    # Show
    ###########################################################################

    def showEvent(

        self,

        event,

    ):

        super().showEvent(event)

    ###########################################################################
    # Close
    ###########################################################################

    def closeEvent(

        self,

        event,

    ):

        super().closeEvent(event)


 ###########################################################################
# Presentation
###########################################################################

    def show_presentation(self):
        """
         Display the Presentation Page.
        """

        if self.scene_stack is not None:

             self.scene_stack.setCurrentWidget(

               self.presentation_page

        )
        
###########################################################################
# API
###########################################################################

    def presentation_page_widget(self):

       return self.presentation_page