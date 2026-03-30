from business_central_ingestion.application.ports import FoundationCheckerPort, LoggerPort
from business_central_ingestion.application.use_cases import RunFoundationChecksUseCase
from business_central_ingestion.domain.models import FoundationCheckResult


class FakeLogger(LoggerPort):
    def __init__(self) -> None:
        self.messages: list[str] = []

    def info(self, message: str) -> None:
        self.messages.append(message)


class FakeChecker(FoundationCheckerPort):
    def run_checks(self) -> FoundationCheckResult:
        return FoundationCheckResult.ready(project_name="proj", details=["ok"])


def test_run_foundation_checks_use_case() -> None:
    logger = FakeLogger()
    use_case = RunFoundationChecksUseCase(checker=FakeChecker(), logger=logger)

    result = use_case.execute()

    assert result.is_ready is True
    assert result.project_name == "proj"
    assert len(logger.messages) == 2
