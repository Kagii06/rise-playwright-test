import pytest
import allure

from allure import step
from playwright.async_api import Page, expect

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
async def test_tc03(page: Page):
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

    with step("# Step 1 : Select the last day of the current month "):
        # Click on the last day of the month
        await page.locator(events_page.last_day_locator).click()
        await events_page.attach_screenshot("Step 1 : Select the last day of the current month")

    with step("# Step 2 : Confirm an Add event modal appears"):
        await expect(events_page.modal_content).to_be_visible()
        await events_page.attach_screenshot(" Step 2 : Confirm an Add event modal appears")

    with step("# Step 3: Enter all the information to Add event"):
        await events_page.fill_all_information_event_form(page, events_page.last_day_str, events_page.last_day_formatted, event_data)
        await events_page.select_client(event_data["client_name"])
        await events_page.setup_repeat_event(event_data["repeat_every"])
        await events_page.upload_event_file(page, event_data["file_path"])
        await events_page.click_color_tag_by_hex(page, event_data["color"])
        await events_page.btn_save.click()
        await events_page.attach_screenshot("Step 3: Enter all the information to Add event")

    with step("# Step 4: Confirm the event is added successfully"):
        await events_page.verify_event_created(page, events_page.last_day_str, event_data["title"])
        await events_page.attach_screenshot("Step 4: Confirm the event is added successfully")








