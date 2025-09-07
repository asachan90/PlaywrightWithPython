import pytest
from pytest_bdd import scenarios, given, when, then
from objectModel.loginPage import LoginPage
from objectModel.home import HomePage
import allure

scenarios("../features/navbar.feature")

@given("the user navigates to login page")
@allure.step("Navigate to login page")
def go_to_login(page):
    login = LoginPage(page)
    login.navigate()

@when("user enters login credentials")
@allure.step("Enter login credentials")
def enter_creds(page):
    login = LoginPage(page)
    login.login("standard_user", "secret_sauce")

@then("user redirects to dashboard where heading is displayed as Sauce Labs")
def verify_dashboard(page):
        with allure.step("Verify current URL is dashboard"):
           assert page.url == "https://www.saucedemo.com/inventory.html" 

@when("user clicks on hamburger icon")
@allure.step("Click hamburger menu icon")
def click_hamburger(page):
    try:
        menubar = HomePage(page)
        menubar.click_hamBurger_icon()
    except Exception as e:
        allure.attach(str(e), name="AssertionError", attachment_type=allure.attachment_type.TEXT)
        raise
        
@then("user should be able to see options like All items, About, Logout, Reset App state")
def verifyOptions(page):
    try:    
        menubar = HomePage(page)
        menubar.verify_navigationBarOptions()
    except Exception as e:
        allure.attach(str(e), name="AssertionError", attachment_type=allure.attachment_type.TEXT)
        raise

@when("user click on close button")
@allure.step("Click on close button")
def close_menubar(page):
     menubar = HomePage(page)
     menubar.close_hamBurger_icon()

@then("Navigation bar should get close")
def verify_hidden_close_button(page):
     menubar = HomePage(page)
     menubar.hidden_close_button()
