# main.py
import sys
import os

# اطمینان از اینکه پوشه src قابل ایمپورت است
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src import data_generator, stats_calculator, visualizer


def main():
    print("🚀 شروع شبیه‌سازی متغیر تصادفی بورس...")

    # 1. تولید داده‌ها
    n_days = 10000
    print(f"در حال تولید {n_days} روز داده معاملاتی...")
    normal_data = data_generator.generate_normal_returns(n_days)
    stock_data = data_generator.generate_fat_tail_returns(n_days, df=3)

    # 2. محاسبه گشتاورها
    normal_moments = stats_calculator.calculate_moments(normal_data, "توزیع نرمال ایده‌آل")
    stock_moments = stats_calculator.calculate_moments(stock_data, "داده‌های شبیه‌سازی‌شده بورس")

    # 3. مقایسه و تفسیر
    stats_calculator.compare_moments(normal_moments, stock_moments)

    # 4. رسم نمودار
    visualizer.plot_comparison(stock_data)


if __name__ == "__main__":
    main()