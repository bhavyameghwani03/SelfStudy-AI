import httpx
import pytest

from backend.github_import import GitHubImportError, fetch_repository


def test_github_reads_only_configured_repository(monkeypatch):
    requests = []
    client_class = httpx.Client
    token = "synthetic-provider-token"

    def respond(request):
        requests.append((request.method, str(request.url)))
        assert request.headers["Authorization"] == f"Bearer {token}"
        if request.url.path == "/repos/example/program":
            return httpx.Response(200, json={"id": 42, "full_name": "example/program"})
        return httpx.Response(200, json={"Python": 100})

    monkeypatch.setattr("backend.github_import.httpx.Client", lambda **options: client_class(
        transport=httpx.MockTransport(respond), **options,
    ))
    repo, languages = fetch_repository("example/program", token)
    assert repo.id == 42
    assert languages == {"Python": 100}
    assert requests == [
        ("GET", "https://api.github.com/repos/example/program"),
        ("GET", "https://api.github.com/repos/example/program/languages"),
    ]


def test_github_access_failure_and_invalid_repository(monkeypatch):
    client_class = httpx.Client

    def respond(request):
        assert "Authorization" not in request.headers
        return httpx.Response(403, json={"message": "test access denied"})

    monkeypatch.setattr("backend.github_import.httpx.Client", lambda **options: client_class(
        transport=httpx.MockTransport(respond), **options,
    ))
    with pytest.raises(GitHubImportError, match="HTTP 403"):
        fetch_repository("example/program", None)
    with pytest.raises(GitHubImportError, match="owner/repository"):
        fetch_repository("example/..", None)
