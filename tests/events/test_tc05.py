import pytest
import allure

from allure import step
from playwright.async_api import Page, expect
from data.events.eventdata import generate_event_data

from data.events.event import event_data
from pages.dashboard_page import DashboardPage
from pages.events_page import EventsPage
from pages.login_page import LoginPage
from pages.shared_components.sidebar_menu import SidebarMenuOptions

@allure.parent_suite("RISE project")
@allure.suite("Events feature")
@allure.epic("RISE project")
@allure.feature("Events feature")
@pytest.mark.asyncio
async def test_tc05(page: Page):
    login_page = LoginPage(page)
    dashboard_page = DashboardPage(page)
    events_page = EventsPage(page)
    events_data = generate_event_data()

    with step("# Pre-condition: Log in and go to Events page"):
        # Login
        await login_page.login()
        await expect(dashboard_page.projects_overview_text).to_be_visible()
        # Navigate to Events page
        await dashboard_page.sidebar_menu.navigate_to(SidebarMenuOptions.EVENTS_PAGE)
        await expect(events_page.page_title).to_be_visible()

    with step("# Step 1 : Click on Add event button"):
        await events_page.btn_add_event.click()
        await events_page.attach_screenshot("Step 1 : Click on Add event button")

    with step("# Step 2 : Enter only the required information, click Save button"):
        # Enter only required information
        await events_page.fill_event_form(page, events_page.today_str, events_page.today_formatted, events_data)
        # Click on the Save button
        await events_page.btn_save.click()
        await events_page.attach_screenshot("Step 2 : Enter only the required information, click Save button")

    with step("# Step 3: Verify that event added successfully"):
        # Confirm event added successfully
        # await events_page.verify_event_created(page, events_page.today_str, event_data["title"])
        await events_page.verify_event_created(page, events_page.today_str, events_data["title"])
        await events_page.attach_screenshot("Step 3: Verify that event added successfully")








