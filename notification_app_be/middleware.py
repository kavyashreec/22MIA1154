from logging_middleware.logger import Log


async def log_request_start():

    await Log(
        "backend",
        "info",
        "middleware",
        "Request processing started"
    )


async def log_request_end():

    await Log(
        "backend",
        "info",
        "middleware",
        "Request processing completed"
    )