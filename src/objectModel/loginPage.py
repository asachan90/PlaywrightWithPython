class LoginPage:
    
    def __init__(self, page):
        self.page = page
        self.username = "#user-name"
        self.password = "#password"
        self.loginButton = "#login-button"

    def navigate(self):
        self.page.goto("https://www.saucedemo.com/")

    def login(self, username, pwd):
        self.page.fill(self.username, username)
        self.page.fill(self.password, pwd)
        self.page.click(self.loginButton)


