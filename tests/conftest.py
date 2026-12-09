import os
from uuid import uuid4

import pytest
from playwright.sync_api import expect, sync_playwright

from ui_tests.pages.dashboard_page import DashboardPage


UI_TIMEOUT_MS = 12_000
expect.set_options(timeout=UI_TIMEOUT_MS)


@pytest.fixture(scope="session")
def browser():
    proxy = os.getenv("IPS_TEST_PROXY")
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(
            executable_path=os.getenv("IPS_CHROMIUM_EXECUTABLE"),
            proxy={"server": proxy} if proxy else None,
        )
        yield browser
        browser.close()


@pytest.fixture
def context(browser):
    context = browser.new_context()
    yield context
    context.close()


@pytest.fixture
def page(context):
    page = context.new_page()
    page.set_default_timeout(UI_TIMEOUT_MS)
    page.set_default_navigation_timeout(25_000)
    return page


@pytest.fixture
def dashboard(page):
    dashboard = DashboardPage(page)
    dashboard.open()
    dashboard.select_pump(f"ui-tests-{uuid4().hex}")
    dashboard.expect_no_reading()
    return dashboard
