# ==============================================================================
# Factor Category: CrossSectional
# Factor Name: CrossSectional_TailReturnAsymmetry
# Description: factor signal definition
# ==============================================================================

import numpy as np
from _factor_common import run_factor


N_LIST = [5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70, 75, 80, 85, 90, 95, 100, 105, 110, 115, 120]
def _calc_signal(df, n_value):
    close = df['adj_close']
    ret = close.pct_change()

    min_periods = max(3, n_value // 2)
    q_low = ret.rolling(window=n_value, min_periods=min_periods).quantile(0.2)
    q_high = ret.rolling(window=n_value, min_periods=min_periods).quantile(0.8)

    down_tail = ret.where(ret <= q_low, 0.0)
    up_tail = ret.where(ret >= q_high, 0.0)

    down_mean = down_tail.rolling(window=n_value, min_periods=1).mean().abs()
    up_mean = up_tail.rolling(window=n_value, min_periods=1).mean()

    signal = up_mean / (down_mean + 1e-8) - 1
    return signal.replace([np.inf, -np.inf], np.nan).fillna(0)

def main():
    run_factor(__file__, _calc_signal, globals())

if __name__ == '__main__':
    main()


