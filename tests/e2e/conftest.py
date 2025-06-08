import pytest
from playwright.sync_api import Browser, BrowserContext, Page


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    """Configure browser context to ignore HTTPS errors"""
    return {
        **browser_context_args,
        "ignore_https_errors": True,
    }
