from playwright.async_api import Page
from base.base_page import BasePage

"""
Page Object Model for the Rise Dashboard page.
Path: /dashboard
"""
class DashboardPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        # Locators
        self.projects_overview_text = page.get_by_text('Projects Overview')