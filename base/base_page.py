from playwright.async_api import Page, expect
from allure import attach, attachment_type
from pages.shared_components.sidebar_menu import SidebarMenu


class BasePage:
    def __init__(self, page: Page):
        self.page = page
        self.sidebar_menu = SidebarMenu(self.page)

    async def get_background_color(self, selector: str) -> str:
        return await self.page.evaluate(
            f"window.getComputedStyle(document.querySelector('{selector}')).backgroundColor"
        )

    async def attach_screenshot(self, screenshot_name: str):
        attach(
            await self.page.screenshot(),
            name=screenshot_name,
            attachment_type=attachment_type.PNG
        )

    async def attach_locator_screenshot(self, locator: str, screenshot_name: str):
        attach(
            await self.page.locator(locator).screenshot(),
            name=screenshot_name,
            attachment_type=attachment_type.PNG
        )


async def upload_file(page, xpath, file_path):
    async with page.expect_file_chooser() as fc_info:
        await page.get_by_label("Upload file").click()
        await page.locator(xpath).click()
        file_chooser = await fc_info.value
        await file_chooser.set_files(file_path)
