# ==============================================================================
# Factor Category: Microstructure
# Factor Name: Microstructure_AmihudIlliquidity
# Description: factor signal definition
# ==============================================================================

import pandas as pd
from _factor_common import run_factor


N_LIST = [5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70, 75, 80, 85, 90, 95, 100, 105, 110, 115, 120]
def _calc_signal(df, n_value):
    close = df['adj_close']
    volume = df.get('vol', df.get('Volume', pd.Series(dtype=float)))
    ret = close.pct_change()
    illq = ret.abs() / (volume + 1e-9)
    return illq.rolling(window=n_value).mean()

def main():
    run_factor(__file__, _calc_signal, globals())

if __name__ == "__main__":
    main()

