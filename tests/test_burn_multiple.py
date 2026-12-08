import runpy
import unittest
from pathlib import Path

MODULE = Path(__file__).resolve().parents[1] / 'skills/financial-model/scripts/financial_calc.py'


class BurnMultipleTest(unittest.TestCase):
    def test_uses_net_new_arr_not_net_new_mrr(self):
        metrics = runpy.run_path(str(MODULE))['saas_metrics']
        inputs = dict(mrr=10_000, monthly_burn=24_000, mrr_growth_rate=0.1)
        self.assertEqual(metrics(inputs)['burn_multiple'], 2.0)
        self.assertEqual(metrics(dict(inputs, mrr_growth_rate=0))['burn_multiple'], 'N/A')
