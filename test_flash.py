import unittest
from flash import LSB_UV, thermometer, encode


class TestTransfer(unittest.TestCase):
    def test_midpoints(self):
        for code in range(16):
            bits = thermometer(code * LSB_UV + LSB_UV // 2)
            self.assertEqual(sum(bits),code)
            self.assertEqual(encode(bits),code)

    def test_edges(self):
        for k in range(1,16):
            for delta in (-1,0,1):
                self.assertEqual(encode(thermometer(k*LSB_UV + delta)),k-int(delta<0))

    def test_endpoints_and_example(self):
        for uv, code in [(0,0),(1050000,9),(1800000,15)]:
            self.assertEqual(encode(thermometer(uv)),code)

    def test_bubble(self):
        with self.assertRaises(ValueError):
            encode([1,0,1]+[0]*12)
