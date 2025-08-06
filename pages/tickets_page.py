from playwright.async_api import Page, expect
from base.base_page import BasePage
from data.data_tc09 import data_testcase_nine
from data.data_tc10 import data_testcase_ten
from data.data_tc11 import data_testcase_eleven
from pages.common_page import upload_file

"""
Page Object Model for the Rise Events page.
Path: /events
"""


class TicketsPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.page = page

        # Locators for Test Case 09
        self.ticket_add_button = page.locator("//a[@title='Add ticket' and @class='btn btn-default']")
        self.title_input = page.get_by_placeholder("title")
        self.client_dropdown = page.locator("span#select2-chosen-17")
        self.client_input = page.locator("input#s2id_autogen17_search")
        self.request_by_dropdown = page.locator("div#s2id_requested_by_id")
        self.request_by_value = page.get_by_text("Phan Ta Nhat")
        self.ticket_type_dropdown = page.locator("div#s2id_autogen12")
        self.ticket_type_value = page.locator("//div[text()='General Support']")
        self.description_input = page.get_by_placeholder("Description")
        self.assign_dropdown = page.locator("div#s2id_autogen14")
        self.assign_value = page.locator("//div[text()='Anh Tester Admin ']")
        self.upload_file = "//span[text()='Upload File']"
        self.save_button = page.locator("//button[@type='submit']")
        self.successful_notification = page.locator("//div[@class='circle-done ok']")
        self.modal_ticket = page.locator("//div[@class='modal-dialog modal-lg']//div[@class='modal-content']")
        self.ticket_visibility_by_title = page.locator(
            f"//td[@class=' all']//a[text()='{data_testcase_nine['title']}']"
        )
        self.ticket_status_new = page.locator(
            f"//a[text()='{data_testcase_nine['title']}']/../..//td[@class=' w5p']//span")

        # Locators for Test Case 10
        self.description_textarea = page.locator("textarea#description")
        self.post_comment_button = page.get_by_role("button", name=" Post Comment")
        self.notice_closed = page.locator("//div[text()='The comment has been submitted.']")
        self.closed_button = page.get_by_role("button", name="Close")
        self.status_comment = page.locator("//strong[text()='Status: ']/..//span")
        # Locators for Test Case 11
        self.client_dropdown_search = page.locator("span#select2-chosen-4")
        self.client_input_search = page.locator("input#s2id_autogen4_search")
        self.client_value_search = page.locator("//div[@class='select2-result-label']//span")
        self.ticket_search_by_correct_client = page.locator(
            f"//td[@class=' all']//a[text()='{data_testcase_nine['title']}']"
        )
        self.icon_setting_close = page.locator("//span[@class='dropdown inline-block']")
        self.mark_as_closed_button = page.locator("//li[@role='presentation']//a[@title='Mark as Closed']")
        self.notice_closed_success = page.locator("//div[@role='alert']//div[@class='app-alert-message']")

    async def select_value_dropdown(self, value):
        locator = self.page.locator(f"//span[text()='{value}']/..")
        await locator.click()

    async def enter_ticket_type_data(self, data):
        await self.title_input.fill(data["title"])
        await self.client_dropdown.click()
        await self.client_input.fill(data["client"])
        await self.select_value_dropdown(data["value_client"])
        await self.request_by_dropdown.click()
        await self.request_by_value.click()
        await self.ticket_type_dropdown.click()
        await self.ticket_type_value.click()
        await self.description_input.fill(data["description"])
        await self.assign_dropdown.click()
        await self.assign_value.click()
        await upload_file(self.page, self.upload_file, data["file_path"])
        await self.save_button.click()

    async def verify_information_visibility(self):
        await expect(self.successful_notification).to_be_visible()
        await expect(self.modal_ticket).not_to_be_visible()
        await expect(self.ticket_visibility_by_title).to_be_visible()

    async def enter_content_and_post_comment(self, data):
        await self.description_textarea.fill(data["content_comment"])
        await self.post_comment_button.click()

    async def verify_notice_visibility_and_click_close(self):
        await expect(self.notice_closed).to_be_visible()
        await self.closed_button.click()
        await expect(self.notice_closed).not_to_be_visible()


    async def search_ticket_by_client(self):
        await self.client_dropdown_search.click()
        await self.client_input_search.fill(data_testcase_eleven["value_client"])
        await self.client_value_search.click()

    async def verify_ticket_search_by_correct_client(self):
        await expect(self.ticket_search_by_correct_client).to_be_visible()
        await self.page.wait_for_timeout(2000)

    async def mark_as_closed_ticket(self):
        await self.icon_setting_close.click()
        await self.mark_as_closed_button.click()

    async def verify_ticket_disappeared_and_notice_closed_success(self):
        await expect(self.ticket_search_by_correct_client).not_to_be_visible()
        await expect(self.notice_closed_success).to_be_visible()
