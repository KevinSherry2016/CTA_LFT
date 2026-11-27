# ==============================================================================
# Factor Category: Volume
# Factor Name: Volume_PriceVolumeCorrelation
# Description: factor signal definition
# ==============================================================================

import pandas as pd
import numpy as np
from _factor_common import run_factor


N_LIST = [5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70, 75, 80, 85, 90, 95, 100, 105, 110, 115, 120]
def _calc_signal(df, n_value):
    close = df['adj_close']
    volume = df.get('vol', df.get('Volume', pd.Series(dtype=float)))
    daily_ret = close.pct_change(fill_method=None)
    vol_chg = volume.pct_change(fill_method=None)
    return daily_ret.rolling(window=n_value).corr(vol_chg).replace([np.inf, -np.inf], np.nan).fillna(0)

def main():
    run_factor(__file__, _calc_signal, globals())

if __name__ == "__main__":
    main()

