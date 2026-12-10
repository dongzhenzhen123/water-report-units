import json
from decimal import Decimal
from pathlib import Path
import unittest
from water_units import convert

class Vectors(unittest.TestCase):
    def test_vectors(self):
        for case in json.loads(Path(__file__).with_name("test_vectors.json").read_text(encoding="utf-8")):
            with self.subTest(case=case):
                if case.pop("error",False):
                    with self.assertRaises(ValueError):convert(**case)
                else:
                    expected=Decimal(case.pop("expected"))
                    self.assertLessEqual(abs(convert(**case)-expected), Decimal("1e-20"))
if __name__=="__main__":unittest.main()
