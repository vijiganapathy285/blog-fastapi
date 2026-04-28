import time
from uuid import uuid4

from fastapi import Request


async def add_process_time_header(request: Request, call_next):
    request_id = str(uuid4())
    start = time.perf_counter()
    response = await call_next(request)
    duration = time.perf_counter() - start
    response.headers["X-Process-Time"] = f"{duration:.6f}"
    response.headers["X-Request-ID"] = request_id
    return response
