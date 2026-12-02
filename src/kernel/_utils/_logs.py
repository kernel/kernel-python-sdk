from __future__ import annotations

import os
import logging
from threading import Lock
from contextlib import contextmanager
from contextvars import ContextVar
from collections.abc import Iterator
from typing_extensions import override

logger: logging.Logger = logging.getLogger("kernel")
httpx_logger: logging.Logger = logging.getLogger("httpx")


def _basic_config() -> None:
    logging.basicConfig(
        format="[%(asctime)s - %(name)s:%(lineno)d - %(levelname)s] %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )


def setup_logging() -> None:
    env = os.environ.get("KERNEL_LOG")
    if env == "debug":
        _basic_config()
        logger.setLevel(logging.DEBUG)
        httpx_logger.setLevel(logging.DEBUG)
    elif env == "info":
        _basic_config()
        logger.setLevel(logging.INFO)
        httpx_logger.setLevel(logging.INFO)


class _SDKHTTPLogScope:
    def __init__(self) -> None:
        self.active = True


_sdk_http_log_scope: ContextVar[_SDKHTTPLogScope | None] = ContextVar("sdk_http_log_scope", default=None)


class _SDKHTTPLogFilter(logging.Filter):
    @override
    def filter(self, record: logging.LogRecord) -> bool:
        scope = _sdk_http_log_scope.get()
        if scope is None or not scope.active:
            return True

        # httpx logs full URLs for each hop, including redirects. Keep the
        # method and status from its access log and omit the actual URL.
        args = record.args
        if not isinstance(args, tuple) or not str(record.msg).startswith("HTTP Request: "):
            return False
        if len(args) == 5 and isinstance(args[3], int):
            status = args[3]
        elif len(args) == 3 and isinstance(args[2], str):
            # httpx 0.23 logs the version, status and reason as one argument.
            parts = args[2].split(maxsplit=2)
            if len(parts) < 2 or not parts[1].isdigit():
                return False
            status = int(parts[1])
        else:
            return False

        record.msg = "HTTP Request: %s %d"
        record.args = (args[0], status)
        return True


_sdk_http_log_filter = _SDKHTTPLogFilter()
_sdk_http_log_filter_lock = Lock()
_legacy_httpx_logger = logging.getLogger("httpx._client")


@contextmanager
def sdk_http_logging() -> Iterator[None]:
    with _sdk_http_log_filter_lock:
        httpx_logger.addFilter(_sdk_http_log_filter)
        _legacy_httpx_logger.addFilter(_sdk_http_log_filter)
    scope = _SDKHTTPLogScope()
    token = _sdk_http_log_scope.set(scope)
    try:
        yield
    finally:
        # Tasks started by request hooks share this scope even after the request returns.
        scope.active = False
        _sdk_http_log_scope.reset(token)
