import tempfile
import unittest
from pathlib import Path

from crawler_pipeline import export_pipeline_ledger, parse_html_document, push_with_backoff, upsert_crawl_state


class TestCrawlPipeline(unittest.TestCase):
    def test_html_parser_strips_noise_and_filters_same_host_links(self):
        html = (
            "<html><head><title>Ac** Industrial</title><style>.x{}</style></head>"
            "<body><script>bad()</script><p>Core Pump SPEC #90**</p>"
            "<a href='/products/pump-a'>Pump A</a><a href='/blog/news'>Blog</a>"
            "<a href='https://other-site.example/products'>External</a></body></html>"
        )
        parsed = parse_html_document("https://ac**.example/", html)
        self.assertEqual(parsed["title"], "Ac** Industrial")
        self.assertNotIn("bad()", parsed["text"])
        self.assertIn("Core Pump SPEC #90**", parsed["text"])
        self.assertEqual(parsed["candidate_links"], ["https://ac**.example/products/pump-a"])

    def test_retry_backoff_recovers_after_transient_503(self):
        attempts = {"n": 0}

        def flaky_transport(_url, _payload, _headers):
            attempts["n"] += 1
            return (503, "busy") if attempts["n"] < 3 else (200, '{"ingested":true}')

        res = push_with_backoff({"slug": "demo"}, transport_fn=flaky_transport, max_retries=3, base_delay_sec=0.0)
        self.assertTrue(res["ok"])
        self.assertEqual(res["attempts"], 3)

    def test_sqlite_hash_dedup_and_excel_export(self):
        with tempfile.TemporaryDirectory() as tmp:
            out_dir = Path(tmp)
            db = out_dir / "state.db"
            item = parse_html_document("https://ac**.example/p", "<html><title>Item A</title><body>Same</body></html>")
            self.assertEqual(upsert_crawl_state(db, item), "CREATED")
            self.assertEqual(upsert_crawl_state(db, item), "UNCHANGED")
            export_pipeline_ledger(
                [{"slug": item["slug"], "title": item["title"], "url": item["url"], "content_hash": item["content_hash"], "sync_action": "CREATED", "http_status": 200}],
                out_dir,
            )
            self.assertTrue((out_dir / "crawl_sync_ledger.xlsx").exists())
            self.assertTrue((out_dir / "crawl_sync_ledger.csv").exists())


if __name__ == "__main__":
    unittest.main()
