import time

from core.scheduler import scheduler


def hello():

    print("Tick")


scheduler.every(

    "demo",

    1.0,

    hello,

)

scheduler.start()

time.sleep(5)

scheduler.stop()