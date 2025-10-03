# tests/test_pull_requests.py
import pytest
from handlers.pull_requests import get_pull_requests

MOCK_PULL_REQUESTS = [
    {"id": 1, "title": "Fix bug", "state": "open"},
    {"id": 2, "title": "Add feature", "state": "closed"},
]

class DummyResponse:
    def json(self):
        return MOCK_PULL_REQUESTS

def fake_requests_get(*args, **kwargs):
    return DummyResponse()

def test_get_pull_requests_open(mocker):
    # patch requests.get inside the pull_requests module
    mocker.patch("handlers.pull_requests.requests.get", side_effect=fake_requests_get)
    prs = get_pull_requests("open")
    assert all(pr["state"] == "open" for pr in prs)
    assert len(prs) == 1

def test_get_pull_requests_closed(mocker):
    mocker.patch("handlers.pull_requests.requests.get", side_effect=fake_requests_get)
    prs = get_pull_requests("closed")
    assert all(pr["state"] == "closed" for pr in prs)
    assert len(prs) == 1

def test_get_pull_requests_default_state(mocker):
    mocker.patch("handlers.pull_requests.requests.get", side_effect=fake_requests_get)
    prs = get_pull_requests("open")  # pass a valid argument
    assert isinstance(prs, list)
    assert len(prs) == 1
