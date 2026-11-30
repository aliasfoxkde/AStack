Feature: Lazy integration selection
  The core workflow loads no optional adapter by default.

  Scenario: A web task has no implicit integrations
    Given no adapters are enabled
    When I resolve capability "web"
    Then the selected adapter list is empty

  Scenario: An unreviewed web skill stays outside the loaded context
    Given adapter "modern-web-guidance" is enabled
    When I resolve capability "web"
    Then adapter "modern-web-guidance" requires provenance review
    And adapter "modern-web-guidance" is not loadable

  Scenario: An unrelated security adapter is not selected for web work
    Given adapter "aegis" is enabled
    When I resolve capability "web"
    Then the selected adapter list is empty
