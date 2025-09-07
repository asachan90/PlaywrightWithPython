Feature: Navigation options
    Scenario: Ability to access Navigation bar and validating options
        Given the user navigates to login page
        When user enters login credentials
        Then user redirects to dashboard where heading is displayed as Sauce Labs
        When user clicks on hamburger icon
        Then user should be able to see options like All items, About, Logout, Reset App state
        When user click on close button
        Then Navigation bar should get close
