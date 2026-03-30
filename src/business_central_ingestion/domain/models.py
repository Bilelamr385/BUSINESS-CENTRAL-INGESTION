from dataclasses import dataclass
from datetime import datetime, timezone


@dataclass(frozen=True, slots=True)
class FoundationCheckResult:
    project_name: str
    is_ready: bool
    checked_at_utc: datetime
    details: list[str]

    @classmethod
    def ready(cls, project_name: str, details: list[str]) -> "FoundationCheckResult":
        return cls(
            project_name=project_name,
            is_ready=True,
            checked_at_utc=datetime.now(timezone.utc),
            details=details,
        )
