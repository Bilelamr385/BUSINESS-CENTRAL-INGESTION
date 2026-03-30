from dataclasses import dataclass
from os import getenv


@dataclass(frozen=True, slots=True)
class Settings:
    project_name: str
    bc_base_url: str
    minio_endpoint_url: str
    minio_bucket: str

    @classmethod
    def from_env(cls) -> "Settings":
        settings = cls(
            project_name=getenv("PROJECT_NAME", "business-central-ingestion"),
            bc_base_url=getenv("BC_BASE_URL", ""),
            minio_endpoint_url=getenv("MINIO_ENDPOINT_URL", "http://localhost:9000"),
            minio_bucket=getenv("MINIO_BUCKET", "landing"),
        )
        settings.validate()
        return settings

    def validate(self) -> None:
        if not self.bc_base_url:
            raise ValueError("BC_BASE_URL is required for foundation setup")
