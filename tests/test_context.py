from core.context import EngineContext

context = EngineContext.create()

print(type(context.event_bus).__name__)

print(type(context.data_hub).__name__)

print(type(context.scheduler).__name__)

print(type(context.registry).__name__)

print(type(context.performance).__name__)