from pages.base_page import BasePage

class LoginPage(BasePage):
    USERNAME = 'input[name="username"]'
    PASSWORD = 'input[name="password"]'
    SUBMIT   = 'button[type="submit"]'

    def login(self, username, password):
        self.goto("/accounts/login/")
        self.page.get_by_label("Username").fill(username)  # семантический локатор
        self.page.get_by_label("Password").fill(password)
        self.page.get_by_role("button", name="Войти").click()
        self.page.wait_for_url("**/")  # явное ожидание редиректа