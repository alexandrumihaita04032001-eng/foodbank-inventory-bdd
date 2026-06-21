Feature: Food Bank Inventory Management
  As a food bank volunteer Coordinator
  I want to manage the stock levels of food parcels
  So that we can safely distribute food to families in need without running out of stock

  Scenario: Successful distribution of food parcels
    Given the food bank inventory has 15 food parcels in stock
    When a volunteer requests to distribute 5 parcels to a family
    Then the distribution should be successful
    And the remaining stock should be 10 food parcels

  Scenario: Attempting to distribute more parcels than available stock
    Given the food bank inventory has 3 food parcels in stock
    When a volunteer requests to distribute 5 parcels to a family
    Then the distribution should fail with an error message "Insufficient inventory available"
    And the remaining stock should still be 3 food parcels

  Scenario: Attempting to distribute an invalid number of parcels
    Given the food bank inventory has 10 food parcels in stock
    When a volunteer requests to distribute -2 parcels to a family
    Then the distribution should fail with an error message "Distribution quantity must be greater than zero"
    And the remaining stock should still be 10 food parcels
