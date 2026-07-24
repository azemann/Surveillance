#!/usr/bin/env python3
"""Valide la structure et les références internes des manifestes exemples."""

import sys
from pathlib import Path

import json
import jsonschema
import yaml


ROOT = Path(__file__).resolve().parent.parent
SCHEMA = json.loads((ROOT / "schemas/project.schema.json").read_text())


def fail(path: Path, message: str) -> None:
    raise ValueError(f"{path.relative_to(ROOT)}: {message}")


def validate_semantics(path: Path, data: dict) -> None:
    components = set(data.get("components", {}))
    artifacts = set(data.get("artifacts", {}))
    environments = set(data.get("environments", {}))
    secrets = set(data.get("secrets", {}))

    for component_id, component in data.get("components", {}).items():
        for artifact in component.get("artifacts", []):
            if data.get("schema_version") == 2 and artifact not in artifacts:
                fail(path, f"composant {component_id}: artefact inconnu {artifact}")

    all_operations = {}
    for pipeline_id, pipeline in data.get("pipelines", {}).items():
        operations = pipeline.get("operations", {})
        for operation_id in operations:
            if operation_id in all_operations:
                fail(path, f"identifiant d'opération dupliqué {operation_id}")
            all_operations[operation_id] = (pipeline_id, operations[operation_id])

        visiting, visited = set(), set()

        def visit(operation_id: str) -> None:
            if operation_id in visiting:
                fail(path, f"cycle détecté dans {pipeline_id} autour de {operation_id}")
            if operation_id in visited:
                return
            if operation_id not in operations:
                fail(path, f"{pipeline_id}: dépendance inconnue {operation_id}")
            visiting.add(operation_id)
            for dependency in operations[operation_id].get("needs", []):
                visit(dependency)
            visiting.remove(operation_id)
            visited.add(operation_id)

        for operation_id in operations:
            visit(operation_id)

        for operation_id, operation in operations.items():
            component = operation.get("component")
            if component and component not in components:
                fail(path, f"{operation_id}: composant inconnu {component}")
            environment = operation.get("environment")
            if environment and environment not in environments:
                fail(path, f"{operation_id}: environnement inconnu {environment}")
            for field, known in (("inputs", artifacts), ("outputs", artifacts), ("secrets", secrets)):
                for reference in operation.get(field, []):
                    if reference not in known:
                        fail(path, f"{operation_id}: référence {field} inconnue {reference}")

    for artifact_id, artifact in data.get("artifacts", {}).items():
        producer = artifact["produced_by"]
        if producer not in all_operations:
            fail(path, f"artefact {artifact_id}: producteur inconnu {producer}")
    for secret_id, secret in data.get("secrets", {}).items():
        for operation in secret["required_by"]:
            if operation not in all_operations:
                fail(path, f"secret {secret_id}: opération inconnue {operation}")
    for environment_id, environment in data.get("environments", {}).items():
        promotion = environment.get("promotion", {})
        for operation in promotion.get("require_operations", []):
            if operation not in all_operations:
                fail(path, f"environnement {environment_id}: opération requise inconnue {operation}")
        rollback = environment.get("deployment", {}).get("rollback_operation")
        if rollback and rollback not in all_operations:
            fail(path, f"environnement {environment_id}: rollback inconnu {rollback}")


def main() -> int:
    paths = [ROOT / "project.yaml", *sorted((ROOT / "examples").glob("project.*.yaml"))]
    for path in paths:
        data = yaml.safe_load(path.read_text())
        jsonschema.Draft202012Validator(SCHEMA).validate(data)
        validate_semantics(path, data)
        print(f"CONFORME {path.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (ValueError, jsonschema.ValidationError) as error:
        print(f"INVALIDE {error}", file=sys.stderr)
        sys.exit(1)
