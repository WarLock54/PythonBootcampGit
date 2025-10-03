import pytest
from handlers.pull_requests import get_pull_requests
from unittest.mock import patch

MOCK_PULL_REQUESTS = [
    {"id": 1, "title": "Fix bug", "state": "open"},
    {"id": 2, "title": "Add feature", "state": "closed"},
]

class DummyResponse:
    def json(self):
        return MOCK_PULL_REQUESTS

def fake_requests_get(*args, **kwargs):
    return DummyResponse()

def test_get_pull_requests_open():
    with patch("handlers.pull_requests.requests.get", fake_requests_get):
        prs = get_pull_requests("open")
        assert all(pr["state"] == "open" for pr in prs)

def test_get_pull_requests_closed():
    with patch("handlers.pull_requests.requests.get", fake_requests_get):
        prs = get_pull_requests("closed")
        assert all(pr["state"] == "closed" for pr in prs)

def test_get_pull_requests_default_state():
    with patch("handlers.pull_requests.requests.get", fake_requests_get):
        prs = get_pull_requests()
        assert isinstance(prs, list)
