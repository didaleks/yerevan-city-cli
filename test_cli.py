import json
import subprocess
import unittest
from importlib.machinery import SourceFileLoader
from importlib.util import module_from_spec, spec_from_loader
from unittest.mock import patch

loader = SourceFileLoader("cli", "./yerevan-city")
cli = module_from_spec(spec_from_loader("cli", loader))
loader.exec_module(cli)

ITEM = dict(id=42, nameEn="Test", nameRu="Тест", isKilogram=True, price=800,
            discountedPrice=599.98, discountPercent=25)


class CatalogueTests(unittest.TestCase):
    def test_sale(self):
        row = cli.product(ITEM, "ru")
        self.assertEqual(row["name"], "Тест")
        self.assertEqual(row["price_amd"], 600)
        self.assertEqual(row["regular_amd"], 800)
        self.assertEqual(row["unit"], "kg")

    def test_regular_price_and_language_fallback(self):
        row = cli.product(dict(ITEM, discountedPrice=0, discountPercent=0), "hy")
        self.assertEqual((row["price_amd"], row["name"]), (800, "Test"))

    def test_invalid_sale(self):
        with self.assertRaises(ValueError):
            cli.product(dict(ITEM, discountedPrice=0), "en")

    @patch.object(cli.time, "sleep")
    @patch.object(cli, "fetch_page")
    def test_pages_and_duplicates(self, fetch, sleep):
        fetch.side_effect = [
            dict(products=[ITEM, dict(ITEM, id=3, discountPercent=0)], pageCount=3),
            dict(products=[ITEM, dict(ITEM, id=4)], pageCount=3),
            dict(products=[ITEM], pageCount=1),
        ]
        rows = list(cli.search(["a", "a", "b"], "en", True, 2))
        self.assertEqual([r["id"] for r in rows], [42, 4])
        self.assertEqual(fetch.call_count, 3)

    @patch.object(cli.subprocess, "run")
    def test_empty(self, run):
        run.return_value.stdout = json.dumps({"success": True, "data": {
            "products": [], "pageCount": 0}})
        self.assertEqual(list(cli.search(["test"], "en", False, 2)), [])

    def test_invalid_arguments(self):
        for args in ([" "], ["test", "--pages", "0"]):
            result = subprocess.run(["./yerevan-city", *args], capture_output=True)
            self.assertEqual(result.returncode, 2)
