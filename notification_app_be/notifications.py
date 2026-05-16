import httpx
import os

from dotenv import load_dotenv

from notification_app_be.utils import calculate_priority
from logging_middleware.logger import Log

load_dotenv()

BASE_URL = os.getenv("BASE_URL")
AUTH_TOKEN = os.getenv("AUTH_TOKEN")


async def fetch_notifications():

    url = f"{BASE_URL}/notifications"

    headers = {
        "Authorization": f"Bearer {AUTH_TOKEN}"
    }

    try:

        await Log(
            "backend",
            "info",
            "api",
            "Fetching notifications from evaluation server"
        )

        async with httpx.AsyncClient() as client:

            response = await client.get(
                url,
                headers=headers,
                timeout=10
            )

            response.raise_for_status()

            data = response.json()

            notifications = data.get(
                "notifications",
                []
            )

            if not notifications:

                await Log(
                    "backend",
                    "warn",
                    "service",
                    "No notifications received from external API"
                )

                return []

            await Log(
                "backend",
                "info",
                "service",
                f"Fetched {len(notifications)} notifications successfully"
            )

            return notifications

    except httpx.HTTPStatusError as error:

        await Log(
            "backend",
            "error",
            "service",
            f"HTTP error while fetching notifications: {str(error)}"
        )

        return []

    except Exception as error:

        await Log(
            "backend",
            "error",
            "service",
            f"Unexpected error while fetching notifications: {str(error)}"
        )

        return []


async def get_top_notifications(limit=10):

    notifications = await fetch_notifications()

    sorted_notifications = sorted(
        notifications,
        key=calculate_priority,
        reverse=True
    )

    top_notifications = sorted_notifications[:limit]

    await Log(
        "backend",
        "info",
        "service",
        f"Returning top {len(top_notifications)} notifications"
    )

    return top_notifications