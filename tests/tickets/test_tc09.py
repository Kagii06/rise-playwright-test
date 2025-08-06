import pytest
import allure

from allure import step, attach, attachment_type
from playwright.async_api import Page, expect

from pages.dashboard_page import DashboardPage
from pages.login_page import LoginPage
from pages.shared_components.sidebar_menu import SidebarMenuOptions
from pages.tickets_page import TicketsPage
from data.data_tc09 import data_testcase_nine
from utils.json_util import read_json

test_tc01_data = read_json("events/test_tc01.json")


@allure.parent_suite("RISE project")
@allure.suite("Tickets feature")
@allure.epic("RISE project")
@allure.feature("Tickets feature")
@pytest.mark.asyncio
async def test_tc09(page: Page):
    login_page = LoginPage(page)
    dashboard_page = DashboardPage(page)
    tickets_page = TicketsPage(page)

    with step("# Pre-condition: Log in and go to Tickets page"):
        # Login
        await login_page.login()
        await expect(dashboard_page.projects_overview_text).to_be_visible()
        # Navigate to Ticket page
        await dashboard_page.sidebar_menu.navigate_to(SidebarMenuOptions.TICKETS_PAGE)
        with step("# Step 1: #  Click add ticket and  # verify modal visibility"):
            await tickets_page.ticket_add_button.click()
            await expect(tickets_page.modal_ticket).to_be_visible()
            # Attach screenshot
            await tickets_page.attach_screenshot("Step 1 succeeded")

        with step("# Step 2: Fill information ticket and verify information visibility"):
            await tickets_page.enter_ticket_type_data(data_testcase_nine)
            await tickets_page.verify_information_visibility()
            # Attach screenshot
            await tickets_page.attach_screenshot("Step 2 succeeded")
        with step("# Step 3: Verify New status is yellow"):
            await expect(tickets_page.ticket_status_new).to_have_css("background-color",
                                                                     data_testcase_nine["expected_color"])
            # Attach screenshot
            await tickets_page.attach_screenshot("Step 3 succeeded")