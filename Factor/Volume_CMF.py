# ==============================================================================
# Factor Category: Volume
# Factor Name: Volume_CMF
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

    money_flow_multiplier = ((close - low) - (high - close)) / (high - low + 1e-8)
    money_flow_volume = money_flow_multiplier * volume
    cmf = money_flow_volume.rolling(window=n_value, min_periods=1).sum() / (
        volume.rolling(window=n_value, min_periods=1).sum() + 1e-8
    )
    return cmf.fillna(0)

def main():
    run_factor(__file__, _calc_signal, globals())

if __name__ == "__main__":
    main()

