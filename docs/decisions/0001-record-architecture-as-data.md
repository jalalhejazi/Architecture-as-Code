# ADR 0001: Record architecture as data

**Status:** Accepted

## Context

Diagram-only architecture descriptions are difficult to validate automatically.

## Decision

Represent a small, tool-neutral architecture model as JSON, store it in Git, and validate it with a Python command and tests.

## Consequences

Reviewable diffs and automated checks become possible. The model must be kept synchronized with implementation and runtime evidence; model validation alone cannot prove deployment compliance.
