# ==============================================================================
# Factor Category: Volume
# Factor Name: Volume_VolumeMomentum
# Description: factor signal definition
# ==============================================================================

import pandas as pd
from _factor_common import run_factor


N_LIST = [5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70, 75, 80, 85, 90, 95, 100, 105, 110, 115, 120]
def _calc_signal(df, n_value):
    volume = df.get('vol', df.get('Volume', pd.Series(dtype=float)))
    signal = volume / volume.rolling(window=n_value).mean() - 1
    return signal.ffill()

def main():
    run_factor(__file__, _calc_signal, globals())

if __name__ == "__main__":
    main()

