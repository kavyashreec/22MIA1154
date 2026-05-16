from fastapi import FastAPI

from notification_app_be.notifications import (
    get_top_notifications
)

from notification_app_be.middleware import (
    log_request_start,
    log_request_end
)

from logging_middleware.logger import Log

app = FastAPI()


@app.get("/")
async def home():

    return {
        "message": "Notification backend is running"
    }


@app.get("/notifications/top")
async def top_notifications(limit: int = 10):

    try:

        await log_request_start()

        notifications = await get_top_notifications(limit)

        await Log(
            "backend",
            "info",
            "controller",
            f"Returned top {limit} notifications"
        )

        await log_request_end()

        return {
            "count": len(notifications),
            "notifications": notifications
        }

    except Exception as error:

        await Log(
            "backend",
            "error",
            "controller",
            str(error)
        )

        return {
            "error": "Something went wrong"
        }