# ==============================================================================
# Factor Category: Volatility
# Factor Name: Volatility_DownsideUpsideVolatility
# Description: factor signal definition
# ==============================================================================

from _factor_common import run_factor


N_LIST = [5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70, 75, 80, 85, 90, 95, 100, 105, 110, 115, 120]
def _calc_signal(df, n_value):
    close = df['adj_close']
    ret = close.pct_change()
    down_vol = (-ret.where(ret < 0, 0)).rolling(window=n_value).std()
    up_vol = (ret.where(ret > 0, 0)).rolling(window=n_value).std()
    rs = up_vol / (down_vol + 1e-9)
    vol_rsi = 100 - (100 / (1 + rs))
    return (vol_rsi - 50) / 100

def main():
    run_factor(__file__, _calc_signal, globals())

if __name__ == "__main__":
    main()

