# src/data_generator.py
import numpy as np


def generate_normal_returns(n_days: int = 5000, mu: float = 0.0005, sigma: float = 0.01) -> np.ndarray:
    """
    تولید بازدهی سهام با فرض توزیع نرمال (حالت ایده‌آل).

    :param n_days: تعداد روزهای معاملاتی
    :param mu: میانگین بازدهی روزانه
    :param sigma: انحراف معیار (نوسان‌پذیری) روزانه
    :return: آرایه‌ای از بازدهی‌های روزانه
    """
    np.random.seed(42)  # برای تکرارپذیری نتایج
    return np.random.normal(loc=mu, scale=sigma, size=n_days)


def generate_fat_tail_returns(n_days: int = 5000, df: int = 3, scale: float = 0.01) -> np.ndarray:
    """
    تولید بازدهی سهام با توزیع t-Student (شبیه‌سازی رفتار واقعی بازار با دنباله‌های چاق).
    در بورس واقعی، احتمال وقوع سقوط‌های شدید بیشتر از توزیع نرمال است.

    :param n_days: تعداد روزهای معاملاتی
    :param df: درجه آزادی (هرچه کمتر باشد، دنباله‌ها چاق‌تر می‌شوند)
    :param scale: مقیاس داده‌ها برای هم‌اندازه شدن با نوسانات نرمال
    :return: آرایه‌ای از بازدهی‌های روزانه
    """
    np.random.seed(42)  # برای تکرارپذیری نتایج
    return np.random.standard_t(df=df, size=n_days) * scale