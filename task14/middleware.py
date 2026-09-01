import time
import logging

from fastapi import Request


# -----------------------------
# Logging Configuration
# -----------------------------

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)


# -----------------------------
# Request / Response Logging
# -----------------------------

async def logging_middleware(request: Request, call_next):

    logger.info(
        f"Request: {request.method} {request.url.path}"
    )

    response = await call_next(request)

    logger.info(
        f"Response: {response.status_code}"
    )

    return response


# -----------------------------
# Timing Middleware
# -----------------------------

async def timing_middleware(request: Request, call_next):

    start_time = time.perf_counter()

    response = await call_next(request)

    end_time = time.perf_counter()

    process_time = end_time - start_time

    response.headers["X-Process-Time"] = str(process_time)

    logger.info(
        f"Processing time: {process_time:.4f} seconds"
    )

    return response