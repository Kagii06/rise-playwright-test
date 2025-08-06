import pytest
import allure

from allure import step, attach, attachment_type
from playwright.async_api import Page, expect
from data.data_tc02 import data_testcase_two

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
async def test_tc02(page: Page):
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

        with step("# Step 1: # click week and verify visibility weekly schedule"):
            await events_page.week_button.click()
            await expect(events_page.calendar_title).to_have_text(data_testcase_two["expected_title_week"])
            # Attach screenshot
            await events_page.attach_screenshot("Step 1.1 succeeded")


        with step("# Step 2: Click month and verify visibility weekly schedule"):
            await events_page.month_button.click()
            await expect(events_page.calendar_title).to_have_text(data_testcase_two["expected_title_month"])
            # Attach screenshot
            await events_page.attach_screenshot("Step 2 succeeded")

        with step("# Step 3: Click day and verify visibility day schedule"):
            await events_page.day_button.click()
            await expect(events_page.calendar_title).to_have_text(data_testcase_two["expected_title_day"])
            # Attach screenshot
            await events_page.attach_screenshot("Step 3 succeeded")