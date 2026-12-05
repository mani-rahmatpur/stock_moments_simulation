# tests/test_stats.py
import unittest
import numpy as np
import sys
import os

# اضافه کردن مسیر اصلی برای ایمپورت ماژول‌ها
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from src import data_generator, stats_calculator


class TestSimulationStats(unittest.TestCase):

    def setUp(self):
        # ساخت داده‌های نمونه برای تست
        self.normal_data = data_generator.generate_normal_returns(1000)
        self.stock_data = data_generator.generate_fat_tail_returns(1000)

    def test_normal_moments(self):
        # در توزیع نرمال، چولگی باید نزدیک به 0 و کشیدگی نزدیک به 3 باشد
        moments = stats_calculator.calculate_moments(self.normal_data, "Test Normal")
        self.assertAlmostEqual(moments["Skewness"], 0.0, delta=0.5)
        self.assertAlmostEqual(moments["Kurtosis"], 3.0, delta=0.5)

    def test_stock_kurtosis(self):
        # در داده‌های بورس (دنباله چاق)، کشیدگی باید به طور معناداری بیشتر از 3 باشد
        moments = stats_calculator.calculate_moments(self.stock_data, "Test Stock")
        self.assertGreater(moments["Kurtosis"], 3.0)


if __name__ == '__main__':
    unittest.main()