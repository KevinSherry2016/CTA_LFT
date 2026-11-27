# ==============================================================================
# Factor Category: TrendMomentum
# Factor Name: TrendMomentum_DonchianChannel
# Description: factor signal definition
# ==============================================================================

from _factor_common import run_factor


N_LIST = [5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70, 75, 80, 85, 90, 95, 100, 105, 110, 115, 120]
def _calc_signal(df, n_value):
    close = df['adj_close']
    high = df['adj_high']
    low = df['adj_low']
    roll_max = high.rolling(window=n_value).max()
    roll_min = low.rolling(window=n_value).min()
    return (close - roll_min) / (roll_max - roll_min + 1e-9) - 0.5

def main():
    run_factor(__file__, _calc_signal, globals())

if __name__ == "__main__":
    main()

