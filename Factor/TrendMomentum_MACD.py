# ==============================================================================
# Factor Category: TrendMomentum
# Factor Name: TrendMomentum_MACD
# Description: factor signal definition
# ==============================================================================

from _factor_common import run_factor


PARAM_LIST = [
    {'fast_n': 6, 'slow_n': 13, 'signal_n': 5},
    {'fast_n': 8, 'slow_n': 17, 'signal_n': 9},
    {'fast_n': 12, 'slow_n': 26, 'signal_n': 9},
    {'fast_n': 19, 'slow_n': 39, 'signal_n': 9},
    {'fast_n': 24, 'slow_n': 52, 'signal_n': 18},
]

def _calc_signal(df, param):
    close = df['adj_close']
    dif = close.ewm(span=param['fast_n'], adjust=False).mean() - close.ewm(span=param['slow_n'], adjust=False).mean()
    dea = dif.ewm(span=param['signal_n'], adjust=False).mean()
    return (dif - dea) * 2

def main():
    run_factor(__file__, _calc_signal, globals())

if __name__ == "__main__":
    main()

