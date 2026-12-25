"""Antigravity: rows built from an `agy usage --json` body."""

import unittest
from unittest import mock

from dashboard import plugin_api as API

BODY = {
    "status": "SUCCESS",
    "command": {
        "name": "usage",
        "data": {
            "groups": [
                {
                    "name": "Gemini Models",
                    "buckets": [
                        {
                            "id": "gemini-weekly",
                            "window": "weekly",
                            "remaining_fraction": 0.5,
                            "reset_time": "2026-12-28T12:04:09Z",
                        },
                        {
                            "id": "gemini-5h",
                            "window": "5h",
                            "remaining_fraction": 0.97,
                            "reset_time": "2026-12-26T00:43:45Z",
                        },
                    ],
                },
                {"name": "Third-Party Models", "buckets": []},
            ]
        },
    },
}


class AntigravityTest(unittest.TestCase):
    def test_rows(self):
        rows = API._agy_windows(BODY)
        self.assertEqual([(r["label"], r["key"], r["percent"]) for r in rows],
                         [("Weekly", "weekly", 50.0), ("5h", "5h", 3.0)])
        self.assertEqual(rows[0]["resets_at"], "2026-12-28T12:04:09Z")
        self.assertEqual(rows[0]["scope"], "account")

    def test_other_group_is_model_scoped(self):
        body = {"command": {"data": {"groups": [
            {"name": "Other Models", "buckets": [{"window": "weekly", "remaining_fraction": 0.25}]}
        ]}}}
        (row,) = API._agy_windows(body)
        self.assertEqual((row["scope"], row["label"], row["percent"]),
                         ("model", "Other Models Weekly", 75.0))

    def test_no_binary_skips(self):
        with mock.patch.object(API, "_agy_binary", return_value=None):
            with self.assertRaises(API._Skip):
                API.fetch_antigravity()

    def test_fetch(self):
        with mock.patch.object(API, "_agy_binary", return_value="agy"), \
             mock.patch.object(API, "_agy_usage_json", return_value=BODY):
            out = API.fetch_antigravity()
        self.assertEqual(out["id"], "antigravity")
        self.assertEqual(len(out["windows"]), 2)

    def test_failed_status_is_an_error(self):
        with mock.patch.object(API, "_agy_binary", return_value="agy"), \
             mock.patch.object(API, "_agy_usage_json", return_value={"status": "ERROR"}):
            with self.assertRaises(API._ProviderError):
                API.fetch_antigravity()


if __name__ == "__main__":
    unittest.main()
