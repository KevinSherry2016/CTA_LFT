# ==============================================================================
# Factor Category: MeanReversion
# Factor Name: MeanReversion_ExhaustionReversalComposite
# Description: factor signal definition
# ==============================================================================

import pandas as pd
import numpy as np
from _factor_common import run_factor


N_LIST = [5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70, 75, 80, 85, 90, 95, 100, 105, 110, 115, 120]
def _calc_signal(df, n_value):
    close = df['adj_close']
    open = df.get('adj_open', df.get('open', close))
    high = df.get('adj_high', df.get('high', close))
    low = df.get('adj_low', df.get('low', close))
    volume = df.get('vol', df.get('Volume', pd.Series(dtype=float, index=df.index))).astype(float)

    ret = close.pct_change()
    vol_mean = volume.rolling(window=n_value, min_periods=1).mean()
    vol_std = volume.rolling(window=n_value, min_periods=1).std()
    vol_z = (volume - vol_mean) / (vol_std + 1e-8)

    intraday_range = (high - low) / (open.abs() + 1e-8)
    body_top = np.maximum(open, close)
    body_bottom = np.minimum(open, close)
    upper_wick = high - body_top
    lower_wick = body_bottom - low
    wick_bias = (upper_wick - lower_wick) / (high - low + 1e-8)

    exhaustion = ret * vol_z * (1 + intraday_range.clip(lower=0))
    reversal_pressure = exhaustion + 0.5 * wick_bias

    smooth_window = max(2, n_value // 2)
    signal = -reversal_pressure.rolling(window=smooth_window, min_periods=1).mean()
    return signal.replace([np.inf, -np.inf], np.nan).fillna(0)

def main():
    run_factor(__file__, _calc_signal, globals())

if __name__ == '__main__':
    main()


