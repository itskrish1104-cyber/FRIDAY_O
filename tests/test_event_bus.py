from core.event_bus import event_bus


def telemetry(data):

    print("Telemetry:", data)


def reactor(data):

    print("Reactor:", data)


event_bus.subscribe("cpu.changed", telemetry)

event_bus.subscribe("cpu.changed", reactor)

event_bus.publish(

    "cpu.changed",

    {

        "cpu": 17.8,

    },

)