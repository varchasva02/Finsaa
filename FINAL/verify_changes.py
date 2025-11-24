from playwright.sync_api import sync_playwright
import os

def run(playwright):
    browser = playwright.chromium.launch()
    page = browser.new_page()

    # Get absolute path to the HTML file
    cwd = os.getcwd()
    file_path = f"file://{cwd}/FINAL/index.html"

    print(f"Navigating to: {file_path}")
    page.goto(file_path)

    # Wait for the hero section to be visible and animated
    # We added .visible class via JS, so we wait for that
    try:
        page.wait_for_selector(".hero.visible", timeout=2000)
        print("Animation triggered.")
    except Exception as e:
        print("Animation might not have triggered (js execution?), taking screenshot anyway.")

    # Take a screenshot
    screenshot_path = "/home/jules/verification/index_screenshot.png"
    page.screenshot(path=screenshot_path, full_page=True)
    print(f"Screenshot saved to {screenshot_path}")

    browser.close()

with sync_playwright() as playwright:
    run(playwright)
