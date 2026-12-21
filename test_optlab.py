import unittest
from optlab import Leg, scenario_grid, realized_volatility

class TestAnalytics(unittest.TestCase):
    def test_call(self):
        self.assertEqual(Leg("call",100,1,5).pnl(120),15)
    def test_short_put(self):
        self.assertEqual(Leg("put",100,-1,5).pnl(80),-15)
    def test_straddle(self):
        legs=[Leg("call",100,1,5),Leg("put",100,1,5)]
        self.assertEqual(scenario_grid(legs,[80,100,120]),[(80,10),(100,-10),(120,10)])
    def test_flat_vol(self):
        self.assertEqual(realized_volatility([100,100,100],365),0)
    def test_invalid(self):
        with self.assertRaises(ValueError):
            Leg("other",100,1,5)
        with self.assertRaises(ValueError):
            realized_volatility([100,0,100],365)

if __name__ == "__main__":
    unittest.main()
