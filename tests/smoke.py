from pathlib import Path
from playwright.sync_api import sync_playwright
import os

with sync_playwright() as p:
    browser = p.chromium.launch(executable_path=os.getenv("CHROMIUM_PATH"))
    page = browser.new_page()
    errors = []
    page.on("pageerror", lambda exc: errors.append(str(exc)))
    page.route("https://**/*", lambda route: route.abort())
    page.goto(Path("index.html").resolve().as_uri())
    page.fill("#entry", "Miss Misery")
    page.select_option("#kind", "track")
    page.click("form button")
    page.click("#all")
    assert "Miss%20Misery" in page.locator("#list a").first.get_attribute("href")
    page.fill("#list input", "https://youtu.be/abcdefghijk")
    page.get_by_text("Use recording", exact=True).click()
    assert page.get_by_text("Play", exact=True).is_visible()
    page.select_option("#kind", "auto")
    page.fill("#entry", "https://open.spotify.com/playlist/abc")
    page.click("form button")
    page.wait_for_selector("#manual")
    assert "unavailable" in page.inner_text("#note")
    page.route("https://open.spotify.com/**", lambda r: r.fulfill(
        json={"title": "Demo"}, headers={"Access-Control-Allow-Origin": "*"}))
    page.click("form button")
    page.get_by_text("Demo", exact=True).wait_for()
    page.fill("#tracks", "One | Artist\nTwo | Artist")
    page.click("#add")
    assert page.locator(".row").count() == 2
    assert not errors, errors
    browser.close()
