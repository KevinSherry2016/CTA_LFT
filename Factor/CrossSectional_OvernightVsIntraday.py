# ==============================================================================
# Factor Category: CrossSectional
# Factor Name: CrossSectional_OvernightVsIntraday
# Description: factor signal definition
# ==============================================================================

from _factor_common import run_factor


N_LIST = [5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70, 75, 80, 85, 90, 95, 100, 105, 110, 115, 120]
def _calc_signal(df, n_value):
    close = df['adj_close']
    open_p = df['adj_open']
    intraday_ret = close / (open_p + 1e-9) - 1
    overnight_ret = open_p / (close.shift(1) + 1e-9) - 1
    return (intraday_ret - overnight_ret).rolling(window=n_value).mean()

def main():
    run_factor(__file__, _calc_signal, globals())

if __name__ == "__main__":
    main()

