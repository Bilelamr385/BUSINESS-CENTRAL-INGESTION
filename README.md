# Business Central Ingestion

## Feature 01 — Foundation

Cette branche contient uniquement la fondation du projet, avant l'implémentation de l'extraction OData et du chargement MinIO.

### Objectif de la feature

- verrouiller la structure Clean Architecture,
- centraliser la configuration,
- ajouter un use case de vérification de fondation,
- exposer une CLI minimale pour vérifier que le projet est prêt.

### Stack imposée

- Python
- uv
- httpx
- boto3
- pyspark

> `httpx`, `boto3`, `pyspark` seront utilisés dans les features suivantes (extract/load).

## Architecture

```text
src/business_central_ingestion
├── domain
│   └── models.py                     # FoundationCheckResult
├── application
│   ├── ports.py                      # LoggerPort, FoundationCheckerPort
│   └── use_cases.py                  # RunFoundationChecksUseCase
├── infrastructure
│   ├── config.py                     # Settings + validation
│   └── foundation_checker.py         # checker + logger console
└── main.py                           # CLI --check-foundation
```

## Variables d'environnement

```bash
export PROJECT_NAME="business-central-ingestion"
export BC_BASE_URL="https://api.businesscentral.dynamics.com/v2.0/..."
export MINIO_ENDPOINT_URL="http://localhost:9000"
export MINIO_BUCKET="landing"
```

## Exécution

```bash
uv run python -m business_central_ingestion.main --check-foundation
```
