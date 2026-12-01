from pages.base_page import BasePage

class AnimalsPage(BasePage):
    def open(self):
        self.goto("/animals/")
        self.page.wait_for_load_state("networkidle")

    def click_add(self):
        self.page.get_by_role("link", name="Добавить животное").click()
        self.page.wait_for_url("**/animals/create/")