# ==============================================================================
# Factor Category: MeanReversion
# Factor Name: MeanReversion_VolumeShockReversal
# Description: factor signal definition
# ==============================================================================

import pandas as pd
from _factor_common import run_factor


N_LIST = [5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70, 75, 80, 85, 90, 95, 100, 105, 110, 115, 120]
def _calc_signal(df, n_value):
    close = df['adj_close']
    volume = df.get('vol', df.get('Volume', pd.Series(dtype=float, index=df.index))).astype(float)

    ret = close.pct_change()
    vol_ma = volume.rolling(window=n_value).mean()
    vol_std = volume.rolling(window=n_value).std()
    vol_z = (volume - vol_ma) / (vol_std + 1e-8)

    # High volume with one-sided move is often followed by short-term pullback.
    raw = -(ret * vol_z)
    return raw.rolling(window=n_value).mean().fillna(0)

def main():
    run_factor(__file__, _calc_signal, globals())

if __name__ == '__main__':
    main()


