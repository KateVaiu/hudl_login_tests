Feature: Hudl login
  As a user
  I want to log in to Hudl
  So that I can access my account

@smoke
  Scenario: Successful login with valid credentials
    Given I am on the login page
    When  I log in with valid credentials
    Then  I should be logged in

@negative
  Scenario Outline: Invalid email shows error
    Given I am on the login page
    When  I enter invalid email "<email>"
    And   I click Continue
    Then  I should see a login error
  Examples:
      |email           |
      |test            | 
      |test@gmail      | 
      |te st@gmail.com | 
 
 @negative 
  Scenario: Empty password shows error
    Given I am on the login page
    When  I enter valid email
    And   I click Continue
    And   I click Continue
    Then  I should see an empty password error

  @negative
  Scenario: Wrong email/password pair is rejected
    Given I am on the login page
    When  I enter valid email
    And   I click Continue
    And   I enter invalid password
    And   I click Continue
    Then  I should see an invalid credentials error