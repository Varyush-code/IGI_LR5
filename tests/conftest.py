import pytest, uuid
from playwright.sync_api import sync_playwright

BASE = "http://localhost:8000"

@pytest.fixture(scope="session")
def browser():
    with sync_playwright() as p:
        b = p.chromium.launch()
        yield b
        b.close()

@pytest.fixture
def page(browser, request):
    ctx = browser.new_context()
    pg = ctx.new_page()
    yield pg
    if request.node.rep_call.failed:
        pg.screenshot(path=f"screenshots/{request.node.name}.png", full_page=True)
    ctx.close()

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, f"rep_{rep.when}", rep)

@pytest.fixture
def unique_name():
    return f"Animal_{uuid.uuid4().hex[:8]}"