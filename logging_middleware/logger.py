import httpx
import os
from dotenv import load_dotenv

load_dotenv()

BASE_URL = os.getenv("BASE_URL")
AUTH_TOKEN = os.getenv("AUTH_TOKEN")


async def Log(stack, level, package, message):

    url = f"{BASE_URL}/logs"

    headers = {
        "Authorization": f"Bearer {AUTH_TOKEN}"
    }

    payload = {
        "stack": stack,
        "level": level,
        "package": package,
        "message": message
    }

    try:
        async with httpx.AsyncClient() as client:
            response = await client.post(
                url,
                json=payload,
                headers=headers,
                timeout=10
            )

            print("Log sent:", response.status_code)

    except Exception as error:
        print("Logging failed:", error)