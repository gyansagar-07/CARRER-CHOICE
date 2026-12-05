from __future__ import annotations

import subprocess
import sys
import time
import urllib.request
from pathlib import Path

import pytest
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
BASE_URL = "http://127.0.0.1:4173"


@pytest.fixture(scope="session")
def static_server():
    process = subprocess.Popen(
        [sys.executable, "-m", "http.server", "4173", "--bind", "127.0.0.1", "--directory", str(ROOT)],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    try:
        for _ in range(40):
            try:
                urllib.request.urlopen(BASE_URL, timeout=1).close()
                break
            except Exception:
                time.sleep(0.25)
        else:
            raise RuntimeError("Static test server did not start")
        yield BASE_URL
    finally:
        process.terminate()
        process.wait(timeout=5)


@pytest.fixture
def browser_page(static_server):
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch()
        context = browser.new_context(viewport={"width": 1365, "height": 900})
        page = context.new_page()
        page_errors: list[str] = []
        page.on("pageerror", lambda error: page_errors.append(str(error)))
        yield page, page_errors
        context.close()
        browser.close()


def test_legacy_workspace_can_add_and_persist_a_tracked_role(browser_page):
    page, page_errors = browser_page
    page.goto(f"{BASE_URL}/index.html")
    assert "CareerChoice" in page.title()

    page.locator('#nav [data-page="discover"]').click()
    assert page.locator("#page-discover").is_visible()
    page.locator("#jobSearch").fill("Frontend")
    assert page.get_by_text("Frontend Developer", exact=True).count() >= 1

    form = page.locator("#ccAddForm")
    form.locator('[name="role"]').fill("QA Automation Intern")
    form.locator('[name="company"]').fill("Example Labs")
    form.locator('[name="url"]').fill("https://example.com/careers/qa")
    form.locator("button[type=submit]").click()

    page.locator('#nav [data-page="applications"]').click()
    assert page.locator("#ccTrackedList").get_by_text("QA Automation Intern").is_visible()
    page.reload()
    page.locator('#nav [data-page="applications"]').click()
    assert page.locator("#ccTrackedList").get_by_text("QA Automation Intern").is_visible()
    assert not page_errors, f"Browser JavaScript errors: {page_errors}"


def test_every_new_workspace_destination_opens(browser_page):
    page, page_errors = browser_page
    page.goto(f"{BASE_URL}/careerchoice.html")
    destinations = [
        "overview", "finder", "approval", "resume", "settings",
        "explore", "test", "openings", "simulator", "plans", "tracker", "coach",
    ]
    for destination in destinations:
        control = page.locator(f'[data-view="{destination}"]').first
        if destination in {"explore", "test", "openings", "simulator", "plans", "tracker", "coach"}:
            if not page.locator(".advanced-tools").evaluate("(node) => node.open"):
                page.locator(".advanced-tools summary").click()
        control.click()
        assert page.locator(f"#v-{destination}").is_visible(), f"{destination} view did not open"
    assert not page_errors, f"Browser JavaScript errors: {page_errors}"


def test_new_workspace_search_and_approval_version_safety(browser_page):
    page, page_errors = browser_page
    page.goto(f"{BASE_URL}/careerchoice.html")

    page.locator('[data-view="finder"]').first.click()
    page.locator("#finderRole").fill("Software")
    page.locator("#finderSearch").click()
    assert page.locator("#finderResults").get_by_text("Graduate Software Engineer").is_visible()

    page.locator("#finderResults [data-savejob]").first.click()
    assert page.locator("#v-approval").is_visible()

    submit = page.locator("#submitMock")
    assert submit.is_disabled(), "Submission simulation must start locked"
    page.locator("#draftBullets").fill("Built a verified student project using React.")
    page.locator("#draftLetter").fill("I am interested in this graduate role.")
    page.locator("#approveVersion").click()
    assert submit.is_enabled(), "Explicit approval should unlock only the current draft"

    page.locator("#draftLetter").fill("Edited after approval.")
    assert submit.is_disabled(), "Editing must revoke approval"
    assert page.locator("#approvalState").inner_text() == "Not approved"

    page.locator("#approveVersion").click()
    submit.click()
    receipt = page.locator("#receipt").inner_text()
    assert "SIMULATED RECEIPT" in receipt
    assert "No employer contacted" in receipt
    assert not page_errors, f"Browser JavaScript errors: {page_errors}"


def test_unmatched_resume_search_does_not_show_unrelated_roles(browser_page):
    page, page_errors = browser_page
    page.goto(f"{BASE_URL}/careerchoice.html")
    page.locator('#exploreTabs [data-panel="test"]').click()
    page.locator("#targetRole").fill("Quantum Astronaut")
    page.locator("#sampleSearch").click()
    assert page.locator("#sampleResults").get_by_text("No sample roles match those filters.").is_visible()
    assert page.locator("#finderSource").is_disabled()
    assert not page_errors, f"Browser JavaScript errors: {page_errors}"


def test_new_workspace_advanced_tools_and_mobile_navigation(browser_page):
    page, page_errors = browser_page
    page.set_viewport_size({"width": 390, "height": 844})
    page.goto(f"{BASE_URL}/careerchoice.html")

    page.locator(".mobile-advanced summary").click()
    mobile_nav = page.locator(".mobile-advanced [data-view='tracker']")
    assert mobile_nav.count() == 1
    mobile_nav.click()
    assert page.locator("#v-tracker").is_visible()
    assert page.locator(".advanced-tools").evaluate("(node) => node.open") is True

    page.locator("#addManual").click()
    page.locator("#manualRole").fill("Embedded Software Intern")
    page.locator("#manualCompany").fill("Test Devices")
    page.locator("#manualSave").click()
    assert page.locator("#trackerList").get_by_text("Embedded Software Intern").is_visible()

    page.locator(".mobilebar [data-view='settings']").click()
    page.locator('[data-setting="safety"]').click()
    page.wait_for_timeout(100)
    assert page.locator('[data-setting].active').get_attribute("data-setting") == "safety"
    assert "How CareerChoice works & safety" in page.locator("#settingsPanel").inner_text(), page.locator("#settingsPanel").inner_text()
    page.locator('[data-setting="connectors"]').click()
    page.wait_for_timeout(100)
    assert page.locator('[data-setting].active').get_attribute("data-setting") == "connectors"
    assert "No connector is currently authorized or active." in page.locator("#settingsPanel").inner_text()
    assert not page_errors, f"Browser JavaScript errors: {page_errors}"
