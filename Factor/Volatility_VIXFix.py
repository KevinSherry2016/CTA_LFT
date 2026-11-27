# ==============================================================================
# Factor Category: Volatility
# Factor Name: Volatility_VIXFix
# Description: factor signal definition
# ==============================================================================

from _factor_common import run_factor


N_LIST = [5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70, 75, 80, 85, 90, 95, 100, 105, 110, 115, 120]
def _calc_signal(df, n_value):
    close = df['adj_close']
    low = df['adj_low']
    highest_close = close.rolling(window=n_value, min_periods=1).max()
    raw = ((highest_close - low) / (highest_close + 1e-8) * 100).fillna(0)
    signal = raw / 50 - 1
    return signal

def main():
    run_factor(__file__, _calc_signal, globals())

if __name__ == "__main__":
    main()

