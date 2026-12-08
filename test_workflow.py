import unittest

from workflow import SAMPLE, load_input, summarize


class WorkflowTests(unittest.TestCase):
    def test_synthetic_input(self):
        result = summarize(load_input(SAMPLE))
        self.assertEqual(result[0]["duration_days"], 31)
        self.assertEqual(result[0]["end_exclusive"], result[1]["start"])
        self.assertEqual(result[1]["duration_days"], 29)

    def test_empty_window(self):
        row = {"label": "x", "start": "2000-02-01", "end": "2000-02-01"}
        with self.assertRaises(ValueError):
            summarize([row])


if __name__ == "__main__":
    unittest.main()
