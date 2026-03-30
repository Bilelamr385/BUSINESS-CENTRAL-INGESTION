# Plan des features

## Feature 01 — Foundation (cette branche)

- structure Clean Architecture prête,
- configuration validée,
- use case de vérification de base,
- CLI de contrôle.

## Feature 02 — OData Extract

- client `httpx` pour extraire les entités Business Central,
- gestion pagination OData.

## Feature 03 — MinIO Load

- écriture dans MinIO via `boto3`,
- normalisation/formatage avec `pyspark`.

## Feature 04 — End-to-End

- orchestrer extraction + chargement,
- logs et tests d'intégration.
