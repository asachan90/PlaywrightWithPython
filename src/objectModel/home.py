import allure

class HomePage:
    
    def __init__(self, page):
        self.page = page
        self.hamburgerIcon = "#react-burger-menu-btn"
        self.closeHumBurgerIcon = "#react-burger-cross-btn"
        self.navigationOptions = ".bm-item-list a"

    def click_hamBurger_icon(self):
        self.page.click(self.hamburgerIcon);
        print('Clicked on Hamburger Icon')

    def verify_navigationBarOptions(self):
        options = self.page.locator(self.navigationOptions).all_inner_texts()
        expectedList = ['All Items, Logout, Reset App State, About']
        errors = []
        allure.attach(str(options), name = "Options visible", attachment_type=allure.attachment_type.TEXT)
        if "All Items" not in options:
            errors.append("All items missing")
        if "About" not in options:
            errors.append("About missing")
        if "Logout" not in options:
            errors.append("Logout missing")
        if "Reset App State" not in options:
            errors.append("Reset App state missing")

        if errors:
            allure.attach("\n".join(errors), name="Soft Assertion Failures",
                        attachment_type=allure.attachment_type.TEXT)
            assert not errors, f"Soft assertion failures:\n{errors}"
        screenshot = self.page.screenshot(full_page = True)
        allure.attach(screenshot, name="Options Screenshot", attachment_type=allure.attachment_type.PNG)


    def close_hamBurger_icon(self):
        self.page.click(self.closeHumBurgerIcon)
        print('Clicked on Close Hamburger Icon')

    def hidden_close_button(self):
        with allure.step("Verify current URL is dashboard"):
            assert not self.page.locator("#loading-spinner").is_visible() 