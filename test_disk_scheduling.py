# Module 2: Unit tests for Disk Scheduling
# Module owner: Agyei Ebenezer Yeboah - 225IT01000105
import os
import unittest

from disk_scheduling import fcfs, sstf, scan, cscan, look
from disk_input import parse_dataset

HERE = os.path.dirname(os.path.abspath(__file__))


def data_file(name):
    """Path to a test data file next to this script, so tests run from any folder."""
    return os.path.join(HERE, name)


class TestDiskScheduling(unittest.TestCase):
    def setUp(self):
        # Classic textbook example: head at 53, tracks 0..199
        self.requests = [98, 183, 37, 122, 14, 124, 65, 67]
        self.head = 53

    # ---- hand-checked answers from class ----
    def test_fcfs_hand_checked(self):
        path, total = fcfs(self.requests, self.head)
        self.assertEqual(total, 640)
        self.assertEqual(path, [53, 98, 183, 37, 122, 14, 124, 65, 67])

    def test_sstf_hand_checked(self):
        path, total = sstf(self.requests, self.head)
        self.assertEqual(total, 236)
        self.assertEqual(path, [53, 65, 67, 37, 14, 98, 122, 124, 183])

    def test_scan_hand_checked(self):
        path, total = scan(self.requests, self.head)
        self.assertEqual(total, 331)
        self.assertEqual(path, [53, 65, 67, 98, 122, 124, 183, 199, 37, 14])

    def test_cscan_hand_checked(self):
        path, total = cscan(self.requests, self.head)
        self.assertEqual(total, 382)
        _, no_ret = cscan(self.requests, self.head, count_return=False)
        self.assertEqual(no_ret, 183)

    def test_look_hand_checked(self):
        path, total = look(self.requests, self.head)
        self.assertEqual(total, 299)
        self.assertEqual(path, [53, 65, 67, 98, 122, 124, 183, 37, 14])

    def test_look_never_worse_than_scan(self):
        self.assertLessEqual(look(self.requests, self.head)[1],
                             scan(self.requests, self.head)[1])

    def test_scan_and_look_direction_down(self):
        # head 100 going down: 100->14 then up to 183
        self.assertEqual(look(self.requests, 100, direction="down")[1], 255)
        self.assertEqual(scan(self.requests, 100, direction="down")[1], 283)

    # ---- edge cases ----
    def test_edge_zero_requests(self):
        for fn in (fcfs, sstf, scan, cscan, look):
            path, total = fn([], self.head)
            self.assertEqual(path, [self.head])
            self.assertEqual(total, 0)

    def test_edge_one_request(self):
        path, total = fcfs([70], 53)
        self.assertEqual(path, [53, 70])
        self.assertEqual(total, 17)

    def test_edge_duplicate_requests(self):
        path, total = fcfs([65, 65, 67], 53)
        self.assertEqual(path, [53, 65, 67])
        self.assertEqual(total, 14)

    def test_edge_request_equal_to_head(self):
        path, total = scan([53, 60], 53)
        self.assertEqual(path.count(53), 1)   # head not listed twice

    def test_edge_cscan_nothing_behind_head(self):
        # no request below the head, so no pointless wrap-around to track 0
        path, total = cscan([60, 70], 53)
        self.assertEqual(path, [53, 60, 70])
        self.assertEqual(total, 17)

    def test_edge_out_of_range_raises(self):
        with self.assertRaises(ValueError):
            fcfs([-1], 53)
        with self.assertRaises(ValueError):
            fcfs([200], 53)

    # ---- input files ----
    def test_csv_file(self):
        head, requests, issues = parse_dataset(data_file("disk_test_1.csv"))
        self.assertEqual(head, 53)
        self.assertEqual(requests, self.requests)
        self.assertEqual(issues, [])

    def test_json_file(self):
        head, requests, issues = parse_dataset(data_file("disk_test_2.json"))
        self.assertEqual(head, 53)
        self.assertEqual(requests, self.requests)
        self.assertEqual(issues, [])

    def test_bad_data_file_parsing(self):
        head, requests, issues = parse_dataset(data_file("disk_test_3.txt"))
        self.assertEqual(head, 53)
        self.assertEqual(len(issues), 3)      # -5, 250 and "abc"
        self.assertNotIn(-5, requests)
        self.assertNotIn(250, requests)
        self.assertEqual(sorted(requests), sorted(self.requests))


if __name__ == "__main__":
    unittest.main()