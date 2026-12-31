"""Local examples only. Exercise discovery without signing or submitting anything."""
from contextlib import nullcontext
from io import StringIO
import json
from types import SimpleNamespace
from unittest.mock import patch
import unittest

from review_checkout import PRICE, VERSION, compare, discover, review


class ReviewTest(unittest.TestCase):
    def test_terms_and_ranking(self):
        direct = review()
        for term in ("invoice", "factura", "fatura", "facture", "Rechnung", "发票", "document"):
            with self.subTest(term=term):
                self.assertEqual(review(term), direct)

    def test_ambiguous_replies(self):
        # Each final value matches the demo. A last-value-wins decoder would pass.
        checkout = json.dumps(review())
        init = json.dumps({"jsonrpc": "2.0", "id": 1, "result": {"protocolVersion": VERSION}})
        for case, old, new in [
            ("envelope", '"id": 2', '"id": 7, "id": 2'),
            ("payment", '"paid": false', '"paid": true, "paid": false'),
            ("escaped", '"paid": false', r'"pa\u0069d": true, "paid": false'),
            ("price", '"amount_atomic": "10000"', '"amount_atomic": "50000", "amount_atomic": "10000"'),
            ("preview", '"due_now_atomic": "0"', '"due_now_atomic": "1", "due_now_atomic": "0"'),
        ]:
            with self.subTest(case=case):
                text = checkout if case == "envelope" else checkout.replace(old, new)
                reply = json.dumps({"jsonrpc": "2.0", "id": 2, "result": {
                    "content": [{"type": "text", "text": text}]}})
                if case == "envelope":
                    reply = reply.replace(old, new)
                self.assertIn(new, reply if case == "envelope" else text)
                server = SimpleNamespace(stdin=StringIO(), stdout=StringIO(init + "\n" + reply + "\n"))
                with patch("review_checkout.local_server", return_value=nullcontext(server)):
                    with self.assertRaisesRegex(ValueError, "Duplicate field"):
                        review()

    def test_no_fallback(self):
        for term in ("example_with_no_match_771", "", " " * 5, "x" * 101):
            with self.subTest(term=term), self.assertRaises(ValueError):
                review(term)

    def test_pagination(self):
        def rpc(method, params):
            if method == "tools/list":
                return {"tools": [
                    {"name": name, "annotations": {"readOnlyHint": True},
                     "inputSchema": {"properties": {"offer": {"enum": ["document_extract"]}}}}
                    for name in ("agentnet.checkout", "agentnet.describe",
                                 "agentnet.price", "agentnet.discover")]}
            self.assertEqual(params["name"], "agentnet.discover")
            offset = params["arguments"]["offset"]
            data = {"items": [{"id": "document_redact"}], "next_offset": cursor}
            if offset == 1:
                data = {"items": [{"id": "document_extract"}], "next_offset": None}
            return {"content": [{"type": "text", "text": json.dumps(data)}]}

        cursor = 1
        self.assertEqual(discover(rpc, "document")["id"], "document_extract")
        cursor = 0
        with self.assertRaisesRegex(ValueError, "cursor"):
            discover(rpc, "document")

    def test_disagreement(self):
        item = {"id": "document_extract", "status": "Local tests"}
        price = dict(item, planned_price=PRICE, checkout_available_here=False,
                     payment_requirements=None, preview={"charge": 0, "accepts_documents_over_mcp": False})
        description = dict(price, operation=dict(item, live=False, payable=False))
        compare(item, description, price, item)
        for change in ({"planned_price": dict(PRICE, amount_atomic="10001")},
                       {"payment_requirements": {}}, {"checkout_available_here": True},
                       {"status": "Live paid"}, {"id": "other"}, {"preview": {}}):
            with self.subTest(change=change), self.assertRaises(ValueError):
                compare(item, description, dict(price, **change), item)


if __name__ == "__main__":
    unittest.main()
