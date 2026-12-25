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
        context = browser.new_context(viewport={"width": 1365, "height": 900}, service_workers="block")
        page = context.new_page()
        page_errors: list[str] = []
        page.on("pageerror", lambda error: page_errors.append(str(error)))
        yield page, page_errors
        context.close()
        browser.close()


def test_root_redirects_to_the_canonical_careerchoice_app(browser_page):
    page, page_errors = browser_page
    page.goto(f"{BASE_URL}/")
    page.wait_for_url("**/careerchoice.html")
    assert page.locator("#v-overview").is_visible()
    assert page.locator("[data-mode]").count() == 0
    assert not page_errors, f"Browser JavaScript errors: {page_errors}"


def test_legacy_preview_is_preserved_for_reference(browser_page):
    page, page_errors = browser_page
    page.goto(f"{BASE_URL}/legacy.html")
    assert "CareerChoice" in page.title()
    assert page.locator("#nav").count() == 1
    assert page.locator("#page-overview").is_visible()
    assert not page_errors, f"Browser JavaScript errors: {page_errors}"


def test_simplified_navigation_has_one_destination_per_task(browser_page):
    page, page_errors = browser_page
    page.goto(f"{BASE_URL}/careerchoice.html")
    assert page.locator("#v-overview").is_visible(), "Home should be the initial page"
    assert page.locator("[data-mode]").count() == 0, "Redundant Explore/Workspace switch should be removed"
    page.locator('.side [data-view="finder"]').click()
    assert page.locator("#v-finder").is_visible()
    assert not page.locator("#v-overview").is_visible(), "Discover should not reopen the homepage"
    page.locator('.side [data-view="approval"]').click()
    assert page.locator("#v-approval").is_visible()
    page.locator(".advanced-tools summary").click()
    page.locator('.advanced-tools [data-view="resume"]').click()
    assert page.locator("#v-resume").is_visible()
    page.locator('.advanced-tools [data-view="portfolio"]').click()
    assert page.locator("#v-portfolio").is_visible()
    page.locator('.side [data-view="settings"]').click()
    assert page.locator("#v-settings").is_visible()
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


def test_resume_builder_finds_keyword_gaps_without_claiming_ai(browser_page):
    page, page_errors = browser_page
    page.goto(f"{BASE_URL}/careerchoice.html")
    page.locator(".advanced-tools summary").click()
    page.locator('.advanced-tools [data-view="resume"]').click()
    page.locator("#masterResume").fill("JavaScript React SQL student project")
    page.locator("#resumeTarget").fill("Frontend Developer")
    page.locator("#jobDescription").fill("Required: TypeScript, accessibility, automated testing, responsive design")
    page.locator("#saveResume").click()
    page.locator("#laserScan").click()
    result = page.locator("#scanResult").inner_text()
    assert "typescript" in result.lower()
    assert "accessibility" in result.lower()
    assert "not semantic AI" in result
    assert not page_errors, f"Browser JavaScript errors: {page_errors}"


def test_new_workspace_advanced_tools_and_mobile_navigation(browser_page):
    page, page_errors = browser_page
    page.set_viewport_size({"width": 390, "height": 844})
    page.goto(f"{BASE_URL}/careerchoice.html")

    page.locator(".mobile-advanced summary").click()
    mobile_nav = page.locator(".mobile-advanced [data-view='portfolio']")
    assert mobile_nav.count() == 1
    mobile_nav.click()
    assert page.locator("#v-portfolio").is_visible()
    page.locator("#portfolioHeadline").fill("Embedded Systems Developer")
    page.locator("#portfolioAbout").fill("I build small embedded projects.")
    page.locator("#portfolioProjects").fill("Sensor node\n\nBuilt a temperature sensor prototype.")
    page.locator("#savePortfolio").click()
    assert page.locator("#portfolioPreview").get_by_text("Sensor node").is_visible()

    page.locator(".mobilebar [data-view='approval']").click()
    page.locator("#addManual").click()
    page.locator("#manualRole").fill("Embedded Firmware Intern")
    page.locator("#manualCompany").fill("Signal Labs")
    page.locator("#manualSave").click()
    page.locator("#trackerList [data-status]").select_option(label="Rejected")
    assert page.locator("#rejectedCount").inner_text() == "1"

    page.locator(".mobilebar [data-view='settings']").click()
    page.locator('[data-setting="profile"]').click()
    page.locator("#pEmail").fill("candidate@example.com")
    page.locator("#pPhone").fill("+91 90000 00000")
    page.locator("#pSummary").fill("I build verified academic software projects.")
    page.locator("#emailAlerts").check()
    page.locator("#saveProfile").click()
    saved = page.evaluate("JSON.parse(localStorage.getItem('careerchoice.v3.local'))")
    assert saved["profile"]["email"] == "candidate@example.com"
    assert saved["emailAlerts"] is True

    page.locator('[data-setting="safety"]').click()
    page.wait_for_timeout(100)
    assert page.locator('[data-setting].active').get_attribute("data-setting") == "safety"
    assert "How CareerChoice works & safety" in page.locator("#settingsPanel").inner_text(), page.locator("#settingsPanel").inner_text()
    page.locator('[data-setting="connectors"]').click()
    page.wait_for_timeout(100)
    assert page.locator('[data-setting].active').get_attribute("data-setting") == "connectors"
    assert "No connector is currently authorized or active." in page.locator("#settingsPanel").inner_text()
    assert not page_errors, f"Browser JavaScript errors: {page_errors}"


