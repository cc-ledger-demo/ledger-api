import unittest
from src.handlers.ledger import get_default_currency, list_entries, load_settings


class TestLedgerHandler(unittest.TestCase):
    def test_load_settings(self):
        settings = load_settings()
        self.assertEqual(settings["service"], "ledger-api")

    def test_list_entries_respects_default_limit(self):
        entries = list(range(150))
        self.assertEqual(len(list_entries(entries)), 100)

    def test_get_default_currency(self):
        self.assertEqual(get_default_currency(), "EUR")


if __name__ == "__main__":
    unittest.main()
