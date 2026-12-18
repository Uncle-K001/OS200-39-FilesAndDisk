
import unittest
from src.file_alloc import (load, run, alloc_contiguous, alloc_linked,
                            alloc_indexed, internal_frag, read_cost)


class TestFileAlloc(unittest.TestCase):
    def test_edge_case(self):
        data = load("data/test3.json")
        _, c = run(data, alloc_contiguous)
        _, l = run(data, alloc_linked)
        _, i = run(data, alloc_indexed)
        self.assertFalse(c[-1][1])   # E fails: no run of 5 blocks
        self.assertTrue(l[-1][1])
        self.assertTrue(i[-1][1])

    def test_read_cost(self):
        self.assertEqual(read_cost("contiguous", 5), 1)
        self.assertEqual(read_cost("linked", 5), 5)
        self.assertEqual(read_cost("indexed", 5), 2)

    def test_internal_frag(self):
        self.assertEqual(internal_frag(10, 4), 2)


if __name__ == "__main__":
    unittest.main()