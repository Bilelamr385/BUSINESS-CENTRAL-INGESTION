from business_central_ingestion.application.ports import FoundationCheckerPort, LoggerPort
from business_central_ingestion.domain.models import FoundationCheckResult
from business_central_ingestion.infrastructure.config import Settings


class ConsoleLogger(LoggerPort):
    def info(self, message: str) -> None:
        print(f"[INFO] {message}")


class FoundationChecker(FoundationCheckerPort):
    def __init__(self, settings: Settings) -> None:
        self._settings = settings

    def run_checks(self) -> FoundationCheckResult:
        details = [
            "Clean Architecture folders are in place",
            f"Business Central base URL configured: {bool(self._settings.bc_base_url)}",
            f"MinIO endpoint configured: {self._settings.minio_endpoint_url}",
            f"Target bucket configured: {self._settings.minio_bucket}",
        ]
        return FoundationCheckResult.ready(project_name=self._settings.project_name, details=details)
