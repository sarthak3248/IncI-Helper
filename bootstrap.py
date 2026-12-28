from pathlib import Path

ROOT = Path(__file__).resolve().parent

PACKAGE = ROOT / "src" / "incidentiq"

packages = [
    "api",
    "api/v1",
    "api/v1/endpoints",
    "core",
    "schemas",
    "agents",
    "workflows",
    "llm",
    "rag",
    "tools",
    "mcp",
    "services",
    "repositories",
    "guardrails",
    "observability",
]

directories = [
    "frontend/components",
    "data/logs",
    "data/metrics",
    "data/deployments",
    "data/incidents",
    "data/runbooks",
    "evaluation/datasets",
    "evaluation/baselines",
    "tests/unit",
    "tests/integration",
    "scripts",
    "docs/decisions",
    ".github/workflows",
    "src/incidentiq/prompts",
]

for package in packages:
    path = PACKAGE / package
    path.mkdir(parents=True, exist_ok=True)
    (path / "__init__.py").touch(exist_ok=True)

for directory in directories:
    path = ROOT / directory
    path.mkdir(parents=True, exist_ok=True)
    (path / ".gitkeep").touch(exist_ok=True)

print("IncidentIQ project structure created successfully.")