def test_career_journey_is_a_company_first_interactive_chart(browser_page):
    page, page_errors = browser_page
    page.goto(f"{BASE_URL}/careerchoice.html")

    assert page.locator("#careerChart").is_visible()
    assert page.locator("#careerAvatar").count() == 0
    assert page.locator("#careerDetailCard").is_visible()

    page.locator("#addStage").click()
    page.locator("#cjCompany").fill("Northstar Labs")
    page.locator("#cjRole").fill("Frontend Developer")
    page.locator("#cjType").select_option(label="Full-time")
    page.locator("#cjCurrent").select_option(label="Previous company")
    page.locator("#cjStart").fill("2022-01")
    page.locator("#cjEnd").fill("2023-06")
    page.locator("#cjAchievements").fill("Built and maintained the customer dashboard.")
    page.locator("#cjConfirm").check()
    page.locator("#careerSaveChapter").click()

    assert page.locator("#journeyCompany").inner_text() == "Northstar Labs"
    assert page.locator("#journeyRole").inner_text() == "Frontend Developer"
    assert page.locator("#careerDots .career-node").count() == 1

    page.locator("#addStage").click()
    page.locator("#cjCompany").fill("Bluepeak Technologies")
    page.locator("#cjRole").fill("Senior UI Engineer")
    page.locator("#cjType").select_option(label="Full-time")
    page.locator("#cjCurrent").select_option(label="Currently employed here")
    page.locator("#cjStart").fill("2024-02")
    page.locator("#cjLocation").fill("Hyderabad")
    page.locator("#cjConfirm").check()
    page.locator("#careerSaveChapter").click()

    assert page.locator("#careerDots .career-node").count() == 2
    assert page.locator("#journeyCompany").inner_text() == "Bluepeak Technologies"
    assert page.locator("#journeyRole").inner_text() == "Senior UI Engineer"
    assert page.locator("#currentBadge").is_visible()

    page.locator('#careerDots [data-index="0"]').click(force=True)
    assert page.locator("#journeyCompany").inner_text() == "Northstar Labs"
    assert page.locator("#journeyRole").inner_text() == "Frontend Developer"
    assert page.locator('#careerDots [data-index="0"]').get_attribute("class").find("active") >= 0
    assert not page_errors, f"Browser JavaScript errors: {page_errors}"



def test_dashboard_update_notice_routes_to_about_update_centre(browser_page):
    page, page_errors = browser_page
    page.route("**/app-version.json*", lambda route: route.fulfill(
        status=200,
        content_type="application/json",
        body='{"version":"1.1.1","updatedAt":"2026-12-26","releaseNotes":["A newer CareerChoice release is ready."]}',
    ))
    page.goto(f"{BASE_URL}/careerchoice.html")

    notice = page.locator("#dashboardUpdateNotice")
    assert notice.is_visible(), "Dashboard should announce a newer published version"
    assert "1.1.1" in notice.inner_text()

    page.locator("#dashboardOpenUpdate").click()
    assert page.locator("#v-settings").is_visible()
    assert page.locator('[data-setting="about"].active').count() == 1
    assert "About CareerChoice" in page.locator("#settingsPanel").inner_text()
    assert "1.1.0" in page.locator("#settingsPanel").inner_text()
    assert page.locator("#updateNow").is_enabled()
    assert not page_errors, f"Browser JavaScript errors: {page_errors}"


def test_discovery_resume_first_import_review_and_preferences(browser_page):
    page, page_errors = browser_page
    page.goto(f"{BASE_URL}/careerchoice.html")
    page.locator('.side [data-view="finder"]').click()
    assert page.locator("#discoveryResumeFile").get_attribute("accept").find(".pdf") >= 0
    assert page.locator("#discoveryResumeFile").get_attribute("accept").find(".docx") >= 0

    resume = b"""GYANASAGAR K
Email: gyan@example.com
Phone: +91 9876543210

EDUCATION
B.Tech Electronics and Communication Engineering

SKILLS
Python, JavaScript, React, SQL, Git

PROJECTS
Built a small React dashboard and a Python data analysis project.
"""
    page.locator("#discoveryResumeFile").set_input_files({
        "name": "candidate-resume.txt",
        "mimeType": "text/plain",
        "buffer": resume,
    })
    assert page.locator("#discoveryReview").is_visible()
    assert page.locator("#dcName").input_value() == "GYANASAGAR K"
    assert page.locator("#dcEmail").input_value() == "gyan@example.com"
    assert page.locator(".dc-skill").count() >= 4

    page.locator("#dcConfirmProfile").click()
    page.locator("#prefRole").fill("Graduate Software Engineer")
    page.locator("#prefLocation").fill("India")
    page.locator("#prefMode").select_option(label="Remote")
    page.locator("#prefExperience").select_option(label="Fresher")
    page.locator("#prefType").select_option(label="Internship")
    page.locator("#prefMinSalary").fill("300000")
    page.locator("#prefMaxSalary").fill("800000")
    page.locator("#prefThreshold").fill("80")
    page.locator("#saveDiscoveryPreferences").click()

    saved = page.evaluate("JSON.parse(localStorage.getItem('careerchoice.v3.local'))")
    assert saved["profile"]["email"] == "gyan@example.com"
    assert "Python" in saved["profile"]["skills"]
    assert saved["preferences"]["role"] == "Graduate Software Engineer"
    assert saved["preferences"]["threshold"] == 80
    assert saved["resumeAnalysis"]["fileName"] == "candidate-resume.txt"
    assert "not connected" in page.locator("#resumeImportStatus").inner_text().lower()
    assert not page_errors, f"Browser JavaScript errors: {page_errors}"
