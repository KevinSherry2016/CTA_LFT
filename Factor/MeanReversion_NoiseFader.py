# ==============================================================================
# Factor Category: MeanReversion
# Factor Name: MeanReversion_NoiseFader
# Description: factor signal definition
# ==============================================================================

import numpy as np
from _factor_common import run_factor


N_LIST = [5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70, 75, 80, 85, 90, 95, 100, 105, 110, 115, 120]
def _calc_signal(df, n_value):
    close = df['adj_close']
    direction = (close - close.shift(n_value)).abs()
    volatility = close.diff().abs().rolling(window=n_value, min_periods=1).sum()
    ker = direction / (volatility + 1e-8)
    trend_dir = np.sign(close - close.shift(n_value))
    return (-trend_dir * (1 - ker)).fillna(0)

def main():
    run_factor(__file__, _calc_signal, globals())

if __name__ == "__main__":
    main()

