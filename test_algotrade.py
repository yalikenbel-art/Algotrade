import unittest
from metrics import max_drawdown, sharpe_ratio, profit_factor
from backtest import backtest

class Tests(unittest.TestCase):
    def test_drawdown(self):
        self.assertAlmostEqual(max_drawdown([.1,-.2,.1]), .2)
    def test_profit_factor(self):
        self.assertEqual(profit_factor([100,-50,50]),3)
    def test_sharpe_constant(self):
        self.assertIsNone(sharpe_ratio([.01,.01]))
    def test_backtest(self):
        self.assertAlmostEqual(backtest([100,110,99],[1,0,0])[0],.1)
        self.assertEqual(backtest([100,110,99],[1,0,0])[1],0)
    def test_cost(self):
        self.assertAlmostEqual(backtest([100,100],[1,0],10)[0],-.001)

if __name__ == "__main__":
    unittest.main()
