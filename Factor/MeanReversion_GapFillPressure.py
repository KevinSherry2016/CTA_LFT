# ==============================================================================
# Factor Category: MeanReversion
# Factor Name: MeanReversion_GapFillPressure
# Description: factor signal definition
# ==============================================================================

import numpy as np
from _factor_common import run_factor


N_LIST = [5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70, 75, 80, 85, 90, 95, 100, 105, 110, 115, 120]
def _calc_signal(df, n_value):
    close = df['adj_close']
    open_price = df.get('open', close)
    high = df.get('high', close)
    low = df.get('low', close)

    prev_close = close.shift(1)
    gap = open_price / (prev_close + 1e-8) - 1
    intraday_ret = close / (open_price + 1e-8) - 1

    close_location = ((close - low) - (high - close)) / (high - low + 1e-8)
    gap_fill_component = -np.sign(gap) * intraday_ret

    signal = (gap_fill_component * (1 + close_location)).rolling(window=n_value, min_periods=1).mean()
    return signal.replace([np.inf, -np.inf], np.nan).fillna(0)

def main():
    run_factor(__file__, _calc_signal, globals())

if __name__ == '__main__':
    main()


