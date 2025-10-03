import pytest
from handlers.pull_requests import get_pull_requests
from unittest.mock import patch
import os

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
def test_get_pull_requests_headers():
    with patch("handlers.pull_requests.requests.get") as mock_get:
        mock_get.return_value = DummyResponse()
        prs = get_pull_requests("open")
        mock_get.assert_called_once_with(
            "https://api.github.com/repos/.../pulls",
            headers={'Authorization': f'Bearer {os.getenv("TOKEN")}'}
        )
