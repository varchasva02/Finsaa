from playwright.sync_api import sync_playwright
import os

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()

        # Get absolute path to the file
        file_path = os.path.abspath("FINAL/cars.html")
        page.goto(f"file://{file_path}")

        # Simulate scrolling to trigger animations
        page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
        page.wait_for_timeout(1000) # Wait for animations

        # Take a full page screenshot
        screenshot_path = "/home/jules/verification/cars_screenshot.png"
        page.screenshot(path=screenshot_path, full_page=True)
        print(f"Screenshot saved to {screenshot_path}")

        browser.close()

if __name__ == "__main__":
    run()
