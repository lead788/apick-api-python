import json
import os
import re
import threading
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from apick_api import SERVICES, ApickApiError, ApickBinaryResult, ApickClient, ApickResult
from apick_api.form import FilePart, encode_multipart, flatten

KEY = "test-key-123456789"


class Handler(BaseHTTPRequestHandler):
    seen = []

    def log_message(self, *args):  # 조용히
        pass

    def _reply(self, status, body, content_type="application/json", extra=None):
        data = body if isinstance(body, bytes) else json.dumps(body).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(data)))
        for key, value in (extra or {}).items():
            self.send_header(key, value)
        self.end_headers()
        self.wfile.write(data)

    def _handle(self):
        length = int(self.headers.get("Content-Length") or 0)
        raw = self.rfile.read(length) if length else b""
        Handler.seen.append({"method": self.command, "path": self.path, "headers": dict(self.headers), "body": raw})
        if self.headers.get("Authorization") != "Bearer " + KEY:
            return self._reply(401, {"data": {"error": "인증키가 올바르지 않습니다."}})
        path = self.path.split("?")[0]
        if path == "/rest/biz_detail":
            return self._reply(200, {"data": {"ok": True}, "api": {"success": True, "cost": 10, "ms": 12}})
        if path == "/rest/fail_case":
            return self._reply(200, {"data": {"error": "실패", "error_code": "SOME_CODE"}, "api": {"success": False}})
        if path == "/rest/redirect_case":
            self.send_response(302)
            self.send_header("Location", "http://127.0.0.1:1/steal")
            self.end_headers()
            return
        if path == "/rest/file_case":
            return self._reply(200, b"%PDF-1.4 fake", "application/pdf", {"Content-Disposition": 'attachment; filename="a.pdf"', "cost": "30"})
        if path == "/rest/preparing_case":
            return self._reply(200, {"data": {"pdf": "preparing", "job_id": "job1"}})
        if path == "/rest/registry_realestate_ai":
            return self._reply(200, b"%PDF-1.4 report", "application/pdf", {"Content-Disposition": 'attachment; filename="report.pdf"'})
        if path == "/rest/court_auction_total_ai/result":
            return self._reply(202, {"data": {"job_id": "a" * 32, "status": "waiting", "estimate_seconds": 60}, "api": {"success": True, "cost": 0}})
        if path == "/rest/bad_json":
            return self._reply(200, b"<html>", "text/html")
        if path == "/rest/limited":
            return self._reply(429, {"data": {"error": "잠시 후 다시"}}, extra={"Retry-After": "7"})
        return self._reply(200, {"data": {"echo": path}, "api": {"cost": 1}})

    do_GET = do_POST = _handle


class ClientTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()
        cls.url = "http://127.0.0.1:%d" % cls.server.server_address[1]

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()

    def setUp(self):
        Handler.seen = []
        self.client = ApickClient(KEY, base_url=self.url)

    def test_json_service_sends_json_and_bearer(self):
        result = self.client.call("web_scrape", url="https://example.com")
        self.assertIsInstance(result, ApickResult)
        sent = Handler.seen[0]
        self.assertEqual(sent["headers"]["Authorization"], "Bearer " + KEY)
        self.assertTrue(sent["headers"]["Content-Type"].startswith("application/json"))
        self.assertEqual(json.loads(sent["body"]), {"url": "https://example.com"})

    def test_auto_output_returns_file_or_json(self):
        report = self.client.registry_realestate_ai(format="pdf")
        self.assertIsInstance(report, ApickBinaryResult)
        self.assertEqual(report.filename, "report.pdf")
        self.assertEqual(Handler.seen[0]["headers"]["Accept"], "*/*")
        waiting = self.client.court_auction_total_ai_result(job_id="a" * 32)
        self.assertIsInstance(waiting, ApickResult)
        self.assertEqual(waiting.data["status"], "waiting")
        self.assertEqual(waiting.meta.cost, 0)

    def test_court_auction_rights_bundle_endpoints(self):
        self.client.court_auction_total_ai_request(court="가상지방법원", case_no="2099타경1234", item_no=1)
        self.client.court_auction_rights_ai(court="가상지방법원", case_no="2099타경1234", item_no=1, registry_job_ids=["b" * 32])
        self.client.dart_ownership(corp_name="가상회사")
        self.assertEqual([s["path"] for s in Handler.seen], ["/rest/court_auction_total_ai/request", "/rest/court_auction_rights_ai", "/rest/dart_ownership"])
        self.assertNotIn("crypto_market", SERVICES)
        self.assertIn("trade_fx_rate", SERVICES)
        self.assertEqual(SERVICES["court_auction_total_ai"]["timeout"], 600)

    def test_form_service_sends_multipart_with_nested_fields(self):
        result = self.client.business_details(biz_no="4398700761", options={"a": [1, True]})
        self.assertEqual(result.data, {"ok": True})
        self.assertEqual(result.meta.cost, 10)
        self.assertEqual(result.meta.duration_ms, 12)
        body = Handler.seen[0]["body"].decode("utf-8")
        self.assertIn('name="biz_no"\r\n\r\n4398700761', body)
        self.assertIn('name="options[a][0]"\r\n\r\n1', body)
        self.assertIn('name="options[a][1]"\r\n\r\ntrue', body)
        self.assertTrue(Handler.seen[0]["headers"]["Content-Type"].startswith("multipart/form-data; boundary="))

    def test_get_service_uses_query_string(self):
        client = ApickClient(KEY, base_url=self.url)
        name = next(n for n, d in SERVICES.items() if d["method"] == "GET" and "{" not in d["endpoint"])
        client.call(name, job_id="abc 1")
        self.assertEqual(Handler.seen[0]["method"], "GET")
        self.assertIn("job_id=abc+1", Handler.seen[0]["path"])

    def test_error_body_raises_with_service_code(self):
        with self.assertRaises(ApickApiError) as caught:
            self.client.request("POST", "/rest/fail_case")
        self.assertEqual(caught.exception.code, "APICK_API_ERROR")
        self.assertEqual(caught.exception.service_code, "SOME_CODE")
        self.assertEqual(str(caught.exception), "실패")

    def test_wrong_key_is_auth_error_and_never_echoed(self):
        bad = ApickClient("wrong-key-000000", base_url=self.url)
        with self.assertRaises(ApickApiError) as caught:
            bad.business_details(biz_no="1")
        self.assertEqual(caught.exception.code, "APICK_AUTH_ERROR")
        self.assertEqual(caught.exception.status, 401)
        self.assertNotIn("wrong-key-000000", str(caught.exception))

    def test_retry_after_is_reported(self):
        with self.assertRaises(ApickApiError) as caught:
            self.client.request("POST", "/rest/limited")
        self.assertEqual(caught.exception.retry_after, 7.0)

    def test_binary_result(self):
        result = self.client.request("GET", "/rest/file_case", output="binary")
        self.assertIsInstance(result, ApickBinaryResult)
        self.assertEqual(result.content, b"%PDF-1.4 fake")
        self.assertEqual(result.filename, "a.pdf")
        self.assertEqual(result.meta.cost, 30)

    def test_pdf_preparing_is_a_distinct_error(self):
        with self.assertRaises(ApickApiError) as caught:
            self.client.request("GET", "/rest/preparing_case", output="binary")
        self.assertEqual(caught.exception.code, "APICK_PDF_PREPARING")
        self.assertEqual(caught.exception.job_id, "job1")

    def test_invalid_response(self):
        with self.assertRaises(ApickApiError) as caught:
            self.client.request("POST", "/rest/bad_json")
        self.assertEqual(caught.exception.code, "APICK_INVALID_RESPONSE")

    def test_redirects_are_not_followed(self):
        with self.assertRaises(ApickApiError):
            self.client.request("POST", "/rest/redirect_case")
        self.assertEqual(len(Handler.seen), 1)

    def test_network_error_does_not_leak_key(self):
        dead = ApickClient(KEY, base_url="http://127.0.0.1:1")
        with self.assertRaises(ApickApiError) as caught:
            dead.business_details(biz_no="1")
        self.assertEqual(caught.exception.code, "APICK_NETWORK_ERROR")
        self.assertNotIn(KEY, str(caught.exception))
        self.assertNotIn(KEY, repr(dead))

    def test_idempotency_header(self):
        self.client.business_details(biz_no="1", idempotency_key="abc-1")
        self.assertEqual(Handler.seen[0]["headers"]["X-Idempotency-Key"], "abc-1")


