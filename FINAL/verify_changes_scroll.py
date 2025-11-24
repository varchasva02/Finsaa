from playwright.sync_api import sync_playwright
import os
import time

def run(playwright):
    browser = playwright.chromium.launch()
    page = browser.new_page()

    # Get absolute path to the HTML file
    cwd = os.getcwd()
    file_path = f"file://{cwd}/FINAL/index.html"

    print(f"Navigating to: {file_path}")
    page.goto(file_path)

    # Wait for the hero section to be visible
    try:
        page.wait_for_selector(".hero.visible", timeout=2000)
    except:
        pass

    # Scroll down slowly to trigger all animations
    for i in range(10):
        page.mouse.wheel(0, 500)
        time.sleep(0.2)

    # Wait a bit for transitions to finish
    time.sleep(1)

    # Take a screenshot
    screenshot_path = "/home/jules/verification/index_full_screenshot.png"
    page.screenshot(path=screenshot_path, full_page=True)
    print(f"Screenshot saved to {screenshot_path}")

    browser.close()

with sync_playwright() as playwright:
    run(playwright)
