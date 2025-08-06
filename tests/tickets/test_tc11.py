import pytest
import allure

from allure import step
from playwright.async_api import Page, expect

from data.data_tc10 import data_testcase_ten
from pages.dashboard_page import DashboardPage
from pages.login_page import LoginPage
from pages.shared_components.sidebar_menu import SidebarMenuOptions
from pages.tickets_page import TicketsPage

@allure.parent_suite("RISE project")
@allure.suite("Tickets feature")
@allure.epic("RISE project")
@allure.feature("Tickets feature")
@pytest.mark.asyncio
async def test_tc011(page: Page):
    login_page = LoginPage(page)
    dashboard_page = DashboardPage(page)
    tickets_page = TicketsPage(page)

    with step("# Pre-condition: Log in and go to Tickets page"):
        # Login
        await login_page.login()
        await expect(dashboard_page.projects_overview_text).to_be_visible()
        # Navigate to Ticket page
        await dashboard_page.sidebar_menu.navigate_to(SidebarMenuOptions.TICKETS_PAGE)
        with step("# Step 1: search ticket by client and verify ticket visibility"):
            await tickets_page.search_ticket_by_client()
            await tickets_page.verify_ticket_search_by_correct_client()
            # Attach screenshot
            await tickets_page.attach_screenshot("Step 1 succeeded")

        with step("# Step 2: click mark as closed and verify disappeared, notice closed success"):
            await tickets_page.mark_as_closed_ticket()
            await tickets_page.verify_ticket_disappeared_and_notice_closed_success()
            # Attach screenshot
            await tickets_page.attach_screenshot("Step 2 succeeded")
