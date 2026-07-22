from core.engine import Engine

engine = Engine()

print("Running:", engine.running)

engine.start()

print("Running:", engine.running)

print(engine.snapshot())

engine.stop()

print("Running:", engine.running)