Feature: Login Functionality
    Scenario: Successful Login
        Given the user navigates to login page
        When user enters login credentials
        Then user redirects to dashboard where heading is displayed as Sauce Labs
