# main.py
import sys
import os

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src import data_generator, stats_calculator, visualizer, report_generator  # ایمپورت ماژول جدید


def main():
    print("🚀 شروع شبیه‌سازی متغیر تصادفی بورس...")

    n_days = 10000
    print(f"در حال تولید {n_days} روز داده معاملاتی...")
    normal_data = data_generator.generate_normal_returns(n_days)
    stock_data = data_generator.generate_fat_tail_returns(n_days, df=3)

    normal_moments = stats_calculator.calculate_moments(normal_data, "توزیع نرمال ایده‌آل")
    stock_moments = stats_calculator.calculate_moments(stock_data, "داده‌های شبیه‌سازی‌شده بورس")

    stats_calculator.compare_moments(normal_moments, stock_moments)

    # بخش جدید: ذخیره گزارش
    report_generator.save_results_to_csv(normal_moments, stock_moments)

    visualizer.plot_comparison(stock_data)


if __name__ == "__main__":
    main()