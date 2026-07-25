from django.test import Client, TestCase


class ServerTestCase(TestCase):
    """Tests the URL patterns registered via `get_url_converter()` (see urls.py)."""

    def test_prefixed_urls(self):
        c = Client()

        for id in (
            "prefix_01h455vb4pex5vsknk084sn02q",
            "prefix_00000000000000000000000000",
            "prefix_7zzzzzzzzzzzzzzzzzzzzzzzzz",
        ):
            response = c.get(f"/example/prefixed/{id}")
            self.assertEqual(200, response.status_code, f"expected 200 for {id}")

        for bad_id in (
            "bloop",
            "prefix_",
            "wrong_01h455vb4pex5vsknk084sn02q",
            "prefix_01h455vb4pex5vsknk084sn02",  # 25 characters
            "prefix_01H455VB4PEX5VSKNK084SN02Q",  # uppercase
            "prefix_01h455vb4pix5vsknk084sn02q",  # ambiguous letter "i"
        ):
            response = c.get(f"/example/prefixed/{bad_id}")
            self.assertEqual(404, response.status_code, f"expected 404 for {bad_id}")

    def test_bare_urls(self):
        c = Client()

        for id in ("01h455vb4pex5vsknk084sn02q", "00000000000000000000000000"):
            response = c.get(f"/example/bare/{id}")
            self.assertEqual(200, response.status_code, f"expected 200 for {id}")

        # A prefixed id must not match the un-prefixed field's pattern.
        for bad_id in ("bloop", "_00000000000000000000000000", "prefix_01h455vb4pex5vsknk084sn02q"):
            response = c.get(f"/example/bare/{bad_id}")
            self.assertEqual(404, response.status_code, f"expected 404 for {bad_id}")
