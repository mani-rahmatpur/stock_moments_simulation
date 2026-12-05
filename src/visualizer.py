# src/visualizer.py
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import norm
import os
import arabic_reshaper
from bidi.algorithm import get_display


def persian_text(text: str) -> str:
    """تابع کمکی برای اصلاح و آماده‌سازی متن فارسی برای matplotlib"""
    reshaped_text = arabic_reshaper.reshape(text)
    return get_display(reshaped_text)


def plot_comparison(stock_returns: np.ndarray, filename: str = "outputs/distribution_comparison.png"):
    """
    رسم هیستوگرام داده‌های بورس در کنار منحنی تئوری نرمال.
    """
    # تنظیم فونت برای نمایش صحیح فارسی (Tahoma در ویندوز موجود است)
    plt.rcParams['font.family'] = 'Tahoma'

    plt.figure(figsize=(12, 6))

    # رسم هیستوگرام داده‌های بورس
    plt.hist(stock_returns, bins=100, density=True, alpha=0.6, color='#e74c3c',
             label=persian_text('بازدهی بورس (Fat Tails)'))

    # برازش منحنی نرمال
    mu, std = norm.fit(stock_returns)
    xmin, xmax = plt.xlim()
    x = np.linspace(xmin, xmax, 100)
    p = norm.pdf(x, mu, std)

    plt.plot(x, p, 'k', linewidth=2, label=persian_text('منحنی تئوری نرمال'))

    # استفاده از تابع persian_text برای تمام متن‌ها
    plt.title(persian_text('مقایسه توزیع بازدهی بورس با توزیع نرمال'), fontsize=14, fontweight='bold')
    plt.xlabel(persian_text('بازدهی روزانه'), fontsize=12)
    plt.ylabel(persian_text('چگالی احتمال'), fontsize=12)

    plt.legend(fontsize=12, loc='upper right')
    plt.grid(True, alpha=0.3)

    # ذخیره نمودار
    os.makedirs(os.path.dirname(filename), exist_ok=True)
    plt.savefig(filename, dpi=300, bbox_inches='tight')
    print(f"\n📈 نمودار با موفقیت در مسیر '{filename}' ذخیره شد.")
    plt.show()