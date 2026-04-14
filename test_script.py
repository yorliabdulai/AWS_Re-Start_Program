from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()
    page.goto('file:///app/index.html')

    # Catch console errors
    page.on('pageerror', lambda err: print(f"Page Error: {err}"))

    page.locator('.carousel-next').click()
    page.locator('.carousel-prev').click()

    browser.close()
