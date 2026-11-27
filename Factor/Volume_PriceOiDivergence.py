# ==============================================================================
# Factor Category: Volume
# Factor Name: Volume_PriceOiDivergence
# Description: factor signal definition
# ==============================================================================

import pandas as pd
import numpy as np
from _factor_common import run_factor


N_LIST = [5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70, 75, 80, 85, 90, 95, 100, 105, 110, 115, 120]
def _calc_signal(df, n_value):
    close = df['adj_close']
    oi = df.get('oi', df.get('OpenInterest', pd.Series(dtype=float)))
    price_ret = close.pct_change(periods=n_value).fillna(0)
    oi_change = oi.pct_change(periods=n_value).fillna(0)
    signal = price_ret * np.sign(oi_change)
    return signal.ffill()

def main():
    run_factor(__file__, _calc_signal, globals())

if __name__ == "__main__":
    main()

