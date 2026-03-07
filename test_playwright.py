import asyncio
from playwright.async_api import async_playwright

async def run():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()
        await page.goto("file:///app/index.html")
        await page.screenshot(path="screenshot-main.png")

        # Open modal
        await page.click(".carousel-item")
        await page.screenshot(path="screenshot-modal.png")

        # Test keyboard nav
        await page.keyboard.press("Escape") # Doesn't do anything currently but shouldn't crash

        # Tab testing
        await page.keyboard.press("Tab")
        await page.screenshot(path="screenshot-tab.png")

        await browser.close()

asyncio.run(run())
