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

## BDD in the age of Agentic AI

**Does BDD still work with Agentic AI? Yes.** BDD remains a useful way to agree on the behavior a system must exhibit. AI agents can accelerate implementation and verification, but they do not replace the people responsible for deciding whether the expected behavior actually meets a business need.

**BDD defines the intended behavior; Agentic AI can help implement and check it.** This is a complementary relationship, not a replacement for business discovery.

### Traditional BDD versus Agentic AI-assisted BDD

| Activity | Traditional BDD | Agentic AI-assisted BDD |
| --- | --- | --- |
| Discover requirements | Business, development, and testing collaborate | Agents can propose questions, ambiguities, and edge cases for people to assess |
| Write examples | Team agrees on Gherkin or other examples | Agents draft scenarios; stakeholders review and approve them |
| Implement behavior | Developers write and review code | Agents propose or edit code, subject to review |
| Execute tests | CI and test runners execute scenarios | Agents can invoke runners and inspect failures |
| Maintain tests | Teams update scenarios as requirements evolve | Agents can suggest updates, with human approval of changed expectations |
| Accept outcomes | Accountable people decide whether requirements are met | **Human accountability remains essential** |

### Example workflow using this repository

Consider the business requirement: **Restricted customer data must not be exposed in a public architecture zone.**

1. **Business and architecture stakeholders agree on the rule.** A model containing restricted data in a public zone must be rejected.
2. **BDD expresses the acceptance criterion.** A Gherkin scenario specifies the starting model, the validation action, and the expected rejection.
3. **An AI agent can propose implementation changes.** It may update `scripts/validate.py`, step definitions, and relevant test cases.
4. **Automated tools execute the tests.** Behave and GitHub Actions provide feedback on the proposed changes.
5. **Humans review the evidence and approve or reject the change.** A pull request is a useful review checkpoint, not proof of correctness.

The existing repository demonstrates **parts** of this workflow through ChatGPT-generated artifacts, GitHub interactions, Gherkin, and CI. It is **not** a continuously running autonomous agentic BDD system.

### Why BDD can matter even more when AI generates code

AI-generated code can compile and pass tests while still implementing a misunderstood business requirement. BDD helps by keeping **agreed acceptance criteria separate from the implementation** and by making the intended outcomes explicit.

There is also a risk of **self-confirming tests**: if one agent invents the requirement, writes the implementation, and writes the tests, all three can share the same misunderstanding. Independent stakeholder validation of expected behavior, human code review, and negative and boundary-case testing help reduce that risk.

The purpose is **not to generate as many Gherkin scenarios as possible**. It is to preserve meaningful conversations about business behavior, then use automation where it provides repeatable evidence. Some technical requirements are better expressed using other test formats.

### Proposed learning exercise: Agentic AI + BDD + Architecture as Code

A future exercise could ask GPT-6.2 to propose a policy scenario, prepare corresponding Python changes, run the Behave tests, inspect CI results, and open a GitHub pull request. A human would approve the requirement and independently review the result.

This is a **proposed exercise**, not a claim that the repository already operates an autonomous agent. It would demonstrate both the capabilities and limitations of AI-assisted engineering.

**Key principle:** Business stakeholders own the *why* and *what*; BDD makes expected behavior explicit; technology and AI agents help implement the *how*; independent tests and human reviewers evaluate the evidence.

## What BDD does — and does not — prove

BDD can improve communication, clarify acceptance criteria, make architectural decisions traceable, and catch regressions when scenarios are executed repeatedly.

However, **passing a Gherkin test only shows that the tested implementation produced the expected result for that example**. It does not establish that the business requirement is complete, the policy is universally correct, or the real deployed infrastructure matches the declared architecture. Human review, broader testing, operational controls, and independent verification remain necessary.

**Takeaway:** BDD connects Business and Technology by transforming jointly agreed business expectations into concrete examples that developers can implement and testers can execute. In this repository, architecture policies are the bridge between business risk and executable technical validation.

## References

- [Dan North — Introducing BDD](https://dannorth.net/introducing-bdd/)
- [Cucumber — Gherkin reference](https://cucumber.io/docs/gherkin/reference/)
- [Repository — Architecture validation feature](features/architecture_validation.feature)
