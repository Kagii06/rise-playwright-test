import logging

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
async def test_tc04(page: Page):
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

    with step("# Step 1 : Click on Add event button"):
        await events_page.btn_add_event.click()
        await events_page.attach_screenshot(" Step 1 : Click on Add event button")


    with step("# Step 2 : Confirm that an Add event modal is displayed"):
        await expect(events_page.modal_content).to_be_visible()
        await events_page.attach_screenshot(" Step 2 : Confirm that an Add event modal is displayed")


    with step("# Step 3 : Without entering any information, click the Save button"):
        await events_page.btn_save.click()
        await events_page.attach_screenshot(" Step 3 : Without entering any information, click the Save button")


    with step("# Step 4: "):
        with step("# Step 4.1: Confirm error message display in the items: title"):
            await expect(events_page.title_error_message).to_be_visible()
            await expect(events_page.title_error_message).to_have_text("This field is required.")
            await events_page.attach_screenshot("Step 4.1: Confirm error message display in the items: title")

        with step("# Step 4.2: Confirm error message display in the items: start date"):
            await expect(events_page.start_date_error_message).to_be_visible()
            await expect(events_page.start_date_error_message).to_have_text("This field is required.")
            await events_page.attach_screenshot(" Step 4.2: Confirm error message display in the items: start date")

        with step("# Step 4.3: Confirm error message display in the items: end date"):
            try:
                await expect(events_page.end_date_error_message).to_be_visible()
            except Exception as e:
                logging.error("BUG: The 'end_date-error' error message is not displayed as expected.")
                raise e
            await events_page.attach_screenshot("Step 4.3: Confirm error message display in the items: end date")







