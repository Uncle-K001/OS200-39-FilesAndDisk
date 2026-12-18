# Module: Module 2 - Disk Scheduling Algorithms
# Module Owner: Florence Sab Siebik

import unittest

from fcfs import fcfs
from sstf import sstf
from scan import scan
from cscan import cscan
from look import look


class TestDiskScheduling(unittest.TestCase):

    # Test 1: FCFS Algorithm
    def test_fcfs(self):
        requests = [82, 170, 43, 140, 24, 16, 190]
        head = 50

        sequence, movement = fcfs(requests, head)

        self.assertEqual(movement, 642)

    # Test 2: SSTF Algorithm
    def test_sstf(self):
        requests = [82, 170, 43, 140, 24, 16, 190]
        head = 50

        sequence, movement = sstf(requests, head)

        self.assertEqual(movement, 208)

    # Test 3: SCAN Algorithm
    def test_scan(self):
        requests = [82, 170, 43, 140, 24, 16, 190]
        head = 50
        disk_size = 200
        direction = "right"

        sequence, movement = scan(
            requests, head, disk_size, direction
        )

        self.assertEqual(movement, 332)

    # Test 4: C-SCAN Algorithm
    def test_cscan(self):
        requests = [82, 170, 43, 140, 24, 16, 190]
        head = 50
        disk_size = 200

        sequence, movement = cscan(
            requests, head, disk_size
        )

        self.assertEqual(movement, 391)

    # Test 5: LOOK Algorithm
    def test_look(self):
        requests = [82, 170, 43, 140, 24, 16, 190]
        head = 50
        direction = "right"

        sequence, movement = look(
            requests, head, direction
        )

        self.assertEqual(movement, 314)


if __name__ == "__main__":
    unittest.main()
