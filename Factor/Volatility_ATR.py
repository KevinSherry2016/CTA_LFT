# ==============================================================================
# Factor Category: Volatility
# Factor Name: Volatility_ATR
# Description: factor signal definition
# ==============================================================================

import pandas as pd
import numpy as np
from _factor_common import run_factor


N_LIST = [5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70, 75, 80, 85, 90, 95, 100, 105, 110, 115, 120]
def _calc_signal(df, n_value):
    close = df['adj_close']
    high = df['adj_high']
    low = df['adj_low']
    tr1 = high - low
    tr2 = (high - close.shift(1)).abs()
    tr3 = (low - close.shift(1)).abs()
    tr = pd.concat([tr1, tr2, tr3], axis=1).max(axis=1)
    atr = tr.rolling(window=n_value).mean()
    return atr / close.replace(0, np.nan)

def main():
    run_factor(__file__, _calc_signal, globals())

if __name__ == "__main__":
    main()

