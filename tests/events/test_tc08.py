import pytest
import allure

from allure import step
from playwright.async_api import Page, expect

from pages.dashboard_page import DashboardPage
from pages.events_page import EventsPage
from pages.login_page import LoginPage
from pages.shared_components.sidebar_menu import SidebarMenuOptions

@allure.parent_suite("RISE project")
@allure.suite("Events feature")
@allure.epic("RISE project")
@allure.feature("Events feature")
@pytest.mark.asyncio
async def test_tc08(page: Page):
    login_page = LoginPage(page)
    dashboard_page = DashboardPage(page)
    events_page = EventsPage(page)

    with step("# Pre-condition: Log in and go to Events page"):
        # Login
        await login_page.login()
        await expect(dashboard_page.projects_overview_text).to_be_visible()
        # Navigate to Events page
        await dashboard_page.sidebar_menu.navigate_to(SidebarMenuOptions.EVENTS_PAGE)
        await expect(events_page.page_title).to_be_visible()

    with step("# Step 1 : Delete added event"):
        event_text = await events_page.event_title.text_content()
        await events_page.event_title.click()
        await events_page.btn_delete_event.click()
        await events_page.btn_confirm_delete.click()
        await events_page.attach_screenshot(" Step 1 : Delete added event")

        with step("# Step 2:"):
            with step("# Step 2.1: Confirm deletion success."):
                deleted_event = events_page.deleted_event(event_text)
                await expect(deleted_event).not_to_be_attached()
                await events_page.attach_screenshot("Step 2.1: Confirm deletion success")

            with step("# Step 2.2: Displays the yellow message 'The event has been deleted.'"):
                await expect(events_page.message_alert).to_be_visible()
                await expect(events_page.message_alert).to_have_text("The event has been deleted.")
                await events_page.attach_screenshot("Step 2.2: Displays the yellow message 'The event has been deleted.")


