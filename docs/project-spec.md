# Research Computing Workbench Spec

## v0.1 Capabilities

- Load a JSON or YAML task config.
- Run built-in optical geometry calculations.
- Store run records in SQLite.
- Generate Markdown and JSON reports.
- Provide a placeholder Zemax adapter with clear failure messages.

## v0.2 Candidate Capabilities

- Batch runs.
- CSV/Excel data ingestion.
- Plot generation.
- SciPy optimization loop.
- FastAPI task submission.
- Zemax ZOS-API integration on a machine with OpticStudio installed.

## Data Model

Runs:

- task name
- status
- start and finish time
- input config JSON
- output directory
- summary JSON

Artifacts:

- run ID
- artifact kind
- file path
- metadata JSON

