"""Three-state circuit breaker protecting upstream HTTP/RPC calls."""
from __future__ import annotations

import time
from typing import Callable, TypeVar

T = TypeVar("T")


class CircuitOpenError(RuntimeError):
    """Raised while the circuit breaker is in the OPEN state."""


class CircuitBreaker:
    def __init__(self, failure_threshold: int = 5, recovery_timeout: float = 30.0) -> None:
        self.failure_threshold = failure_threshold
        self.recovery_timeout = recovery_timeout
        self.state = "CLOSED"
        self.failures = 0
        self.opened_at = 0.0

    def call(self, fn: Callable[[], T]) -> T:
        now = time.monotonic()
        if self.state == "OPEN":
            if now - self.opened_at < self.recovery_timeout:
                raise CircuitOpenError("Upstream circuit is OPEN")
            self.state = "HALF_OPEN"
        try:
            result = fn()
        except Exception:
            self.failures += 1
            if self.failures >= self.failure_threshold or self.state == "HALF_OPEN":
                self.state = "OPEN"
                self.opened_at = time.monotonic()
            raise
        self.failures = 0
        self.state = "CLOSED"
        return result
