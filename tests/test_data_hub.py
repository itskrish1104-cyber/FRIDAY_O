from core.data_hub import data_hub
from core.event_bus import event_bus


def cpu_changed(value):

    print("CPU Updated:", value)


event_bus.subscribe(

    "cpu.changed",

    cpu_changed,

)

data_hub.set(

    "cpu",

    18.4,

)

print(

    data_hub.snapshot()

)