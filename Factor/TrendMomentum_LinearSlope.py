# ==============================================================================
# Factor Category: TrendMomentum
# Factor Name: TrendMomentum_LinearSlope
# Description: factor signal definition
# ==============================================================================

import numpy as np
from _factor_common import run_factor


N_LIST = [5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70, 75, 80, 85, 90, 95, 100, 105, 110, 115, 120]


def _slope_normalized(arr):
    if np.isnan(arr).any():
        return np.nan
    x = np.arange(len(arr), dtype=float)
    x = x - x.mean()
    denom = (x ** 2).sum() + 1e-12
    slope = ((arr - arr.mean()) * x).sum() / denom
    return slope / (np.abs(arr).mean() + 1e-8)


def _calc_signal(df, n_value):
    close = df['adj_close']
    return close.rolling(window=n_value).apply(_slope_normalized, raw=True).fillna(0)

def main():
    run_factor(__file__, _calc_signal, globals())

if __name__ == '__main__':
    main()


