from __future__ import annotations

from abc import ABC, abstractmethod

from business_central_ingestion.domain.models import FoundationCheckResult


class LoggerPort(ABC):
    @abstractmethod
    def info(self, message: str) -> None:
        """Emit an informational log message."""


class FoundationCheckerPort(ABC):
    @abstractmethod
    def run_checks(self) -> FoundationCheckResult:
        """Run project foundation checks and return structured result."""
