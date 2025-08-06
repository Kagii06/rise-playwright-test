async def upload_file(page, xpath, file_path):
    async with page.expect_file_chooser() as fc_info:
        await page.get_by_label("Upload file").click()
        await page.locator(xpath).click()
        file_chooser = await fc_info.value
        await file_chooser.set_files(file_path)