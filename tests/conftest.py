import re
import allure
import pytest
import shutil
from pathlib import Path
from playwright.async_api import expect, async_playwright

# Set 10-second timeout for Playwright assertions
expect.set_options(timeout=10_000)

# Regex for matching 'test-failed-<number>.png' files
SCREENSHOT_NAME_PATTERN = re.compile(r"^test-failed-\d+\.png$")

"""
Copy environment.properties to allure-results.
"""
def copy_environment_properties(allure_dir_path: Path) -> None:
    try:
        # Define source and destination paths
        source_env_file = Path("allure-report/environment.properties")
        dest_env_file = allure_dir_path / "environment.properties"

        # Copy file if it exists
        if source_env_file.exists():
            shutil.copy2(source_env_file, dest_env_file)
            print(f"Copied {source_env_file} to {dest_env_file}")
        else:
            print(f"Source file {source_env_file} does not exist, skipping copy")
    except Exception as e:
        # Log copy error
        print(f"Error copying environment.properties: {e}")

"""
Attach matching PNG screenshots to Allure report.
"""
def attach_screenshots_to_allure(artifacts_dir: str) -> None:

    # Skip if artifacts_dir is invalid
    if not artifacts_dir:
        return

    artifacts_dir_path = Path(artifacts_dir)
    if not artifacts_dir_path.is_dir():
        return

    try:
        # Attach each matching screenshot
        for file in artifacts_dir_path.glob("test-failed-*.png"):
            if SCREENSHOT_NAME_PATTERN.match(file.name):
                with file.open("rb") as image_file:
                    allure.attach(
                        image_file.read(),
                        name=file.name,
                        attachment_type=allure.attachment_type.PNG
                    )
    except Exception as e:
        # Log attachment error
        print(f"Error attaching screenshot: {e}")


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_teardown(item):
    """Handle test teardown: copy env properties and attach screenshots."""
    # Complete test teardown
    yield

    # Copy environment properties
    allure_dir_path = Path("allure-results")
    copy_environment_properties(allure_dir_path)

    # Attach screenshots
    artifacts_dir = item.funcargs.get("output_path")
    attach_screenshots_to_allure(artifacts_dir)