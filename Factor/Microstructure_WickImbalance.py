# ==============================================================================
# Factor Category: Microstructure
# Factor Name: Microstructure_WickImbalance
# Description: factor signal definition
# ==============================================================================

import numpy as np
from _factor_common import run_factor


N_LIST = [5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70, 75, 80, 85, 90, 95, 100, 105, 110, 115, 120]
def _calc_signal(df, n_value):
    open_ = df['adj_open']
    close = df['adj_close']
    high = df['adj_high']
    low = df['adj_low']

    body_top = np.maximum(open_, close)
    body_bottom = np.minimum(open_, close)
    upper_wick = high - body_top
    lower_wick = body_bottom - low

    imbalance = (lower_wick - upper_wick) / (high - low + 1e-9)
    return imbalance.rolling(window=n_value).mean().fillna(0)

def main():
    run_factor(__file__, _calc_signal, globals())

if __name__ == '__main__':
    main()