class ConfigTests(unittest.TestCase):
    def test_key_from_environment(self):
        os.environ["APICK_API_KEY"] = KEY
        try:
            self.assertIsNotNone(ApickClient(base_url="http://127.0.0.1:9"))
        finally:
            del os.environ["APICK_API_KEY"]

    def test_missing_or_bad_key(self):
        os.environ.pop("APICK_API_KEY", None)
        for bad in (None, "", "   ", "a b", "a\nb"):
            with self.assertRaises(ValueError):
                ApickClient(bad)

    def test_plain_http_only_for_loopback(self):
        with self.assertRaises(ValueError):
            ApickClient(KEY, base_url="http://example.com")
        ApickClient(KEY, base_url="http://localhost:1")

    def test_request_path_is_restricted(self):
        client = ApickClient(KEY, base_url="http://127.0.0.1:9")
        for bad in ("/admin", "/rest/../x", "rest/x", "/rest/a?b=1", "https://evil/rest/x", "/rest//x"):
            with self.assertRaises(ValueError):
                client.request("GET", bad)

    def test_unknown_service(self):
        with self.assertRaises(ValueError):
            ApickClient(KEY, base_url="http://127.0.0.1:9").call("no_such_service")

    def test_every_service_has_a_method(self):
        client = ApickClient(KEY, base_url="http://127.0.0.1:9")
        self.assertGreaterEqual(len(SERVICES), 200)
        for name in SERVICES:
            self.assertTrue(callable(getattr(client, name)), name)
        for expected in ("web_scrape", "web_research", "web_llmstxt", "firecrawl_llmstxt", "jina_reader_post", "jina_deep_search"):
            self.assertIn(expected, SERVICES)


class FormTests(unittest.TestCase):
    def test_forbidden_keys(self):
        for bad in ({"__proto__": 1}, {"a": {"constructor": 1}}, {"a[b]": 1}):
            with self.assertRaises(ValueError):
                flatten(bad)

    def test_none_and_empty_are_skipped(self):
        self.assertEqual(flatten({"a": None, "b": {}, "c": []}), [])

    def test_files(self):
        fields = flatten({"file": b"abc", "named": ("x.txt", b"hi", "text/plain")})
        self.assertTrue(all(isinstance(v, FilePart) for _, v in fields))
        body, content_type = encode_multipart(fields)
        self.assertIn(b'filename="x.txt"', body)
        self.assertIn("boundary=", content_type)

    def test_typed_cells_for_excel_endpoint(self):
        names = [n for n, _ in flatten({"data_list": [[1, "a", None]]}, "/rest/json_to_excel")]
        self.assertIn("__apick_type[data_list]", names)
        self.assertIn("__apick_type[data_list][0][0]", names)


class PublicSurfaceTests(unittest.TestCase):
    """공개 경계: 내부 주소·비밀·기관명이 코드에 없다."""

    FORBIDDEN = re.compile(
        r"\b(?!127\.0\.0\.1\b)\d{1,3}(\.\d{1,3}){3}\b|C:\\Users|/root/|BEGIN [A-Z ]*PRIVATE KEY|Bearer\s+[A-Za-z0-9_\-]{24,}",
        re.I,
    )

    def test_no_internal_text(self):
        root = os.path.join(os.path.dirname(__file__), "..")
        found = []
        for folder in ("src", "data"):
            for base, _, files in os.walk(os.path.join(root, folder)):
                for name in files:
                    path = os.path.join(base, name)
                    if name.endswith(".pyc"):
                        continue
                    with open(path, encoding="utf-8") as handle:
                        for number, line in enumerate(handle, 1):
                            if self.FORBIDDEN.search(line):
                                found.append("%s:%d" % (path, number))
        self.assertEqual(found, [])


if __name__ == "__main__":
    unittest.main()
