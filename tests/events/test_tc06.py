import pytest
import allure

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
async def test_tc06(page: Page):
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
        print(events_page.modal_content)
        await page.locator(events_page.today_locator).click()
        await events_page.modal_content.wait_for(state='visible', timeout=timeConst["medium_time_sec"])
        await events_page.attach_screenshot("Step 1 : Select the current date to open the Add event modal")


    with step("# Step 2 : Click outside the modal"):
        box = await events_page.modal_content.bounding_box()
        print("Box:", box)
        await page.mouse.click(box["x"] - 10, box["y"] + 10)
        await events_page.attach_screenshot(" Step 2 : Click outside the modal")


    with step("# Step 3: Modal cannot be closed"):
            await expect(events_page.modal_content).to_be_visible()
            await events_page.attach_screenshot("Step 3: Modal cannot be closed")





