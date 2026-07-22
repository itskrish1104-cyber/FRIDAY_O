from core.service_registry import service_registry


class DummyService:

    pass


service_registry.register(

    "dummy",

    DummyService(),

)

print(

    service_registry.names()

)

print(

    service_registry.get(

        "dummy"

    )

)