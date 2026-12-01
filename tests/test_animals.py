from conftest import BASE

def test_admin_can_create_animal(page, unique_name):
    from pages.login_page import LoginPage
    from pages.animals_page import AnimalsPage

    LoginPage(page, BASE).login("admin", "adminpass")
    ap = AnimalsPage(page, BASE)
    ap.open()
    ap.click_add()

    page.get_by_label("Имя").fill(unique_name)
    page.get_by_label("Вид").fill("Тест")
    page.get_by_label("Семейство").fill("Тест")
    page.get_by_label("Возраст").fill("5")
    page.get_by_label("Страна происхождения").fill("BY")
    page.get_by_role("button", name="Сохранить").click()

    page.wait_for_url("**/animals/")
    assert unique_name in page.locator("h2").all_inner_texts()