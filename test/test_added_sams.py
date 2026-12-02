import unittest

from scripts.piqi_eval import SAM


class TestAddedSAMs(unittest.TestCase):

    def test_concept_is_complete(self):
        complete = {
            "code": "723",
            "system": "http://www.nlm.nih.gov/research/umls/rxnorm",
            "display": "Amoxicillin",
        }

        cases = [
            ("complete coding", complete, "PASS"),
            ("FHIR concept", {"coding": [complete]}, "PASS"),
            ("missing display", {"code": "723", "system": "test"}, "FAIL"),
            (
                "blank display",
                {**complete, "display": "   "},
                "FAIL",
            ),
            (
                "fields split across codings",
                {"coding": [
                    {"code": "723"},
                    {"system": "test", "display": "Amoxicillin"},
                ]},
                "FAIL",
            ),
            (
                "one complete coding among several",
                {"coding": [{"code": "723"}, complete]},
                "PASS",
            ),
        ]

        for name, value, expected in cases:
            with self.subTest(case=name):
                self.assertEqual(SAM.Concept_IsComplete(value), expected)

    def test_attr_in_list(self):
        cases = [
            ("allowed value", "active", {"active", "inactive"}, "PASS"),
            ("value outside list", "banana", {"active", "inactive"}, "FAIL"),
            ("unavailable list", "active", None, "SKIP"),
            ("empty list", "active", set(), "SKIP"),
            ("missing value", None, {"active", "inactive"}, "SKIP"),
            ("blank value", "   ", {"active", "inactive"}, "SKIP"),
        ]

        for name, value, allowed, expected in cases:
            with self.subTest(case=name):
                value_sets = {} if allowed is None else {"TEST_STATUS": allowed}
                result = SAM.Attr_InList(
                    value,
                    value_sets=value_sets,
                    Enumerated_Valueset_Mnemonic="TEST_STATUS",
                )
                self.assertEqual(result, expected)


if __name__ == "__main__":
    unittest.main()