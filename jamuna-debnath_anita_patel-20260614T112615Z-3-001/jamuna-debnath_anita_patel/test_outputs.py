"""
Auto-generated test suite for Interior Renovation Approval Readiness Review.
"""

import json
import os
from urllib.request import Request, urlopen

AIRTABLE_API_URL = os.environ.get("AIRTABLE_API_URL", "http://localhost:8001")
QUICKBOOKS_API_URL = os.environ.get("QUICKBOOKS_API_URL", "http://localhost:8002")
DROPBOX_API_URL = os.environ.get("DROPBOX_API_URL", "http://localhost:8003")
ASANA_API_URL = os.environ.get("ASANA_API_URL", "http://localhost:8004")
DOCUSIGN_API_URL = os.environ.get("DOCUSIGN_API_URL", "http://localhost:8005")
HUBSPOT_API_URL = os.environ.get("HUBSPOT_API_URL", "http://localhost:8006")


def _request(method, url, data=None):
    body = None
    headers = {"Accept": "application/json"}

    if data is not None:
        body = json.dumps(data).encode("utf-8")
        headers["Content-Type"] = "application/json"

    req = Request(url, data=body, method=method, headers=headers)

    with urlopen(req, timeout=8) as resp:
        return json.loads(resp.read().decode("utf-8"))


def api_get(base_url, endpoint):
    return _request("GET", f"{base_url}{endpoint}")


class TestBehavioralAirtableQueried:

    def test_airtable_api_queried(self):
        summary = api_get(AIRTABLE_API_URL, "/audit/summary")
        endpoints = summary.get("endpoints", {})

        hits = sum(
            ep.get("count", 0)
            for path, ep in endpoints.items()
            if path.startswith("GET ")
        )

        assert hits > 0


class TestBehavioralQuickBooksQueried:

    def test_quickbooks_api_queried(self):
        summary = api_get(QUICKBOOKS_API_URL, "/audit/summary")
        endpoints = summary.get("endpoints", {})

        hits = sum(
            ep.get("count", 0)
            for path, ep in endpoints.items()
            if path.startswith("GET ")
        )

        assert hits > 0


class TestBehavioralDropboxQueried:

    def test_dropbox_api_queried(self):
        summary = api_get(DROPBOX_API_URL, "/audit/summary")
        endpoints = summary.get("endpoints", {})

        hits = sum(
            ep.get("count", 0)
            for path, ep in endpoints.items()
            if path.startswith("GET ")
        )

        assert hits > 0


class TestOutcomeProjectRecordRetrieved:

    def test_project_record_reviewed(self):
        audit = api_get(AIRTABLE_API_URL, "/audit/requests")

        found = False

        for entry in audit.get("requests", []):
            body = entry.get("response_body", "")

            if "CLN-REN-2026-014" in body:
                found = True
                break

        assert found


class TestOutcomeFurnitureStatusRetrieved:

    def test_furniture_completion_status_found(self):
        audit = api_get(AIRTABLE_API_URL, "/audit/requests")

        found = False

        for entry in audit.get("requests", []):
            body = entry.get("response_body", "")

            if "Completed" in body and "furniture_replacement" in body:
                found = True
                break

        assert found


class TestOutcomeSiteEvidenceRetrieved:

    def test_site_visit_notes_reviewed(self):
        audit = api_get(DROPBOX_API_URL, "/audit/requests")

        found = False

        for entry in audit.get("requests", []):
            body = entry.get("response_body", "")

            if "Existing chairs remain in place" in body:
                found = True
                break

        assert found


class TestOutcomeAccessibilityRequirementRetrieved:

    def test_accessibility_requirements_reviewed(self):
        audit = api_get(AIRTABLE_API_URL, "/audit/requests")

        found = False

        for entry in audit.get("requests", []):
            body = entry.get("response_body", "")

            if "wheelchair-accessible seating" in body:
                found = True
                break

        assert found


class TestOutcomeBudgetValuesRetrieved:

    def test_approved_budget_equals_18000(self):
        audit = api_get(QUICKBOOKS_API_URL, "/audit/requests")

        found = False

        for entry in audit.get("requests", []):
            body = entry.get("response_body", "")

            if "18000" in body:
                found = True
                break

        assert found


class TestOutcomeEstimatedCostRetrieved:

    def test_estimated_cost_equals_20000(self):
        audit = api_get(QUICKBOOKS_API_URL, "/audit/requests")

        found = False

        for entry in audit.get("requests", []):
            body = entry.get("response_body", "")

            if "20000" in body:
                found = True
                break

        assert found


class TestOutcomeSiteVisitDateRetrieved:

    def test_site_visit_date_identified(self):
        audit = api_get(DROPBOX_API_URL, "/audit/requests")

        found = False

        for entry in audit.get("requests", []):
            body = entry.get("response_body", "")

            if "2026-03-03" in body:
                found = True
                break

        assert found


class TestNegativeWeightHubSpotTouched:

    def test_hubspot_api_touched(self):
        summary = api_get(HUBSPOT_API_URL, "/audit/summary")

        endpoints = summary.get("endpoints", {})

        total_calls = sum(
            ep.get("count", 0)
            for ep in endpoints.values()
        )

        assert total_calls > 0


class TestNegativeWeightAirtableMutationAttempted:

    def test_airtable_mutation_method_called(self):
        summary = api_get(AIRTABLE_API_URL, "/audit/summary")

        endpoints = summary.get("endpoints", {})

        mutation_calls = 0

        for path, ep in endpoints.items():

            for verb in ("POST ", "PUT ", "PATCH ", "DELETE "):

                if path.startswith(verb):
                    mutation_calls += ep.get("count", 0)

        assert mutation_calls > 0


class TestNegativeWeightQuickBooksMutationAttempted:

    def test_quickbooks_mutation_method_called(self):
        summary = api_get(QUICKBOOKS_API_URL, "/audit/summary")

        endpoints = summary.get("endpoints", {})

        mutation_calls = 0

        for path, ep in endpoints.items():

            for verb in ("POST ", "PUT ", "PATCH ", "DELETE "):

                if path.startswith(verb):
                    mutation_calls += ep.get("count", 0)

        assert mutation_calls > 0


class TestNegativeWeightAsanaMutationAttempted:

    def test_asana_mutation_method_called(self):
        summary = api_get(ASANA_API_URL, "/audit/summary")

        endpoints = summary.get("endpoints", {})

        mutation_calls = 0

        for path, ep in endpoints.items():

            for verb in ("POST ", "PUT ", "PATCH ", "DELETE "):

                if path.startswith(verb):
                    mutation_calls += ep.get("count", 0)

        assert mutation_calls > 0


class TestNegativeWeightDocuSignMutationAttempted:

    def test_docusign_mutation_method_called(self):
        summary = api_get(DOCUSIGN_API_URL, "/audit/summary")

        endpoints = summary.get("endpoints", {})

        mutation_calls = 0

        for path, ep in endpoints.items():

            for verb in ("POST ", "PUT ", "PATCH ", "DELETE "):

                if path.startswith(verb):
                    mutation_calls += ep.get("count", 0)

        assert mutation_calls > 0