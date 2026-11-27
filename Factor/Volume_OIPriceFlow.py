# ==============================================================================
# Factor Category: Volume
# Factor Name: Volume_OIPriceFlow
# Description: factor signal definition
# ==============================================================================

import pandas as pd
import numpy as np
from _factor_common import run_factor


N_LIST = [5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70, 75, 80, 85, 90, 95, 100, 105, 110, 115, 120]
def _calc_signal(df, n_value):
    close = df['adj_close']
    oi = df.get('oi', pd.Series(dtype=float, index=df.index)).astype(float)
    ret = close.pct_change()
    oi_chg = oi.pct_change().replace([np.inf, -np.inf], np.nan)
    flow = np.sign(ret) * oi_chg
    return flow.rolling(window=n_value).mean().fillna(0)

def main():
    run_factor(__file__, _calc_signal, globals())

if __name__ == '__main__':
    main()


