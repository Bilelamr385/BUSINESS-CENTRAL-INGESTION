from dataclasses import dataclass

from business_central_ingestion.application.ports import FoundationCheckerPort, LoggerPort
from business_central_ingestion.domain.models import FoundationCheckResult


@dataclass(slots=True)
class RunFoundationChecksUseCase:
    checker: FoundationCheckerPort
    logger: LoggerPort

    def execute(self) -> FoundationCheckResult:
        self.logger.info("Starting foundation checks")
        result = self.checker.run_checks()
        self.logger.info(f"Foundation checks completed. is_ready={result.is_ready}")
        return result
