import argparse

from business_central_ingestion.application.use_cases import RunFoundationChecksUseCase
from business_central_ingestion.infrastructure.config import Settings
from business_central_ingestion.infrastructure.foundation_checker import ConsoleLogger, FoundationChecker


def main() -> None:
    parser = argparse.ArgumentParser(description="Feature 01 - Foundation checks")
    parser.add_argument("--check-foundation", action="store_true", help="Run foundation checks")
    args = parser.parse_args()

    if not args.check_foundation:
        parser.error("Use --check-foundation to run this feature")

    settings = Settings.from_env()
    use_case = RunFoundationChecksUseCase(
        checker=FoundationChecker(settings=settings),
        logger=ConsoleLogger(),
    )

    result = use_case.execute()
    print(f"Project: {result.project_name}")
    print(f"Ready: {result.is_ready}")
    for detail in result.details:
        print(f"- {detail}")


if __name__ == "__main__":
    main()
