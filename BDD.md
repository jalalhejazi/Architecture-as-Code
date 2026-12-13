# Behavior-Driven Development (BDD): Connecting Business and Technology

> **Learning and demonstration only.** This document and the repository's examples were generated using ChatGPT GPT-6.2 as an experiment in AI-assisted GitHub workflows. They are not a production assurance program.

![BDD connects business goals and technology implementation through executable Gherkin examples](docs/images/bdd-business-technology.svg)

## What is BDD?

**Behavior-Driven Development (BDD)** is a collaborative approach to software development in which business stakeholders, developers, architects, and testers agree on **observable system behavior** using concrete examples. The goal is shared understanding of *what the system should do* and *why* before deciding exactly how to implement it.

BDD was introduced by **Dan North**. Read his original article: [Introducing BDD](https://dannorth.net/introducing-bdd/).

## What is Gherkin?

**Gherkin** is a structured, human-readable language for expressing examples that can become executable acceptance tests. It is related to BDD but not synonymous with BDD: **BDD is the collaboration and discovery approach; Gherkin is one way to record the examples.** See the [official Cucumber Gherkin reference](https://cucumber.io/docs/gherkin/reference/).

| Keyword | Meaning | Example |
| --- | --- | --- |
| `Feature` | Capability or rule being described | Architecture validation |
| `Scenario` | One concrete example | Valid model is accepted |
| `Given` | Starting context | A valid architecture model exists |
| `When` | Event or action | The model is validated |
| `Then` | Observable expected outcome | Validation succeeds |
| `Scenario Outline` + `Examples` | Reuse a scenario with different inputs | Duplicate IDs, unknown dependencies |

## Why BDD connects Business with Technology

Business stakeholders tend to express **outcomes, rules, risks, and value**. Technology teams implement **code, APIs, architecture, and tests**. Without shared examples, a technically correct implementation may still misunderstand the intended business requirement.

BDD creates a shared vocabulary and an agreed set of examples. Those examples make assumptions visible, expose ambiguous requirements early, and give developers and testers observable acceptance criteria.

A common collaborative practice is the **Three Amigos** conversation:

- **Business:** What outcome matters, and why? Which exceptions are important?
- **Development / architecture:** What behavior is feasible? How should the system be designed?
- **Testing:** Which positive, negative, boundary, and failure cases demonstrate the behavior?

The key value is the **conversation and agreement**. Automated Gherkin scenarios help preserve and recheck that agreement; writing feature files alone does not guarantee effective BDD.

## Example: Business requirement to executable architecture policy

**Business need:** Customer-sensitive information must not be exposed through publicly accessible systems.

**Architecture policy:** Components holding `restricted` data must not be assigned to the `public` security zone.

**Gherkin example (illustrative wording):**

```gherkin
Feature: Protect sensitive business information

  Scenario: Reject restricted data in a public zone
    Given an architecture containing restricted data
    And the data is placed in a public zone
    When the architecture is validated
    Then validation fails
```

This translates a business concern into a testable expected decision. In the actual repository, the existing feature file uses a `Scenario Outline` to introduce a `restricted public` violation into a valid model and expects a message containing `restricted data`.

## How this repository executes BDD

1. [`features/architecture_validation.feature`](features/architecture_validation.feature) defines readable architecture acceptance scenarios.
2. [`features/steps/architecture_steps.py`](features/steps/architecture_steps.py) maps Gherkin steps to Python functions using **Behave**.
3. [`scripts/validate.py`](scripts/validate.py) evaluates the submitted JSON architecture model.
4. The step assertions check the returned errors, and GitHub Actions runs the scenarios in CI.

For example, the actual feature file includes:

```gherkin
Scenario: Valid model is accepted
  Given the "valid" architecture example
  When the architecture is validated
  Then validation succeeds
```

And its Python `When` step calls the existing validator:

```python
@when("the architecture is validated")
def run_validation(context):
    context.errors = validate(context.model)
```

The feature also covers duplicate IDs, unknown dependencies, unencrypted cross-zone communication, restricted data in public zones, unapproved protocols, malformed models, circular dependencies, and accepted acyclic chains.

### Run the tests

From the repository root:

```bash
python -m pip install -r requirements-dev.txt
python -m behave features --format progress
```

See [BDD testing details](docs/bdd-testing.md) and the [BDD workflow diagram](docs/images/bdd-gherkin-workflow.svg).

## What BDD does — and does not — prove

BDD can improve communication, clarify acceptance criteria, make architectural decisions traceable, and catch regressions when scenarios are executed repeatedly.

However, **passing a Gherkin test only shows that the tested implementation produced the expected result for that example**. It does not establish that the business requirement is complete, the policy is universally correct, or the real deployed infrastructure matches the declared architecture. Human review, broader testing, operational controls, and independent verification remain necessary.

**Takeaway:** BDD connects Business and Technology by transforming jointly agreed business expectations into concrete examples that developers can implement and testers can execute. In this repository, architecture policies are the bridge between business risk and executable technical validation.

## References

- [Dan North — Introducing BDD](https://dannorth.net/introducing-bdd/)
- [Cucumber — Gherkin reference](https://cucumber.io/docs/gherkin/reference/)
- [Repository — Architecture validation feature](features/architecture_validation.feature)
