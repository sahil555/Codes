import uuid
from asgi_correlation_id import CorrelationIdMiddleware

import logging
import os
from fastapi import FastAPI, Request

# Configure logging format to include the Process ID (Worker ID)
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | Worker-PID: %(process)d | %(levelname)s | %(message)s"
)
logger = logging.getLogger("my_app")

app = FastAPI()

# This adds a unique ID to every single request's log context
app.add_middleware(CorrelationIdMiddleware)

@app.get("/")
async def root(request: Request):
    logger.info("Processing home page request")
    return {"message": "Hello World", "worker_pid": os.getpid()}
