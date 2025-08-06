from playwright.async_api import Page
from enum import Enum

"""
Define the Enum for allowed sidebar menu options
"""
class SidebarMenuOptions(Enum):
    DASHBOARD_PAGE = "Dashboard"
    EVENTS_PAGE = "Events"
    TICKETS_PAGE = "Tickets"
    NOTES_PAGE = "Notes"

"""
Page Object Model for the Rise Sidebar Menu.
"""
class SidebarMenu:
    def __init__(self, page: Page):
        self.page = page

    async def navigate_to(self, sidebar_menu_option: SidebarMenuOptions):
        await self.page.locator(f"//span[text()='{sidebar_menu_option.value}']/..").click()