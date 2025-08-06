import os
from dotenv import load_dotenv
from playwright.async_api import Page

from base.base_page import BasePage

# Load environment variables from .env file
load_dotenv()

"""
Page Object Model for the Rise Login page.
Path: /signin
"""
class LoginPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        # Locators
        self.email_input = page.locator('input[id="email"]')
        self.password_input = page.locator('input[id="password"]')
        self.signin_button = page.locator('button[type="submit"]')

    async def login(self):
        await self.page.goto("/")
        await self.email_input.fill(os.getenv("EMAIL"))
        await self.password_input.fill(os.getenv("PASSWORD"))
        await self.signin_button.click()
