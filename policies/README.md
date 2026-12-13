# Architecture policies

The standard-library validator in `scripts/validate.py` enforces unique component IDs, known dependency endpoints, approved protocols, encryption across security zones, and separation of restricted data from public zones. Add a Given / When / Then test for every new rule. This is model-level validation, not proof of deployed security configuration.
