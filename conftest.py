import pytest
from playwright.sync_api import sync_playwright

@pytest.fixture(scope="session")
def browser():
    # like beforeAll
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        yield browser

        # like afterAll
        browser.close()

@pytest.fixture(scope="function")
def page(browser):
    # like beforeEach
    context = browser.new_context()
    page = context.new_page()

    yield page

    # like afterEach
    context.close()


# Custom hook to log test start/end automatically
@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_call(item):
    print(f">>> Starting Test: {item.name}")
    yield
    print(f">>> Finished Test: {item.name}")


# Optional: run a hook before each test without passing fixture
@pytest.fixture(autouse=True)
def log_test_start_end():
    print(">>> Log Hook: Test Starting")
    yield
    print(">>> Log Hook: Test Finished")

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    if rep.when == "call" and rep.failed:
        page = item.funcargs.get("page", None)
        if page:
            screenshot_path = f"screenshots/{item.name}.png"
            page.screenshot(path=screenshot_path)
            # attach screenshot to Allure
            import allure
            allure.attach.file(screenshot_path, name=item.name, attachment_type=allure.attachment_type.PNG)
