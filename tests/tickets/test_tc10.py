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
async def test_tc10(page: Page):
    login_page = LoginPage(page)
    dashboard_page = DashboardPage(page)
    tickets_page = TicketsPage(page)

    with step("# Pre-condition: Log in and go to Tickets page"):
        # Login
        await login_page.login()
        await expect(dashboard_page.projects_overview_text).to_be_visible()
        # Navigate to Ticket page
        await dashboard_page.sidebar_menu.navigate_to(SidebarMenuOptions.TICKETS_PAGE)
        with step("# Step 1: #  Click ticket"):
            await tickets_page.ticket_visibility_by_title.click()
            # Attach screenshot
            await tickets_page.attach_screenshot("Step 1 succeeded")

        with step("# Step 2: # Enter content and post comment and verify notice visibility and click close"):
            await tickets_page.enter_content_and_post_comment(data_testcase_ten)
            await tickets_page.verify_notice_visibility_and_click_close()
            # Attach screenshot
            await tickets_page.attach_screenshot("Step 2 succeeded")
        with step("# Step 3: Reload file and verify staus open"):
            await page.reload()
            await expect(tickets_page.status_comment).to_have_text(data_testcase_ten["status_comment"])
            # Attach screenshot
            await tickets_page.attach_screenshot("Step 3 succeeded")