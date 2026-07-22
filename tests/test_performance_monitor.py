from core.performance_monitor import performance_monitor

performance_monitor.add_frame(16)

performance_monitor.add_frame(17)

performance_monitor.add_render(6)

performance_monitor.event_published()

print(

    performance_monitor.snapshot()

)