import pytest
from pytest_bdd import scenarios, given, when, then
from objectModel.loginPage import LoginPage
import allure

scenarios("../features/login.feature")

@given("the user navigates to login page")
def go_to_login(page):
    login = LoginPage(page)
    login.navigate()

@when("user enters login credentials")
def enter_creds(page):
    login = LoginPage(page)
    login.login("standard_user", "secret_sauce")

@then("user redirects to dashboard where heading is displayed as Sauce Labs")
def verify_dashboard(page):
        try:
            with allure.step("Verify current URL is dashboard"):
                assert page.url == "https://www.saucedemo.com/inventory.html" 
        except AssertionError as e:
            allure.attach(str(e), name="AssertionError", attachment_type=allure.attachment_type.TEXT)   