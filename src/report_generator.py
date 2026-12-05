# src/report_generator.py
import pandas as pd
import os
from typing import Dict


def save_results_to_csv(normal_moments: Dict[str, float], stock_moments: Dict[str, float],
                        filename: str = "outputs/moments_report.csv"):
    """
    ذخیره چهار گشتاور در یک فایل CSV برای استفاده در گزارش پایان‌ترم.
    """
    # ساخت یک دیکشنری برای تبدیل به دیتافریم
    data = {
        "Dataset": ["Normal (Ideal)", "Stock (Fat Tails)"],
        "Mean": [normal_moments["Mean"], stock_moments["Mean"]],
        "Variance": [normal_moments["Variance"], stock_moments["Variance"]],
        "Skewness": [normal_moments["Skewness"], stock_moments["Skewness"]],
        "Kurtosis": [normal_moments["Kurtosis"], stock_moments["Kurtosis"]]
    }

    df = pd.DataFrame(data)

    # ذخیره در فایل
    os.makedirs(os.path.dirname(filename), exist_ok=True)
    df.to_csv(filename, index=False)
    print(f"\n💾 گزارش گشتاورها با موفقیت در فایل '{filename}' ذخیره شد.")