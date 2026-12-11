import unittest
from main import sorting_steps

class SortingTests(unittest.TestCase):
    def test_algorithms(self):
        for method in ['Bubble Sort','Selection Sort','Insertion Sort']:
            for original in [[],[1],[3,2,1],[2,1,2,0],[1,2,3],[-2,5,-1]]:
                with self.subTest(method=method, original=original):
                    values = original.copy()
                    list(sorting_steps(values,method))
                    self.assertEqual(values,sorted(original))

if __name__ == '__main__':
    unittest.main()
