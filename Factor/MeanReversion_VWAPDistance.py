# ==============================================================================
# Factor Category: MeanReversion
# Factor Name: MeanReversion_VWAPDistance
# Description: factor signal definition
# ==============================================================================

import pandas as pd
from _factor_common import run_factor


N_LIST = [5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70, 75, 80, 85, 90, 95, 100, 105, 110, 115, 120]
def _calc_signal(df, n_value):
    close = df['adj_close']
    high = df['adj_high']
    low = df['adj_low']
    volume = df.get('vol', df.get('Volume', pd.Series(dtype=float)))

    typical_price = (high + low + close) / 3.0
    vwap = (typical_price * volume).rolling(window=n_value, min_periods=1).sum() / (
        volume.rolling(window=n_value, min_periods=1).sum() + 1e-8
    )
    return (-(close / (vwap + 1e-8) - 1)).fillna(0)

def main():
    run_factor(__file__, _calc_signal, globals())

if __name__ == '__main__':
    main()


