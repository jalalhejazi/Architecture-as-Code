Feature: Architecture validation
  Architecture rules must be executable as acceptance criteria.

  Scenario: Valid model is accepted
    Given the "valid" architecture example
    When the architecture is validated
    Then validation succeeds

  Scenario Outline: Invalid architectural changes are rejected
    Given the "valid" architecture example
    And I introduce "<violation>"
    When the architecture is validated
    Then validation fails with "<message>"

    Examples:
      | violation          | message                 |
      | duplicate id       | duplicate component id  |
      | unknown dependency | unknown component       |
      | unencrypted flow   | cross-zone relationship |
      | restricted public  | restricted data         |
      | unapproved protocol| unapproved protocol     |
      | malformed model    | components must be an array |

  Scenario: Invalid example is rejected
    Given the "invalid" architecture example
    When the architecture is validated
    Then validation fails

  Scenario Outline: Circular dependencies are rejected
    Given the "valid" architecture example
    And I introduce "<cycle>"
    When the architecture is validated
    Then validation fails with "circular dependency detected"

    Examples:
      | cycle                |
      | self dependency      |
      | two component cycle  |
      | three component cycle|

  Scenario: Acyclic dependency chains are accepted
    Given the "valid" architecture example
    And I introduce "acyclic dependency chain"
    When the architecture is validated
    Then validation succeeds
