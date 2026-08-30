"""
Structured Logging Configuration
Sets up standardized JSON/formatted logging for request tracking, latency monitoring, and debugging.
"""

import logging
import time
import sys
from flask import Flask, request, g


def setup_logger(name: str = "car_prediction_app") -> logging.Logger:
    """Configures and returns a standardized application logger."""
    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)

    if not logger.handlers:
        handler = logging.StreamHandler(sys.stdout)
        handler.setLevel(logging.INFO)
        formatter = logging.Formatter(
            '[%(asctime)s] [%(levelname)s] [%(name)s] %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
        handler.setFormatter(formatter)
        logger.addHandler(handler)

    return logger


logger = setup_logger()


def register_request_logging_middleware(app: Flask) -> None:
    """Registers before_request and after_request hooks for latency and request logging."""

    @app.before_request
    def start_timer():
        g.start_time = time.time()

    @app.after_request
    def log_request(response):
        if hasattr(g, 'start_time'):
            duration = round((time.time() - g.start_time) * 1000, 2)
        else:
            duration = 0.0

        client_ip = request.headers.get('X-Forwarded-For', request.remote_addr)
        method = request.method
        path = request.path
        status_code = response.status_code

        logger.info(
            f"HTTP {method} {path} | Status: {status_code} | Duration: {duration}ms | Client: {client_ip}"
        )
        response.headers['X-Response-Time-Ms'] = str(duration)
        return response
