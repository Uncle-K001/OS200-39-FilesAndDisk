# Module: Module 3 - Buffering and Caching Effect on I/O
# Module Owner: Florence Sab Siebik

import unittest
from io_simulator import simulate_io


class TestIOSimulator(unittest.TestCase):

    def setUp(self):
        self.requests = ["A", "B", "A", "C", "B", "D", "A", "C"]

    def test_without_buffering_or_caching(self):
        result = simulate_io(
            self.requests,
            cache_enabled=False,
            buffer_size=1
        )

        self.assertEqual(result["disk_reads"], 8)
        self.assertEqual(result["cache_hits"], 0)
        self.assertEqual(result["io_operations"], 8)

    def test_caching_only(self):
        result = simulate_io(
            self.requests,
            cache_enabled=True,
            buffer_size=1
        )

        self.assertEqual(result["disk_reads"], 4)
        self.assertEqual(result["cache_hits"], 4)
        self.assertEqual(result["io_operations"], 4)

    def test_buffering_only(self):
        result = simulate_io(
            self.requests,
            cache_enabled=False,
            buffer_size=3
        )

        self.assertEqual(result["disk_reads"], 8)
        self.assertEqual(result["cache_hits"], 0)
        self.assertEqual(result["io_operations"], 3)

    def test_buffering_and_caching(self):
        result = simulate_io(
            self.requests,
            cache_enabled=True,
            buffer_size=3
        )

        self.assertEqual(result["disk_reads"], 4)
        self.assertEqual(result["cache_hits"], 4)
        self.assertEqual(result["io_operations"], 2)

    def test_unique_requests(self):
        unique_requests = ["A", "B", "C", "D"]

        result = simulate_io(
            unique_requests,
            cache_enabled=True,
            buffer_size=2
        )

        self.assertEqual(result["disk_reads"], 4)
        self.assertEqual(result["cache_hits"], 0)
        self.assertEqual(result["io_operations"], 2)


if __name__ == "__main__":
    unittest.main()
