from conftest import BASE

def test_visitor_cannot_open_foreign_ticket(page):
    from pages.login_page import LoginPage
    LoginPage(page, BASE).login("visitor1", "visitorpass")
    resp = page.goto(f"{BASE}/tickets/999/")
    assert resp.status in (403, 404)