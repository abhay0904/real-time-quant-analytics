import pandas as pd
import statsmodels.api as sm
from statsmodels.tsa.stattools import adfuller


def resample(df, freq):
    df['ts'] = pd.to_datetime(df['timestamp'], unit='ms')
    return (
        df.set_index('ts')
        .resample(freq)
        .agg({'price': 'last', 'qty': 'sum'})
        .dropna()
    )


def hedge_ratio(y, x):
    # ALIGN SERIES ON COMMON TIMESTAMPS
    df = pd.concat([y, x], axis=1).dropna()
    y_aligned = df.iloc[:, 0]
    x_aligned = df.iloc[:, 1]

    x_aligned = sm.add_constant(x_aligned)
    model = sm.OLS(y_aligned, x_aligned).fit()
    return model.params[1]


def compute_spread(y, x, hedge):
    df = pd.concat([y, x], axis=1).dropna()
    return df.iloc[:, 0] - hedge * df.iloc[:, 1]


def zscore(series, window=50):
    mean = series.rolling(window).mean()
    std = series.rolling(window).std()
    return (series - mean) / std


def adf_test(series):
    return adfuller(series.dropna())[1]


def rolling_corr(y, x, window=50):
    df = pd.concat([y, x], axis=1).dropna()
    return df.iloc[:, 0].rolling(window).corr(df.iloc[:, 1])
