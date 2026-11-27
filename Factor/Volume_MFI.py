# ==============================================================================
# Factor Category: Volume
# Factor Name: Volume_MFI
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
    raw_money_flow = typical_price * volume

    price_change = typical_price.diff()
    positive_flow = raw_money_flow.where(price_change > 0, 0.0)
    negative_flow = raw_money_flow.where(price_change < 0, 0.0)

    pos_sum = positive_flow.rolling(window=n_value, min_periods=1).sum()
    neg_sum = negative_flow.rolling(window=n_value, min_periods=1).sum()
    money_flow_ratio = pos_sum / (neg_sum + 1e-8)
    mfi = 100 - (100 / (1 + money_flow_ratio))

    return (mfi - 50) / 50

def main():
    run_factor(__file__, _calc_signal, globals())

if __name__ == "__main__":
    main()

