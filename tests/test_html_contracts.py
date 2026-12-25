from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class ContractParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = []
        self.view_targets = []
        self.page_targets = []
        self.has_viewport = False
        self.has_description = False
        self.has_language = False

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.append(attrs["id"])
        if "data-view" in attrs:
            self.view_targets.append(attrs["data-view"])
        if "data-page" in attrs:
            self.page_targets.append(attrs["data-page"])
        if tag == "meta" and attrs.get("name") == "viewport":
            self.has_viewport = True
        if tag == "meta" and attrs.get("name") == "description":
            self.has_description = True
        if tag == "html" and attrs.get("lang"):
            self.has_language = True


def parse(name):
    parser = ContractParser()
    parser.feed((ROOT / name).read_text(encoding="utf-8"))
    return parser


def test_both_frontends_have_unique_ids_and_mobile_metadata():
    for name in ("index.html", "careerchoice.html"):
        parsed = parse(name)
        assert len(parsed.ids) == len(set(parsed.ids)), f"{name} has duplicate IDs"
        assert parsed.has_language, f"{name} needs an HTML language"
        assert parsed.has_viewport, f"{name} needs a responsive viewport"
        assert parsed.has_description, f"{name} needs a search/social description"


def test_new_workspace_navigation_targets_exist():
    parsed = parse("careerchoice.html")
    missing = [target for target in parsed.view_targets if f"v-{target}" not in parsed.ids]
    assert not missing, f"Navigation targets do not exist: {missing}"


def test_legacy_workspace_navigation_targets_exist():
    parsed = parse("index.html")
    missing = [target for target in parsed.page_targets if f"page-{target}" not in parsed.ids]
    assert not missing, f"Navigation targets do not exist: {missing}"


def test_careerchoice_opens_on_dashboard_first_with_five_primary_destinations():
    parsed = parse("careerchoice.html")
    source = (ROOT / "careerchoice.html").read_text(encoding="utf-8")
    assert '<section class="view active" id="v-overview">' in source
    for element in ("dashJourneyCount", "dashTrackedCount", "dashPendingCount", "dashAppliedCount", "dashboardActivity"):
        assert element in parsed.ids, f"Dashboard is missing {element}"
    for destination in ("home", "discover", "applications", "mycareer", "settings"):
        assert f' data-primary="{destination}"' in source, f"Missing primary destination {destination}"
    assert 'id="pauseJourney"' in source and 'id="resetJourney"' in source
