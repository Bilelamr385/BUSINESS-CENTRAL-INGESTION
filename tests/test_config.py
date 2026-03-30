import pytest

from business_central_ingestion.infrastructure.config import Settings


def test_settings_requires_bc_base_url(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("BC_BASE_URL", raising=False)

    with pytest.raises(ValueError):
        Settings.from_env()
