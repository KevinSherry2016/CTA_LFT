# ==============================================================================
# Factor Category: MeanReversion
# Factor Name: MeanReversion_RollingZScore
# Description: factor signal definition
# ==============================================================================

from _factor_common import run_factor


N_LIST = [5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70, 75, 80, 85, 90, 95, 100, 105, 110, 115, 120]
def _calc_signal(df, n_value):
    close = df['adj_close']
    ma = close.rolling(window=n_value).mean()
    std = close.rolling(window=n_value).std()
    zscore = (close - ma) / (std + 1e-8)
    return (-zscore).fillna(0)

def main():
    run_factor(__file__, _calc_signal, globals())

if __name__ == '__main__':
    main()


