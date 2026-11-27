# ==============================================================================
# Factor Category: Volume
# Factor Name: Volume_OiVolumeResonance
# Description: factor signal definition
# ==============================================================================

import pandas as pd
import numpy as np
from _factor_common import run_factor


N_LIST = [5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70, 75, 80, 85, 90, 95, 100, 105, 110, 115, 120]
def _calc_signal(df, n_value):
    close = df['adj_close']
    volume = df.get('vol', df.get('Volume', pd.Series(dtype=float, index=df.index))).astype(float)
    oi = df.get('oi', df.get('OpenInterest', pd.Series(dtype=float, index=df.index))).astype(float)

    ret_n = close.pct_change(periods=n_value)
    vol_chg = volume.pct_change().replace([np.inf, -np.inf], np.nan)
    oi_chg = oi.pct_change().replace([np.inf, -np.inf], np.nan)

    participation_sync = oi_chg.rolling(window=n_value, min_periods=max(3, n_value // 2)).corr(vol_chg)
    pressure = (oi_chg + vol_chg).rolling(window=max(2, n_value // 2), min_periods=1).mean()

    signal = ret_n * participation_sync * np.tanh(5 * pressure)
    return signal.replace([np.inf, -np.inf], np.nan).fillna(0)

def main():
    run_factor(__file__, _calc_signal, globals())

if __name__ == '__main__':
    main()


