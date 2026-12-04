# src/stats_calculator.py
import numpy as np
from scipy import stats
from typing import Dict


def calculate_moments(data: np.ndarray, name: str) -> Dict[str, float]:
    """
    محاسبه چهار گشتاور آماری برای یک مجموعه داده.

    :param data: آرایه داده‌ها
    :param name: نام مجموعه داده برای چاپ در خروجی
    :return: دیکشنری حاوی مقادیر گشتاورها
    """
    moments = {
        "Mean": float(np.mean(data)),
        "Variance": float(np.var(data, ddof=1)),
        "Skewness": float(stats.skew(data)),
        "Kurtosis": float(stats.kurtosis(data, fisher=False))  # fisher=False یعنی کشیدگی نرمال = 3
    }

    print(f"\n📊 چهار گشتاور برای: {name}")
    print("-" * 45)
    print(f"1. میانگین (Mean):       {moments['Mean']:.6f}")
    print(f"2. واریانس (Variance):   {moments['Variance']:.6f}")
    print(f"3. چولگی (Skewness):     {moments['Skewness']:.4f}  (نرمال: 0)")
    print(f"4. کشیدگی (Kurtosis):    {moments['Kurtosis']:.4f}  (نرمال: 3)")
    print("-" * 45)

    return moments


def compare_moments(normal_moments: Dict[str, float], stock_moments: Dict[str, float]):
    """
    مقایسه گشتاورهای داده‌های شبیه‌سازی‌شده بورس با توزیع نرمال ایده‌آل.
    """
    print("\n⚖️  مقایسه داده‌های بورس با توزیع نرمال ایده‌آل:")
    print("-" * 55)
    print(f"{'گشتاور':<25} | {'نرمال':<10} | {'بورس (واقعی)':<10} | {'وضعیت'}")
    print("-" * 55)

    # مقایسه چولگی
    skew_status = "⚠️ نامتقارن" if abs(stock_moments['Skewness']) > 0.5 else "✅ متقارن"
    print(
        f"{'چولگی (Skewness)':<25} | {normal_moments['Skewness']:<10.4f} | {stock_moments['Skewness']:<10.4f} | {skew_status}")

    # مقایسه کشیدگی
    kurt_status = "⚠️ دنباله چاق" if stock_moments['Kurtosis'] > 3.5 else "✅ نزدیک به نرمال"
    print(
        f"{'کشیدگی (Kurtosis)':<25} | {normal_moments['Kurtosis']:<10.4f} | {stock_moments['Kurtosis']:<10.4f} | {kurt_status}")
    print("-" * 55)