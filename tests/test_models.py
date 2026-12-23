import unittest
from experiments.capacity import evaluate
from experiments.inventory import simulate

class Models(unittest.TestCase):
    def test_fixed_gap(self):
        self.assertEqual(evaluate([3600],'fixed')[0]['gap'],2700)
    def test_hybrid(self):
        row=evaluate([3600],'hybrid')[0]
        self.assertEqual((row['rented'],row['gap'],row['cost']),(9,0,68))
    def test_cloud(self):
        self.assertEqual(evaluate([3600],'cloud')[0]['rented'],12)
    def test_inventory(self):
        self.assertEqual(simulate(10,8,6,False)['oversold'],4)
        self.assertEqual(simulate(10,8,6,True)['oversold'],0)
