# src/visualizer.py
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import norm
import os


def plot_comparison(stock_returns: np.ndarray, filename: str = "outputs/distribution_comparison.png"):
    """
    رسم هیستوگرام داده‌های بورس در کنار منحنی تئوری نرمال.
    """
    plt.figure(figsize=(12, 6))

    # رسم هیستوگرام داده‌های بورس
    plt.hist(stock_returns, bins=100, density=True, alpha=0.6, color='#e74c3c', label='بازدهی بورس (Fat Tails)')

    # برازش منحنی نرمال
    mu, std = norm.fit(stock_returns)
    xmin, xmax = plt.xlim()
    x = np.linspace(xmin, xmax, 100)
    p = norm.pdf(x, mu, std)

    plt.plot(x, p, 'k', linewidth=2, label='منحنی تئوری نرمال')

    plt.title('مقایسه توزیع بازدهی بورس با توزیع نرمال', fontsize=14, fontweight='bold')
    plt.xlabel('بازدهی روزانه', fontsize=12)
    plt.ylabel('چگالی احتمال', fontsize=12)
    plt.legend(fontsize=12)
    plt.grid(True, alpha=0.3)

    # ذخیره نمودار
    os.makedirs(os.path.dirname(filename), exist_ok=True)
    plt.savefig(filename, dpi=300, bbox_inches='tight')
    print(f"\n📈 نمودار با موفقیت در مسیر '{filename}' ذخیره شد.")
    plt.show()