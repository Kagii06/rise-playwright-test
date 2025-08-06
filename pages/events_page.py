import calendar
from datetime import datetime

from playwright.async_api import Page, expect

from base.base_page import BasePage

"""
Page Object Model for the Rise Events page.
Path: /events
"""


class EventsPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        # Locators
        self.page_title = page.get_by_text('Event calendar')
        self.pev_month_button = page.get_by_role("button", name="prev")
        self.next_month_button = page.get_by_role("button", name="next")
        self.today_button = page.get_by_role("button", name="today")
        self.calendar_title = page.locator('h2[class*="title"]')

        # testcase 2
        self.week_button = page.get_by_role("button", name="week")
        self.month_button = page.get_by_role("button", name="month")
        self.day_button = page.get_by_role("button", name="day", exact=True)

        # add event element
        self.btn_add_event = page.locator('a.btn.add-btn', has_text="Add event")
        # modal element
        self.txt_title = page.get_by_placeholder("title")
        self.txt_cycles = page.get_by_placeholder("Cycles")
        self.txt_description = page.get_by_placeholder("Description")
        self.btn_upload_file = page.get_by_text("Upload File")
        self.modal_content = page.locator("#ajaxModal .modal-content")
        self.cbb_client = page.locator("//div[label[text()='Client']]/parent::div//span[@class='select2-chosen']")
        self.txt_client = page.locator("//input[contains(@class,'select2-focused')]")
        self.chk_repeat = page.locator("//div[label[text()='Repeat']]/parent::div//input")
        self.btn_color = page.locator("//span[@data-color=\"#2d9cdb\"]")
        self.cbb_time_repeat = page.locator("//div[contains(@class,'recurring_element')]")
        self.chk_only_me = page.get_by_text("Only me")
        self.opt_time_repeat = page.locator("//div[text()='Year(s)']")
        self.txt_start_date = page.get_by_placeholder("Start date")
        self.txt_start_time = page.get_by_placeholder("Start time")
        self.txt_end_time = page.get_by_placeholder("End time")
        self.txt_location = page.get_by_placeholder("Location")
        self.repeat_every_field = page.get_by_placeholder("Repeat every")
        self.txt_end_date = page.get_by_placeholder("End date")
        self.btn_save = page.locator("//button[@type='submit']")
        self.event_title = page.locator("//span[contains(text(),'Event_')]").first
        self.btn_delete_event = page.locator('a', has_text=" Delete event")
        self.btn_confirm_delete = page.locator('button', has_text=" Yes")
        # message alert element
        self.message_alert = page.locator("div.alert-warning")
        self.title_error_message = page.locator("#title-error")
        self.start_date_error_message = page.locator("#start_date-error")
        self.end_date_error_message = page.locator("#end_date-error")

        self.today = datetime.today()
        self.today_str, self.today_formatted = self.get_today_info()
        self.today_locator = f'//a[text()="{self.today_str}"]'
        self.last_day_str, self.last_day_formatted = self.get_last_day_info()
        self.last_day_locator = f'//a[text()="{self.last_day_str}"]'

    def deleted_event(self, event_text: str):
        # Trả về locator của event theo tên
        return self.page.locator(f"//span[text()='{event_text}']")

    def get_today_info(self):
        return str(self.today.day), self.today.strftime('%Y-%m-%d')

    def get_last_day_info(self):
        last_day = calendar.monthrange(self.today.year, self.today.month)[1]
        last_day_date = self.today.replace(day=last_day)
        return str(last_day), last_day_date.strftime('%Y-%m-%d')

    async def upload_event_file(self, page, file_path):
        async with page.expect_file_chooser() as fc_info:
            await self.btn_upload_file.click()
        file_chooser = await fc_info.value
        await file_chooser.set_files(file_path)

    async def fill_event_form(self, page, day_str, day_formatted, data):
        await self.txt_title.fill(data["title"])
        await self.txt_start_date.click()
        await self.txt_start_date.fill(day_formatted)
        await page.keyboard.press("Enter")
        await self.txt_end_date.click()
        await self.txt_end_date.fill(day_formatted)
        await page.keyboard.press("Enter")

    async def fill_all_information_event_form(self, page, last_day_str, last_day_formatted, data):
        await self.txt_title.fill(data["title"])
        await self.txt_description.fill(data["description"])
        await self.txt_start_date.click()
        await self.txt_start_date.fill(last_day_formatted)
        await page.keyboard.press("Enter")
        await self.txt_end_date.click()
        await self.txt_end_date.fill(last_day_formatted)
        await page.keyboard.press("Enter")
        await self.txt_start_time.fill(data["start_time"])
        await self.txt_end_time.fill(data["end_time"])
        await self.txt_location.fill(data["location"])

    async def select_client(self, client_name):
        await self.cbb_client.click()
        await self.txt_client.wait_for(state="visible")
        await self.txt_client.fill(client_name)
        await self.txt_client.press("Enter")

    async def setup_repeat_event(self, repeat_every):
        await self.chk_only_me.check()
        await self.chk_repeat.check()
        await self.repeat_every_field.fill(repeat_every)
        await self.cbb_time_repeat.click()
        await self.opt_time_repeat.click()
        await self.txt_cycles.fill(repeat_every)

    async def click_color_tag_by_hex(self, page, color_hex: str):
        # selector dựa vào data-color attribute
        selector = f"span.color-tag.clickable.mr15[data-color='{color_hex}']"
        locator = page.locator(selector)
        await locator.wait_for(state="visible")
        await locator.click()
        print(f"Đã click vào thẻ span có màu {color_hex}")

    async def verify_event_created(self, page, day_str, title):
        xpath_day_cell = f"//div[a[text()='{day_str}']]"
        event_xpath = f"{xpath_day_cell}/parent::div//span[text()=' {title}']"
        print("XPath đang kiểm tra:", event_xpath)  # DEBUG
        await expect(page.locator(event_xpath)).to_be_visible()
