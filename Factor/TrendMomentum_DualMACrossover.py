# ==============================================================================
# Factor Category: TrendMomentum
# Factor Name: TrendMomentum_DualMACrossover
# Description: factor signal definition
# ==============================================================================

from _factor_common import run_factor


PARAM_LIST = [
    {'fast_n': 5, 'slow_n': 20},
    {'fast_n': 10, 'slow_n': 40},
    {'fast_n': 10, 'slow_n': 60},
    {'fast_n': 20, 'slow_n': 40},
    {'fast_n': 20, 'slow_n': 60},
    {'fast_n': 30, 'slow_n': 60},
]

def _calc_signal(df, fast_n, slow_n):
    close = df['adj_close']
    short_ma = close.rolling(window=fast_n, min_periods=fast_n).mean()
    long_ma = close.rolling(window=slow_n, min_periods=slow_n).mean()
    return (short_ma / (long_ma + 1e-8) - 1).astype(float)

def main():
    run_factor(__file__, _calc_signal, globals())

if __name__ == '__main__':
    main()

