import unittest
from tsv_to_markdown import to_markdown, parse

class TestTsvToMarkdown(unittest.TestCase):
    def test_basic_and_numeric_alignment(self):
        out = to_markdown(parse("Item\tQty\nApples\t12\nPears\t3\n"))
        self.assertIn("| Item | Qty |", out)
        self.assertIn("| :--- | ---: |", out)
    def test_escapes_pipes(self):
        out = to_markdown([["a|b", "c"], ["1", "2"]])
        self.assertIn("a\\|b", out)
    def test_ragged_rows_padded(self):
        out = to_markdown([["A", "B", "C"], ["1"]])
        self.assertIn("| 1 |  |  |", out)
    def test_csv_input(self):
        out = to_markdown(parse("name,score\nAna,90\n"))
        self.assertIn("| Ana | 90 |", out)

if __name__ == "__main__":
    unittest.main()
