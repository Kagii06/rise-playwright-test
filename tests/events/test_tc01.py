import pytest
import allure

from allure import step
from playwright.async_api import Page, expect

from data.data_tc01 import data
from pages.dashboard_page import DashboardPage
from pages.events_page import EventsPage
from pages.login_page import LoginPage
from pages.shared_components.sidebar_menu import SidebarMenuOptions

from utils.json_util import read_json

test_tc01_data = read_json("events/test_tc01.json")


@allure.parent_suite("RISE project")
@allure.suite("Events feature")
@allure.epic("RISE project")
@allure.feature("Events feature")
@pytest.mark.asyncio
async def test_tc01(page: Page):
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

    with step("# Step 1:"):
        with step("# Step 1.1: Verify month year now and click < >> "):
            await expect(events_page.calendar_title).to_have_text(data["month_year_now"])
            await events_page.pev_month_button.click()
            await events_page.click_btn_next_month_multiple_times(2)
            # Attach screenshot
            await events_page.attach_screenshot("Step 1.1 succeeded")

        with step("# Step 1.2: verify month_year_ next with locator visibility"):
            await expect(events_page.calendar_title).to_have_text(data["expected_month_year_next"])

            # Attach screenshot
            await events_page.attach_screenshot("Step 1.2 succeeded")

    with step("# Step 2:"):
        with step("# Step 2.1: Tap the > button 3 times"):
            await events_page.click_btn_next_month_multiple_times(3)
            # Attach screenshot
            await events_page.attach_screenshot("Step 2.1 succeeded")

        with step("# Step 2.2: Verification has been moved to the next 4 months"):
            await expect(events_page.calendar_title).to_have_text(data["expected_next_four_year"])
            # Attach screenshot
            await events_page.attach_screenshot("Step 2.2 succeeded")
        with step("# Step 2.2: Click [today] and verify that today is displayed in correct color"):
            await events_page.today_button.click()
            # Verify today is displayed
            today_selector = 'td[class*="today"]'
            await expect(page.locator(today_selector)).to_have_text(data["expected_today"])
            await expect(page.locator(today_selector)).to_have_css("background-color",
                                                                 data["expected_color"])

            # Attach screenshot
            await events_page.attach_locator_screenshot(today_selector, "Step 2.2 succeeded")
