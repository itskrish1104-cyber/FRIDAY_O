"""
###############################################################################
#
# FRIDAY OS
#
# Assistant
#
# Central Brain
#
###############################################################################
"""

from __future__ import annotations

from core.brain.executor import Executor
from core.brain.parser import Parser
from core.brain.planner import Planner
from core.brain.registry import Registry
from core.brain.response import ResponseBuilder
from core.brain.context import ContextManager

from core.pipeline.ai_pipeline import AIPipeline

from core.memory.memory_service import MemoryService

from core.router.router import AIRouter

from core.ai.ai_manager import AIManager

from core.controllers.app_controller import AppController
from core.controllers.browser_controller import BrowserController
from core.controllers.file_controller import FileController

from core.tasks.task_engine import TaskEngine

from core.constants.controllers import Controller

from core.events.events import Event
from core.events.event_bus import EventBus


class Assistant:
    """
    Central brain of FRIDAY.

    Every request enters here.
    """

    ###########################################################################
    # Constructor
    ###########################################################################

    def __init__(self):

        self.context = ContextManager()

        self.memory = MemoryService()

        self.registry = Registry()

        self.events = EventBus()

        self.router = AIRouter()

        self.parser = Parser()

        self.planner = Planner()

        self.task_engine = TaskEngine()

        self.ai = AIManager()

        self.executor = Executor(
            self.registry
        )

        self.response = ResponseBuilder()

        self.ai_pipeline = AIPipeline(
          self.executor
)

        self._register_controllers()

    ###########################################################################
    # Register Controllers
    ###########################################################################

    def _register_controllers(self):

        self.registry.register_controller(
            Controller.APP,
            AppController()
        )

        self.registry.register_controller(
            Controller.FILE,
            FileController()
        )

        self.registry.register_controller(
            Controller.BROWSER,
            BrowserController()
        )

    ###########################################################################
    # Main Entry
    ###########################################################################

    def process(
        self,
        text: str,
    ) -> str:

        #######################################################################
        # Store Command
        #######################################################################

        self.context.set_last_command(text)

        self.memory.store(
            "last_command",
            text,
        )

        self.events.publish(
            Event(
                "command.received",
                {
                    "text": text
                }
            )
        )

        #######################################################################
        # Route Request
        #######################################################################

        decision = self.router.route(text)

        #######################################################################
        # AI Request
        #######################################################################

        if decision.use_ai:

         results = self.ai_pipeline.execute(text)

         if not results:

           return "I couldn't execute that request."

         response = self.response.build(
        results[-1]
    )

         return response

        #######################################################################
        # Parse
        #######################################################################

        intent = self.parser.parse(text)

        self.memory.store(
            "last_intent",
            intent,
        )

        self.events.publish(
            Event(
                "intent.parsed",
                {
                    "intent": intent
                }
            )
        )

        if not intent.valid:

            return "Sorry, I couldn't understand that."

        #######################################################################
        # Plan
        #######################################################################

        plan = self.planner.create_plan(intent)

        self.memory.store(
            "last_plan",
            plan,
        )

        self.events.publish(
            Event(
                "plan.created",
                {
                    "plan": plan
                }
            )
        )

        #######################################################################
        # Build Task Graph
        #######################################################################

        graph = self.task_engine.build_tasks(
            plan
        )

        self.events.publish(
            Event(
                "task_graph.created",
                {
                    "graph": graph
                }
            )
        )

        #######################################################################
        # Execute Tasks
        #######################################################################

        results = []

        for node in graph:

            self.events.publish(
                Event(
                    "task.started",
                    {
                        "task": node.task
                    }
                )
            )

            result = self.executor.execute(
                node.task
            )

            results.append(result)

            self.events.publish(
                Event(
                    "task.finished",
                    {
                        "task": node.task,
                        "result": result
                    }
                )
            )

        #######################################################################
        # Final Result
        #######################################################################

        result = results[-1]

        self.memory.store(
            "last_result",
            result,
        )

        self.memory.store(
            "last_target",
            plan.target,
        )

        self.events.publish(
            Event(
                "execution.finished",
                {
                    "results": results
                }
            )
        )

        #######################################################################
        # Build Response
        #######################################################################

        response = self.response.build(
            result
        )

        self.context.set_last_response(
            response
        )

        self.memory.store(
            "last_response",
            response,
        )

        self.events.publish(
            Event(
                "response.generated",
                {
                    "response": response
                }
            )
        )

        return response