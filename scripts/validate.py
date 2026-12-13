"""Architecture model validation with standard-library-only policies."""
import json
import sys
from pathlib import Path

ALLOWED_TYPES = {"service", "database", "gateway", "queue"}
ALLOWED_CLASSIFICATIONS = {"public", "internal", "restricted"}
ALLOWED_PROTOCOLS = {"https", "postgresql+tls", "amqps", "file"}

def find_dependency_cycle(adjacency):
    """Return one deterministic cycle path, or None, using iterative DFS."""
    visited = set()
    for start in sorted(adjacency):
        if start in visited:
            continue
        active = {start: 0}
        path = [start]
        stack = [(start, iter(sorted(adjacency[start])))]
        visited.add(start)
        while stack:
            node, neighbors = stack[-1]
            neighbor = next(neighbors, None)
            if neighbor is None:
                stack.pop()
                active.pop(node)
                path.pop()
                continue
            if neighbor in active:
                return path[active[neighbor]:] + [neighbor]
            if neighbor not in visited:
                visited.add(neighbor)
                active[neighbor] = len(path)
                path.append(neighbor)
                stack.append((neighbor, iter(sorted(adjacency[neighbor]))))
    return None


def validate(model):
    """Return all structural and governance violations."""
    errors = []
    if not isinstance(model, dict):
        return ["architecture must be an object"]
    if not isinstance(model.get("name"), str) or not model["name"].strip():
        errors.append("name must be a non-empty string")
    components = model.get("components")
    relationships = model.get("relationships")
    if not isinstance(components, list):
        return errors + ["components must be an array"]
    if not isinstance(relationships, list):
        return errors + ["relationships must be an array"]
    ids = set()
    for i, component in enumerate(components):
        if not isinstance(component, dict):
            errors.append(f"components[{i}] must be an object")
            continue
        identifier = component.get("id")
        if not isinstance(identifier, str) or not identifier.strip():
            errors.append(f"components[{i}].id must be a non-empty string")
        elif identifier in ids:
            errors.append(f"duplicate component id: {identifier}")
        else:
            ids.add(identifier)
        if component.get("type") not in ALLOWED_TYPES:
            errors.append(f"components[{i}].type is invalid")
        if not isinstance(component.get("zone"), str) or not component["zone"].strip():
            errors.append(f"components[{i}].zone must be a non-empty string")
        if component.get("data_classification") not in ALLOWED_CLASSIFICATIONS:
            errors.append(f"components[{i}].data_classification is invalid")
        if component.get("data_classification") == "restricted" and component.get("zone") == "public":
            errors.append(f"restricted data cannot be in public zone: {identifier}")
    by_id = {c["id"]: c for c in components if isinstance(c, dict) and isinstance(c.get("id"), str)}
    adjacency = {identifier: set() for identifier in by_id}
    for i, rel in enumerate(relationships):
        if not isinstance(rel, dict):
            errors.append(f"relationships[{i}] must be an object")
            continue
        source, target = rel.get("source"), rel.get("target")
        if source not in by_id or target not in by_id:
            errors.append(f"relationships[{i}] references unknown component")
        if rel.get("protocol") not in ALLOWED_PROTOCOLS:
            errors.append(f"relationships[{i}] uses unapproved protocol")
        if not isinstance(rel.get("encrypted"), bool):
            errors.append(f"relationships[{i}].encrypted must be boolean")
        if isinstance(source, str) and isinstance(target, str) and source in by_id and target in by_id:
            adjacency[source].add(target)
            if by_id[source].get("zone") != by_id[target].get("zone") and rel.get("encrypted") is not True:
                errors.append(f"cross-zone relationship must be encrypted: {source} -> {target}")
    cycle = find_dependency_cycle(adjacency)
    if cycle:
        errors.append("circular dependency detected: " + " -> ".join(cycle))
    return errors

def main():
    if len(sys.argv) != 2:
        print("Usage: python scripts/validate.py <architecture.json>", file=sys.stderr)
        return 2
    try:
        model = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        print(f"Unable to load model: {exc}", file=sys.stderr)
        return 2
    errors = validate(model)
    if errors:
        for error in errors:
            print(f"FAIL: {error}")
        return 1
    print("PASS: architecture model conforms to the rules")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
