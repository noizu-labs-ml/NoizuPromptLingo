"""Tests for the /api/health LLM probe (report key ``litellm``).

No network and no real dc: the key resolver is stubbed and the httpx
transport is mocked, following the pattern of test_llm_client_defaults.py.
Pins the reviewer fix: the probe resolves base URL and key through
meta_tools.llm_client and sends ``Authorization: Bearer <key>`` on the
``/models`` GET.
"""

from unittest.mock import AsyncMock, MagicMock, patch

from fastapi import FastAPI
from fastapi.testclient import TestClient

from npl_mcp.api import router as api_router

_TEST_KEY = "probe-test-key-123"
_SENTINEL_BASE_URL = "https://lane.example.com/v1"


def _make_client() -> TestClient:
    app = FastAPI()
    app.include_router(api_router.router)
    return TestClient(app)


def make_mock_client(status_code=200, exc=None):
    """Async httpx.AsyncClient double for the probe's ``/models`` GET."""
    mock_client = AsyncMock()
    if exc is not None:
        mock_client.get.side_effect = exc
    else:
        mock_response = MagicMock()
        mock_response.status_code = status_code
        mock_response.is_success = 200 <= status_code < 300
        mock_client.get.return_value = mock_response
    mock_client.__aenter__ = AsyncMock(return_value=mock_client)
    mock_client.__aexit__ = AsyncMock(return_value=False)
    return mock_client


def _probe_patchers(key, base_url=None):
    """Lane stubs (key + base-URL resolvers) plus hermetic DB/catalog stubs."""
    lane = (
        patch("npl_mcp.meta_tools.llm_client.get_api_key", return_value=key),
        patch(
            "npl_mcp.meta_tools.llm_client.get_base_url",
            return_value=base_url or _SENTINEL_BASE_URL,
        ),
    )
    hermetic = (
        patch(
            "npl_mcp.storage.pool.get_pool",
            new=AsyncMock(side_effect=RuntimeError("probe tests: no db")),
        ),
        patch(
            "npl_mcp.meta_tools.catalog.build_catalog",
            new=AsyncMock(return_value={}),
        ),
    )
    return lane + hermetic


class TestLlmProbeStates:
    def _run(self, patchers):
        for p in patchers:
            p.start()
        try:
            response = _make_client().get("/api/health")
        finally:
            for p in patchers:
                p.stop()
        return response.json()["litellm"]

    def test_no_key_resolves_not_configured(self):
        with patch("httpx.AsyncClient") as mock_client_cls:
            mock_client_cls.return_value = make_mock_client()
            entry = self._run(_probe_patchers(key=""))
        assert entry["status"] == "not_configured"
        mock_client_cls.return_value.get.assert_not_called()

    def test_ok_on_2xx_sends_bearer_header(self):
        with patch("httpx.AsyncClient") as mock_client_cls:
            mock_client_cls.return_value = make_mock_client(status_code=200)
            entry = self._run(_probe_patchers(key=_TEST_KEY))
        assert entry["status"] == "ok"
        call = mock_client_cls.return_value.get.call_args
        assert call.args[0] == f"{_SENTINEL_BASE_URL}/models"
        assert call.kwargs["headers"]["Authorization"] == f"Bearer {_TEST_KEY}"

    def test_unavailable_on_401_reports_status_number(self):
        with patch("httpx.AsyncClient") as mock_client_cls:
            mock_client_cls.return_value = make_mock_client(status_code=401)
            entry = self._run(_probe_patchers(key=_TEST_KEY))
        assert entry["status"] == "unavailable"
        assert entry["message"] == "HTTP 401"
        assert entry["status"] != "not_configured"

    def test_transport_error_reports_class_name_only(self):
        with patch("httpx.AsyncClient") as mock_client_cls:
            mock_client_cls.return_value = make_mock_client(
                exc=RuntimeError("connection refused to https://secret-host")
            )
            entry = self._run(_probe_patchers(key=_TEST_KEY))
        assert entry["status"] == "unavailable"
        assert entry["message"] == "RuntimeError"
        assert "connection refused" not in entry["message"]
        assert "secret-host" not in entry["message"]

    def test_report_never_contains_the_key(self):
        patchers = _probe_patchers(key=_TEST_KEY)
        for p in patchers:
            p.start()
        try:
            with patch("httpx.AsyncClient"):
                body = _make_client().get("/api/health").text
        finally:
            for p in patchers:
                p.stop()
        assert _TEST_KEY not in body
        assert "Bearer" not in body

    def test_base_url_function_used_when_env_unset(self, monkeypatch):
        monkeypatch.delenv("NPL_LLM_BASE_URL", raising=False)
        base_fn = MagicMock(return_value=_SENTINEL_BASE_URL)
        patchers = (
            patch("npl_mcp.meta_tools.llm_client.get_api_key", return_value=_TEST_KEY),
            patch("npl_mcp.meta_tools.llm_client.get_base_url", base_fn),
            patch(
                "npl_mcp.storage.pool.get_pool",
                new=AsyncMock(side_effect=RuntimeError("probe tests: no db")),
            ),
            patch(
                "npl_mcp.meta_tools.catalog.build_catalog",
                new=AsyncMock(return_value={}),
            ),
        )
        with patch("httpx.AsyncClient") as mock_client_cls:
            mock_client_cls.return_value = make_mock_client(status_code=200)
            for p in patchers:
                p.start()
            try:
                entry = _make_client().get("/api/health").json()["litellm"]
            finally:
                for p in patchers:
                    p.stop()
        assert entry["url"] == _SENTINEL_BASE_URL
        assert base_fn.call_count == 1
