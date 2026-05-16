from apscheduler.schedulers.blocking import BlockingScheduler
from datetime import datetime

scheduler = BlockingScheduler()


def scheduled_task():

    print("Scheduler running at:", datetime.now())


scheduler.add_job(
    scheduled_task,
    "interval",
    minutes=1
)

print("Scheduler started...")

scheduler.start()