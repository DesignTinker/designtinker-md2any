import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "backend"))
from app import _ugreen_extract_aid


class UgreenAidParserTests(unittest.TestCase):
    def test_accepts_plain_numeric_response(self):
        self.assertEqual(_ugreen_extract_aid(b"123456"), "123456")

    def test_accepts_explicit_json_aid(self):
        self.assertEqual(_ugreen_extract_aid(b'{"aid": 123456}'), "123456")
        self.assertEqual(_ugreen_extract_aid('{"attachid":"98765"}'), "98765")

    def test_rejects_numbers_embedded_in_error_html(self):
        self.assertEqual(_ugreen_extract_aid(b"<html><body>Error 404, request 123456</body></html>"), "")

    def test_rejects_invalid_or_zero_ids(self):
        for value in (b"", b"0", b"-1", b'{"aid":0}', b'{"aid":"12x"}', b'[123456]'):
            with self.subTest(value=value):
                self.assertEqual(_ugreen_extract_aid(value), "")


if __name__ == "__main__":
    unittest.main()
