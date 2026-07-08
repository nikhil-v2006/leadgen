import schedule
import time
from main import run_project
from config import SCHEDULE_TIME


def start_scheduler(schedule_time=SCHEDULE_TIME):

    schedule.every().day.at(schedule_time).do(run_project)

    print(f"Scheduler started. Running every day at {schedule_time}.")

    while True:
        schedule.run_pending()
        time.sleep(1)


if __name__ == "__main__":
    start_scheduler()