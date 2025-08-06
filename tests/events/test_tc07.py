import allure
import pytest
from allure import step
from playwright.async_api import Page, expect

from constant.TimeOut import timeConst
from pages.dashboard_page import DashboardPage
from pages.events_page import EventsPage
from pages.login_page import LoginPage
from pages.shared_components.sidebar_menu import SidebarMenuOptions

@allure.parent_suite("RISE project")
@allure.suite("Events feature")
@allure.epic("RISE project")
@allure.feature("Events feature")
@pytest.mark.asyncio
async def test_tc07(page: Page):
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

    with step("# Step 1 : Select the current date to open the Add event modal"):
        await page.locator(events_page.today_locator).click()
        await events_page.modal_content.wait_for(state='visible', timeout=timeConst["medium_time_sec"])
        await events_page.attach_screenshot("Step 1 : Select the current date to open the Add event modal")

    with step("# Step 2 : "):
        with step("# Step 2.1 : Confirm Start date in the modal are showing the current date"):
            await expect(events_page.txt_start_date).to_have_value(events_page.today_formatted)
            await events_page.attach_screenshot("Step 2.1 : Confirm Start date in the modal are showing the current date")


        with step("# Step 2.2 : Confirm End date in the modal are showing the current date"):
            await expect(events_page.txt_end_date).to_have_value(events_page.today_formatted)
            await events_page.attach_screenshot("Step 2.2 : Confirm End date in the modal are showing the current date")


    with step("# Step 3: Click the close button"):
        await page.get_by_role("button", name="Close").first.click()
        await events_page.attach_screenshot(" Step 3: Click the close button")

    with step("# Step 4: Verify that modal closed"):
        await expect(page.locator("div#ajaxModal .modal-content")).not_to_be_visible()
        await events_page.attach_screenshot("Step 4: Verify that modal closed")

